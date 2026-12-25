"""Render the organization masthead and selected README covers locally.

Pass the directory containing the illustrated Fjell guide's assets. All fonts
and images are local. No external requests, analytics or remote dependencies.
"""

import argparse
import base64
import json
import os
from functools import lru_cache
from html import escape
from mimetypes import guess_type
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
PALETTES = {
    "Python": ("#f7e8bb", "#96552c", "#113c3a"),
    "TypeScript": ("#ddefea", "#22595f", "#0c3636"),
    "Rust": ("#f7e3d3", "#963d1b", "#3e281e"),
}
DEFAULT = ("#f9f2e6", "#994018", "#0c3636")
ART = ROOT / "art"


@lru_cache(maxsize=6)
def local(path):
    mime = guess_type(path.name)[0]
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def fonts(assets):
    return f"""@font-face {{font-family: DM; src:url("{local(assets / "fonts/dm-sans.woff2")}"); font-weight:100 900}}
@font-face {{font-family: Fraunces; src:url("{local(assets / "fonts/fraunces.woff2")}"); font-weight:100 900}}
* {{box-sizing:border-box}}
body {{margin:0;font-family:DM,sans-serif;overflow:hidden}}
strong,h1 {{font-family:Fraunces,serif;font-weight:590;letter-spacing:-.055em;line-height:1;margin:0}}
b {{display:flex;align-items:center;gap:15px}}
.logo {{width:65px;height:65px;border-radius:15px}}
strong {{font-size:53px}}
"""


def render(browser, html, output, width, height):
    page = browser.new_page(
        viewport={"width": width, "height": height}, device_scale_factor=1
    )
    page.route("http://**/*", lambda r: r.abort())
    page.route("https://**/*", lambda r: r.abort())
    page.set_content('<!doctype html><meta charset="utf-8">' + html)
    page.evaluate("""async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(img=>img.decode()));
      if ([...document.fonts].some(font=>font.status !== 'loaded')) throw Error('missing typeface');
      for (const el of document.querySelectorAll('h1, p, b')) {
        if(el.scrollWidth>el.clientWidth+1 || el.getBoundingClientRect().bottom>innerHeight)
          throw Error('text outside cover: '+el.textContent);
      }
    }""")
    page.screenshot(path=output, type="jpeg", quality=91)
    page.close()


def cover(browser, folder, name, record):
    title, sub, label = [escape(record[x]) for x in ("title", "description", "label")]
    background, accent, ink = PALETTES.get(label, DEFAULT)
    picture = folder / "prints" / (record["art"] + ".webp")
    if not picture.exists():
        picture = ROOT / "brand" / picture.name
    assert picture.is_file(), picture
    html = f"""<style>{fonts(folder)}
main {{color:{ink};height:394px;width:870px;padding:52px 50px 40px 68px;background:{background};
        border-left:14px solid {accent}}}
b {{line-height:1;color:#0c3636}}
i {{height:36px;background:{accent};margin:0 10px;width:2px;transform:rotate(22deg)}}
span {{color:{accent};font:760 28px/1 DM;letter-spacing:.055em;text-transform:uppercase}}
h1 {{font-size:{82 if len(title) > 13 else 91}px;margin:48px 0 24px;white-space:nowrap}}
p {{font:510 34px/1.3 DM;letter-spacing:-.02em;margin:0;white-space:nowrap}}
.art {{position:absolute;right:0;top:0;width:600px;height:394px;object-fit:cover}}
</style>
<main><b><img class="logo" src="{local(ROOT / "brand/fjell.svg")}"><strong>Fjell</strong><i></i><span>{label}</span></b>
<h1>{title}</h1><p>{sub}</p></main>
<img class="art" src="{local(picture)}">"""
    render(browser, html, ART / (name + ".jpg"), 1470, 394)


def masthead(browser, folder):
    html = f"""<style>{fonts(folder)}
main {{width:1500px;height:660px;padding:73px 76px;color:#0c3636}}
.logo {{height:90px;width:90px;border-radius:19px}}
strong {{font-size:88px}}
b {{gap:21px;line-height:1}}
h1 {{font-size:95px;line-height:.99;margin-top:52px;font-weight:545}}
.art {{width:1500px;height:750px;position:absolute;z-index:-1;inset:0}}
p {{font:680 30px DM;letter-spacing:.01em;margin-top:29px}}
em {{font-style:normal;margin-inline:10px;color:#9a3f1c}}
</style>
<img class="art" src="{local(folder / "panorama.webp")}">
<main><b><img class="logo" src="{local(ROOT / "brand/fjell.svg")}"><strong>Fjell</strong></b>
<h1>One record,<br>many forms.</h1><p>TypeScript <em>·</em> Python <em>·</em> Rust</p></main>"""
    render(browser, html, ART / "fjord.jpg", 1500, 660)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assets", type=Path)
    parser.add_argument("repos", nargs="*")
    opts = parser.parse_args()
    folder = opts.assets.resolve()
    ART.mkdir(exist_ok=True)
    catalog = json.loads((ROOT / "catalog.json").read_text())
    with sync_playwright() as pw:
        browser = pw.chromium.launch(
            executable_path=os.getenv("FJELL_BROWSER_CHROMIUM")
        )
        if not opts.repos or "fjord" in opts.repos:
            masthead(browser, folder)
        for name, record in sorted(catalog.items()):
            if not opts.repos or name in opts.repos:
                cover(browser, folder, name, record)
                print(name)
        browser.close()
