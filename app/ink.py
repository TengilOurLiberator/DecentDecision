"""The site's one picture: two discs, one per question.

Every ballot answers twice: is it good, and is it bad. So every tally is drawn
as two discs, printed in two inks. The good disc's area is the share of ballots
that called it good, the bad disc's the share that called it bad, and where
they overlap is, to scale, the share that said both. On paper the two inks make
black together; in the dark the two lights make white.
"""

import math

from markupsafe import Markup

W, H = 2.92, 2.08          # room for the widest case: two discs side by side


def _overlap(r1: float, r2: float, d: float) -> float:
    """Area two discs share when their centres are d apart."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r1 - r2):
        return math.pi * min(r1, r2) ** 2
    a = r1 * r1 * math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    b = r2 * r2 * math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    k = (-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2)
    return a + b - 0.5 * math.sqrt(max(k, 0.0))


def layout(s: int, c: int, o: int, n: int) -> dict:
    """Radii and centres for a tally, in units where 100% is a disc of radius 1."""
    total = s + c + o + n
    if not total:
        return {"total": 0}
    r1, r2 = math.sqrt((s + c) / total), math.sqrt((c + o) / total)
    if not r1 or not r2:
        d = 0.0
    elif not c:
        d = r1 + r2 + 0.04
    elif not s or not o:                      # one disc wholly inside the other
        d = abs(r1 - r2) * 0.7
    else:
        lo, hi, want = abs(r1 - r2), r1 + r2, math.pi * c / total
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _overlap(r1, r2, mid) > want else (lo, mid)
        d = (lo + hi) / 2
    left, right = min(-r1, d - r2), max(r1, d + r2)     # good's centre at x = 0
    x1 = W / 2 - (left + right) / 2
    return {"total": total, "r1": r1, "r2": r2, "x1": x1, "x2": x1 + d}


def lens(x1: float, y1: float, r1: float, x2: float, y2: float, r2: float) -> str:
    """The part two discs share, as a path of its own, or "" when they do not
    meet. The page also blends the discs, but a blend is computed in the
    screen's own colours: on a wide-gamut screen cyan times red is brown. The
    path is painted on top in the colour the two inks are meant to make."""
    d = math.hypot(x2 - x1, y2 - y1)
    if not r1 or not r2 or d >= r1 + r2:
        return ""
    if d <= abs(r1 - r2):                     # the smaller disc, whole
        x, y, r = (x1, y1, r1) if r1 < r2 else (x2, y2, r2)
        arcs = f"M{x - r:.4f} {y:.4f}a{r:.4f} {r:.4f} 0 1 1 {2 * r:.4f} 0a{r:.4f} {r:.4f} 0 1 1 {-2 * r:.4f} 0z"
    else:
        a = (d * d + r1 * r1 - r2 * r2) / (2 * d)
        h = math.sqrt(max(r1 * r1 - a * a, 0.0))
        ux, uy = (x2 - x1) / d, (y2 - y1) / d
        mx, my = x1 + a * ux, y1 + a * uy
        arcs = (f"M{mx + h * uy:.4f} {my - h * ux:.4f}"
                f"A{r1:.4f} {r1:.4f} 0 {int(a < 0)} 1 {mx - h * uy:.4f} {my + h * ux:.4f}"
                f"A{r2:.4f} {r2:.4f} 0 {int(d - a < 0)} 1 {mx + h * uy:.4f} {my - h * ux:.4f}z")
    return f'<path class="o" d="{arcs}"/>'


def venn(row, big: bool = False, name: str = "") -> Markup:
    """The picture of one tally. `row` has supported, contested, opposed and
    irrelevant. `name` ties the small picture in a list to the big one on the
    issue's page, so a browser that can will grow one into the other."""
    get = row.get if hasattr(row, "get") else lambda k, z=0: getattr(row, k, z)
    s, c, o, n = (int(get(k) or 0) for k in
                  ("supported", "contested", "opposed", "irrelevant"))
    p, y = layout(s, c, o, n), H / 2
    style = f' style="view-transition-name:{name}"' if name else ""
    out = [f'<svg class="venn{" big" if big else ""}" viewBox="0 0 {W} {H}"{style} '
           'aria-hidden="true" focusable="false">']
    if not p["total"]:                        # no ballots: two empty outlines
        out += [f'<circle class="ring" cx="{W / 2 - .3}" cy="{y}" r=".72"/>',
                f'<circle class="ring" cx="{W / 2 + .3}" cy="{y}" r=".72"/>']
    elif not p["r1"] and not p["r2"]:         # neither good nor bad: bare paper
        out.append(f'<circle class="ring" cx="{W / 2}" cy="{y}" r="1"/>')
    else:
        for k in ("1", "2"):
            if p["r" + k]:
                out.append(f'<circle class="{"g" if k == "1" else "b"}" '
                           f'cx="{p["x" + k]:.4f}" cy="{y}" r="{p["r" + k]:.4f}"/>')
        out.append(lens(p["x1"], y, p["r1"], p["x2"], y, p["r2"]))
        if big:
            l1, e1 = p["x1"] - p["r1"], p["x1"] + p["r1"]
            l2, e2 = p["x2"] - p["r2"], p["x2"] + p["r2"]
            spans = [("on", s, l1, l2 if c and l2 > l1 else e1),
                     ("both", c, max(l1, l2), min(e1, e2)),
                     ("on", o, e1 if c and e1 < e2 else l2, e2)]
            for cls, count, a, b in spans:
                if count and b - a > .3:
                    size = min(.3, (b - a) * .36)
                    out.append(f'<text class="{cls}" x="{(a + b) / 2:.3f}" y="{y + size * .34:.3f}" '
                               f'font-size="{size:.3f}">{round(100 * count / p["total"])}%</text>')
    return Markup("".join(out) + "</svg>")


def reading(row) -> str:
    """Which of the four readings leads: its name, "split" on a tie, "" without ballots."""
    get = row.get if hasattr(row, "get") else lambda k, z=0: getattr(row, k, z)
    counts = sorted(((int(get(k) or 0), k) for k in
                     ("supported", "contested", "opposed", "irrelevant")), reverse=True)
    if not counts[0][0]:
        return ""
    return "split" if counts[0][0] == counts[1][0] else counts[0][1]


def cover(title: str) -> Markup:
    """A jacket for a book in the library: the two inks, placed by its title."""
    import random
    rng = random.Random(title)
    out = ['<svg class="jacket" viewBox="0 0 3 4" preserveAspectRatio="xMidYMid slice" aria-hidden="true">']
    # Both discs reach into the sheet and stay below the title at its top.
    side = rng.choice((-1, 1))
    discs = []
    for ink, s in (("g", side), ("b", -side)):
        r = rng.uniform(.75, 1.35)
        x = 1.5 + s * rng.uniform(.35, .95)
        y = max(rng.uniform(2.1, 3.3), 1.5 + r)
        out.append(f'<circle class="{ink}" cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>')
        discs += [round(x, 2), round(y, 2), round(r, 2)]
    out.append(lens(*discs))
    return Markup("".join(out) + "</svg>")
