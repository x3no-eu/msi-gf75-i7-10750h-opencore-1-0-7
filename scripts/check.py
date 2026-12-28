"""Check relative Markdown links and reject unexpected files in the docs archive."""
import pathlib
import re
import struct
import xml.etree.ElementTree as ET
import zlib

root = pathlib.Path(__file__).resolve().parents[1]
for folder in ("docs", "releases"):
    for path in (root / folder).rglob("*"):
        assert not path.is_symlink(), path
        if path.is_file():
            assert path.suffix in {".md", ".png", ".svg"}, path

for doc in root.rglob("*.md"):
    for url in re.findall(r'\]\(([^ )]+)', doc.read_text(encoding="utf-8")):
        if url.startswith(("https://", "#")):
            continue
        target = (doc.parent / url.split("#")[0]).resolve()
        assert root in target.parents and target.is_file(), (doc, url)

ET.parse(root / "docs/images/afterglow.svg")
for name, dimensions in [("tahoe", (1920, 1080)), ("microphone", (536, 844))]:
    data = (root / f"docs/images/{name}.png").read_bytes()
    assert data.startswith(b"\x89PNG\r\n\x1a\n")
    assert struct.unpack_from(">II", data, 16) == dimensions
    offset = 8
    compressed = bytearray()
    while offset < len(data):
        size, kind = struct.unpack_from(">I4s", data, offset)
        assert kind in (b"IHDR", b"IDAT", b"IEND"), kind
        end = offset + size + 8
        assert zlib.crc32(data[offset + 4:end]) == struct.unpack_from(">I", data, end)[0]
        if kind == b"IDAT":
            compressed.extend(data[offset + 8:end])
        offset = end + 4
    width, height = dimensions
    assert len(zlib.decompress(compressed)) == (width * 3 + 1) * height
    print(name, dimensions, "OK")
