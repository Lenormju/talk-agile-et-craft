"""Inline every local asset of a mkslides build into one self-contained HTML file.

Usage: uv run scripts/inline_html.py public/index.html dist/talk.html
"""
import base64
import mimetypes
import re
import sys
from pathlib import Path
from urllib.parse import unquote

mimetypes.add_type("font/woff", ".woff")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("image/webp", ".webp")


def is_local(ref: str) -> bool:
    return not re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", ref, re.I)


def resolve(base: Path, ref: str) -> Path:
    return base / unquote(ref.split("?")[0].split("#")[0])


def data_uri(path: Path) -> str:
    mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


def inline_css_urls(css: str, base: Path) -> str:
    def repl(m: re.Match) -> str:
        ref = m.group(2)
        if not is_local(ref):
            return m.group(0)
        return f"url({data_uri(resolve(base, ref))})"

    return re.sub(r"url\(\s*(['\"]?)([^'\")]+)\1\s*\)", repl, css)


def main(src: Path, dst: Path) -> None:
    base = src.parent
    html = src.read_text(encoding="utf-8")

    def attr(m: re.Match) -> str:
        ref = m.group("ref")
        if not is_local(ref):
            return m.group(0)
        return f'{m.group("pre")}{data_uri(resolve(base, ref))}"'

    # <img src> and reveal.js background attributes (not <script src>, handled below)
    html = re.sub(r'(?P<pre><img\b[^>]*?\ssrc=")(?P<ref>[^"]+)"', attr, html)
    html = re.sub(
        r'(?P<pre>\bdata-background-(?:image|video)=")(?P<ref>[^"]+)"', attr, html
    )

    def link(m: re.Match) -> str:
        ref = m.group("ref")
        if not is_local(ref):
            return m.group(0)
        path = resolve(base, ref)
        css = inline_css_urls(path.read_text(encoding="utf-8"), path.parent)
        return f"<style>\n{css}\n</style>"

    html = re.sub(
        r'<link\s+rel="stylesheet"\s+href="(?P<ref>[^"]+)"\s*/?>', link, html
    )

    def script(m: re.Match) -> str:
        ref = m.group("ref")
        if not is_local(ref):
            return m.group(0)
        js = resolve(base, ref).read_text(encoding="utf-8")
        return "<script>\n" + js.replace("</script", "<\\/script") + "\n</script>"

    html = re.sub(
        r'<script\s+src="(?P<ref>[^"]+)"\s*></script>', script, html
    )

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(html, encoding="utf-8")
    print(f"{dst} ({dst.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
