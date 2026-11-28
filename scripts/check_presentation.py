"""Check relative links, manuscript presentation, and the offline visual."""
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit


def main():
    root = Path(__file__).resolve().parents[1]
    paper = root / "paper"
    hashes = json.loads((paper / "BUILD_RECEIPT.json").read_text())["sha256"]
    assert set(hashes) == {"manuscript.tex", "references.bib", "manuscript.pdf"}
    for name, expected in hashes.items():
        if hashlib.sha256((paper / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Paper build receipt differs for {name}")
    tex = (paper / "manuscript.tex").read_text()
    assert re.search(r"\\documentclass\[[^\]]*a4paper[^\]]*\]\{amsart\}", tex)
    assert r"\bibliography{references}" in tex and r"\begin{abstract}" in tex
    assert not re.search(r"\\author\s*\{[^}]+\}", tex)
    assert (paper / "manuscript.pdf").read_bytes().startswith(b"%PDF-")
    assert (paper / "references.bib").stat().st_size > 0
    for doc in root.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        for href in re.findall(r"\]\(([^\s)]+)\)", doc.read_text()):
            link = urlsplit(href)
            if link.scheme or not link.path:
                continue
            dest = (doc.parent / unquote(link.path)).resolve()
            if root not in dest.parents or not dest.is_file():
                raise ValueError(f"Broken or external local link in {doc.name}: {href}")
    visual = root / "visualization"
    assert (visual / "edits.gif").read_bytes()[:6] in {b"GIF87a", b"GIF89a"}
    with zipfile.ZipFile(visual / "explorer.zip") as archive:
        assert archive.namelist() == ["explorer.html"] and archive.testzip() is None
        assert archive.read("explorer.html") == (visual / "explorer.html").read_bytes()
    print("Manuscript, relative links, GIF and self-contained explorer passed.")


if __name__ == "__main__":
    main()
