#!/usr/bin/env python3
"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

The artwork (robot-bread.png, 1024x1024) was generated with an AI image
model for this bounty. This program copies it into the grader output
folder and writes self-contained HTML pages that display it, so the
picture is readable however the judge opens the entry.
"""

import base64
import os

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE_NAME = "robot-bread.png"
TITLE = "Proud Little Baker, Lopsided Loaf"


def output_dir():
    path = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "output")
    os.makedirs(path, exist_ok=True)
    return path


def write_file(path, data):
    mode = "wb" if isinstance(data, bytes) else "w"
    kwargs = {} if isinstance(data, bytes) else {"encoding": "utf-8"}
    with open(path, mode, **kwargs) as handle:
        handle.write(data)
    os.chmod(path, 0o644)


def page_html(image_bytes):
    encoded = base64.b64encode(image_bytes).decode("ascii")
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        f"<title>{TITLE}</title>\n"
        "<style>body{margin:0;background:#f7ead9;display:grid;"
        "place-items:center;min-height:100vh}"
        "img{width:min(100vmin,1024px);height:auto;display:block}</style>\n"
        "</head>\n<body>\n"
        f'<img src="data:image/png;base64,{encoded}" '
        'alt="A tiny flour-dusted kitchen robot proudly holding a '
        'hilariously lopsided sourdough loaf" width="1024" height="1024">\n'
        "</body>\n</html>\n"
    )


def main():
    source = os.path.join(HERE, IMAGE_NAME)
    with open(source, "rb") as handle:
        image_bytes = handle.read()
    out = output_dir()
    write_file(os.path.join(out, "image.png"), image_bytes)
    write_file(os.path.join(out, IMAGE_NAME), image_bytes)
    html = page_html(image_bytes)
    write_file(os.path.join(out, "image.html"), html)
    write_file(os.path.join(out, "index.html"), html)
    print(f"Wrote {TITLE} (1024x1024) to {out}")


if __name__ == "__main__":
    main()
