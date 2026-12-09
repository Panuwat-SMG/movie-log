#!/usr/bin/env python3
"""Make small inline JPEGs for the DB `img` field (data:image/jpeg;base64,...), and verify them.

Usage:
  python3 scripts/inline.py <image> poster    # 160px wide, q55
  python3 scripts/inline.py <image> person    # 120x120 crop (centre, upper third), q55
      -> writes <image-stem>.<kind>.jpg and .b64, prints paths, size and sha256 of the base64
  python3 scripts/inline.py --check <db_query as_file output> <doc-id> <file.b64>
      -> exit 0 if the stored img equals data:image/jpeg;base64,<file.b64>
"""
import base64, hashlib, json, os, sys
from PIL import Image

PREFIX = "data:image/jpeg;base64,"


def make(src, kind):
    im = Image.open(src)
    if im.mode in ("P", "LA", "RGBA"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = im.convert("RGB")
    if kind == "poster":
        w = 160
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    elif kind == "person":
        m = min(im.size)
        x = (im.width - m) // 2
        y = max(0, (im.height - m) // 4)
        im = im.crop((x, y, x + m, y + m)).resize((min(120, m),) * 2, Image.LANCZOS)
    else:
        raise SystemExit("kind must be poster or person")
    stem = os.path.splitext(src)[0] + "." + kind
    im.save(stem + ".jpg", "JPEG", quality=55, optimize=True)
    b64 = base64.b64encode(open(stem + ".jpg", "rb").read()).decode()
    open(stem + ".b64", "w").write(b64)
    print(stem + ".jpg", stem + ".b64", len(b64), hashlib.sha256(b64.encode()).hexdigest()[:16])


def check(qfile, doc_id, b64file):
    want = PREFIX + open(b64file).read().strip()
    for line in open(qfile):
        if "{" not in line:
            continue
        d = json.loads(line[line.index("{"):])
        if d.get("id") == doc_id:
            ok = d["data"].get("img") == want
            print("MATCH" if ok else "MISMATCH", doc_id, "version", d.get("version"))
            sys.exit(0 if ok else 1)
    print("NOT FOUND", doc_id)
    sys.exit(2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 4 and a[0] == "--check":
        check(*a[1:])
    elif len(a) == 2:
        make(*a)
    else:
        raise SystemExit(__doc__)
