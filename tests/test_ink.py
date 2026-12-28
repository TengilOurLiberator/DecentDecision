"""The picture of a result: two discs drawn to scale, and the page that carries it."""
import math
import random
import re

import pytest

from app import ink


def circles(svg):
    """{class: (cx, cy, r)} of the filled discs in a drawing."""
    return {c: tuple(map(float, xyz)) for c, *xyz in
            re.findall(r'<circle class="([gb])" cx="([-\d.]+)" cy="([-\d.]+)" r="([-\d.]+)"', svg)}


def lens(a, b):
    """The area two discs share, worked out here and not in ink.py."""
    (x1, y1, r), (x2, y2, s) = a, b
    d = math.hypot(x2 - x1, y2 - y1)
    if d >= r + s:
        return 0.0
    if d <= abs(r - s):
        return math.pi * min(r, s) ** 2
    p = math.acos(max(-1, min(1, (d * d + r * r - s * s) / (2 * d * r))))
    q = math.acos(max(-1, min(1, (d * d + s * s - r * r) / (2 * d * s))))
    k = math.sqrt(max(0, (-d + r + s) * (d + r - s) * (d - r + s) * (d + r + s))) / 2
    return r * r * p + s * s * q - k


def test_the_areas_are_the_shares_of_the_ballots():
    rng = random.Random(3)
    for _ in range(400):
        row = dict(zip(("supported", "contested", "opposed", "irrelevant"),
                       (rng.randint(0, 40) for _ in range(4))))
        n = sum(row.values())
        if not n:
            continue
        c = circles(str(ink.venn(row)))
        one = math.pi                                   # everybody said yes: r = 1
        for ink_, yes in (("g", row["supported"] + row["contested"]),
                          ("b", row["opposed"] + row["contested"])):
            assert abs((math.pi * c[ink_][2] ** 2 if ink_ in c else 0) / one - yes / n) < .01, row
        if "g" in c and "b" in c:
            assert abs(lens(c["g"], c["b"]) / one - row["contested"] / n) < .012, row


def test_the_shared_part_is_painted_and_not_left_to_the_blend():
    """On a wide-gamut screen the browser's own blend of the two inks is brown."""
    f = lambda s, c, o, i: str(ink.venn(dict(supported=s, contested=c, opposed=o, irrelevant=i)))
    assert '<path class="o"' in f(2, 1, 2, 0) and '<path class="o"' in f(3, 1, 0, 1)
    assert "<path" not in f(2, 0, 2, 0) and "<path" not in f(5, 0, 0, 0)


def test_the_reading_is_the_largest_share_and_a_tie_is_split():
    f = lambda s, c, o, i: ink.reading(dict(supported=s, contested=c, opposed=o, irrelevant=i))
    assert f(3, 1, 0, 1) == "supported" and f(0, 4, 1, 0) == "contested"
    assert f(0, 1, 2, 0) == "opposed" and f(1, 0, 0, 5) == "irrelevant"
    assert f(2, 0, 2, 1) == "split" and f(0, 0, 0, 0) == ""


def test_a_jacket_is_the_same_every_time_and_leaves_the_title_clear():
    assert ink.cover("The Night Atlas") == ink.cover("The Night Atlas") != ink.cover("The Cow Report")
    for title in map(str, range(200)):
        for x, y, r in circles(str(ink.cover(title))).values():
            assert y - r >= 1.49, title                 # the title sits above this line


@pytest.mark.anyio
async def test_every_page_may_load_its_own_fonts_and_nothing_else(client):
    r = await client.get("/")
    assert "font-src 'self'" in r.headers["content-security-policy"]
    css = (await client.get("/static/style.css")).text
    files = set(re.findall(r"url\((fonts/[^)]+)\)", css))
    assert files and "http" not in "".join(re.findall(r"url\([^)]*\)", css))
    for f in files:
        r = await client.get(f"/static/{f}")
        assert r.status_code == 200 and r.headers["content-type"] == "font/woff2", f
