#!/usr/bin/env python3
"""Joins index.html and assets/ into one HTML file that works offline (the copy that goes to Drive as paywall.html).
Usage: python3 build-single-file.py /path/to/paywall.html"""
import base64, pathlib, re, sys
here = pathlib.Path(__file__).parent
mime = {".woff2": "font/woff2", ".jpg": "image/jpeg", ".png": "image/png"}
html = (here / "index.html").read_text(encoding="utf-8")
def inline(m):
    f = here / "assets" / m.group(1)
    return "url(data:%s;base64,%s)" % (mime[f.suffix], base64.b64encode(f.read_bytes()).decode())
out, n = re.subn(r"url\(assets/([A-Za-z0-9._-]+)\)", inline, html)
assert "assets/" not in out, "a file under assets/ is still linked"
pathlib.Path(sys.argv[1]).write_text(out, encoding="utf-8")
print("inlined %d files, %d bytes" % (n, len(out.encode())))
