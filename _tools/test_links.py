"""Repository link rewriting preserves enclosing punctuation and code spans."""
from pathlib import Path
from tempfile import TemporaryDirectory
from bs4 import BeautifulSoup
import build

cases = [
    ("([source](../src/gfx/themes.cpp)), after.\n", "https://github.com/NathanNeurotic/RiptOPL/blob/test-sha/src/gfx/themes.cpp"),
    ("See [nested](https://example.com/a(b)).\n", "https://example.com/a(b)"),
    ("`[literal](../src/file.cpp)` and [source](../src/file.cpp).\n", "https://github.com/NathanNeurotic/RiptOPL/blob/test-sha/src/file.cpp"),
]
with TemporaryDirectory() as directory:
    path = Path(directory) / "guide.md"
    for text, expected in cases:
        path.write_text(text, encoding="utf-8")
        result = build.convert_doc(path, "docs/guide.md", "test-sha")
        soup = BeautifulSoup(build.MD.render(result), "html.parser")
        assert soup.find("a")["href"] == expected, result
        assert soup.get_text() == BeautifulSoup(build.MD.render(text), "html.parser").get_text()
        if "`[literal]" in text:
            assert "`[literal](../src/file.cpp)`" in result
print("PASS: parenthesized references, balanced URL parentheses and literal code links")
