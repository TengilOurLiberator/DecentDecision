"""The library: a list read from a folder, and works served in a sandbox."""

import pytest

from app import main as dd

pytestmark = pytest.mark.asyncio(loop_scope="session")

LIST = '''
[[item]]
kind = "book"
title = "A <Book>"
about = "About it."
size = "12 pages"
files = [{ file = "a-book.pdf", label = "Read (PDF)" }, { file = "gone.pdf" }]

[[item]]
kind = "news"
title = "Old issue"
date = "2026-11-02"
files = [{ file = "old.html" }]

[[item]]
kind = "news"
title = "New issue"
date = "2026-12-23"
files = [{ file = "new.html" }]

[[item]]
kind = "book"
title = "Not there"
files = [{ file = "missing.pdf" }, { file = "../library.toml" }]
'''


@pytest.fixture
def library(tmp_path, monkeypatch):
    (tmp_path / "files").mkdir()
    (tmp_path / "library.toml").write_text(LIST, encoding="utf-8")
    (tmp_path / "files" / "a-book.pdf").write_bytes(b"%PDF-1.4 test")
    (tmp_path / "files" / "old.html").write_text("<html><body><p>old</p></body></html>")
    (tmp_path / "files" / "new.html").write_text(
        "<html><body class='x'><script>1</script><p>new</p></body></html>")
    (tmp_path / "files" / "unlisted.html").write_text("<body>secret</body>")
    monkeypatch.setattr(dd, "LIBRARY_DIR", str(tmp_path))
    return tmp_path


async def test_the_page_lists_what_is_there(client, library):
    r = await client.get("/library")
    assert r.status_code == 200
    assert "A &lt;Book&gt;" in r.text and 'href="/library/read/a-book.pdf"' in r.text
    # A missing file drops its link, and an entry with no file left is not shown.
    assert "gone.pdf" not in r.text and "Not there" not in r.text
    # News is newest first, whatever the order in the list.
    assert r.text.index("New issue") < r.text.index("Old issue")
    assert 'href="/library"' in (await client.get("/")).text
    assert "/library</loc>" in (await client.get("/sitemap.xml")).text


async def test_an_empty_or_broken_list_is_an_empty_page(client, library):
    (library / "library.toml").write_text("this is not [valid toml")
    r = await client.get("/library")
    assert r.status_code == 200 and "Nothing here yet." in r.text


async def test_a_page_is_served_sandboxed_with_the_way_back(client, library):
    r = await client.get("/library/read/new.html")
    csp = r.headers["content-security-policy"]
    assert r.status_code == 200 and csp.startswith("sandbox allow-scripts")
    # Its own origin: it may never be given this site's.
    assert "allow-same-origin" not in csp and "default-src 'none'" in csp
    assert "<body class='x'><div" in r.text and 'href="/library"' in r.text
    assert "made with Claude" in r.text and "<p>new</p>" in r.text
    # The rest of the site keeps its own policy.
    assert "sandbox" not in (await client.get("/library")).headers["content-security-policy"]


async def test_a_pdf_is_served_as_a_pdf(client, library):
    r = await client.get("/library/read/a-book.pdf")
    assert r.status_code == 200 and r.headers["content-type"] == "application/pdf"
    assert r.content.startswith(b"%PDF") and "sandbox" not in r.headers["content-security-policy"]


async def test_only_listed_files_are_served(client, library):
    for name in ("unlisted.html", "missing.pdf", "library.toml", "..%2Flibrary.toml",
                 "A-BOOK.PDF", "new.html%00.pdf"):
        assert (await client.get(f"/library/read/{name}")).status_code == 404, name
