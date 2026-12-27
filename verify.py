"""Compare the public organization profile with a local Fjell guide build.

Uses the standard library only. Reads generated HTML, agent decisions, books,
and artwork without following external links or calling GitHub.
"""

import json
import re
from argparse import ArgumentParser
from functools import cache
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/fjellgrunn/"


class Inventory(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        element_id = dict(attrs).get("id")
        if element_id:
            self.ids.add(element_id)


@cache
def anchors(path):
    return Inventory(path).ids


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def guide(root, link, language=None):
    route = urlsplit(link)
    assert not route.netloc and not route.scheme, link
    page = (root / (unquote(route.path) or "index.html")).resolve()
    assert root in page.parents and page.is_file(), link
    if route.fragment:
        assert unquote(route.fragment) in anchors(page), link
    if language is not None:
        assert parse_qs(route.query).get("language") == [language], link


def check(root):
    catalog = read(ROOT / "catalog.json")
    components = read(root / "components.json")
    editions = read(root / "library/catalog.json")["volumes"]
    decisions = read(root / "agents/index.json")["roles"]
    named = {}
    roles = components["components"]
    assert set(decisions) == set(roles)
    for role, variants in roles.items():
        for lang, detail in variants.items():
            name = detail["repository"].removeprefix(GITHUB)
            assert "/" not in name and name not in named, name
            named[name] = (role, lang)
    expected = (
        set(named) | set(components["integrations"]) | {
            "docs-template", "sample-app", "agent-guides",
            "example-adaptive", "example-peer-apps", "application-mcp",
            "placement", "optimizer", "read-provider",
        }
    )
    assert set(catalog) == expected, set(catalog) ^ expected
    guides = read(root / "agent-docs/index.json")["components"]
    assert {row["id"] for row in guides} == (expected - {"agent-guides"}) | {"organization"}
    assert {row["id"] for row in guides if row["role"] in roles} == set(named)
    entry_points = anchors(root / "agents.html")
    for row in guides:
        assert "guide-" + row["id"] in entry_points
        contract = root / "agent-docs" / row["contract"]
        assert sha256(contract.read_bytes()).hexdigest() == row["hashes"]["FJELL_AGENT.json"]
    assert all(b["pages"] == 50 and b["chapters"][0]["part"] == "Introduction" for b in editions)
    covers = {
        f.stem: sha256(f.read_bytes()).hexdigest() for f in (ROOT / "art").glob("*.jpg")
    }
    assert set(covers) == expected | {"fjord"}
    assert len(set(covers.values())) == len(covers), "Repeated cover"
    for name, record in catalog.items():
        guide(root, record["page"], record.get("lang"))
        image = record["art"] + ".webp"
        assert (root / "prints" / image).is_file() or (
            ROOT / "brand" / image
        ).is_file(), image
        if name in named:
            assert named[name] == (record["family"], record["lang"]), name
            guide(root, record["diagram"], record["lang"])
    body = (ROOT / "profile/README.md").read_text(encoding="utf-8")
    links = re.findall(r'https://[^"()<>\s]+', body)
    raw = "https://raw.githubusercontent.com/fjellgrunn/"
    book_root = (
        raw + "books/" + components["integrations"]["books"]["commit"] + "/output/"
    )
    books = components["integrations"]["books"]
    assert GITHUB + "books/releases/tag/v" + books["version"] in links
    assert "https://getfjell.com/getting-started.html#sqlite" in links
    assert "https://getfjell.com/languages.html#matrix" in links
    assert "WHERE account_id = 'A' AND entry_id = 0" in body
    for book in editions:
        page = "https://getfjell.com/library/" + book["files"]["html"]["href"]
        assert f'[{book["title"]}]({page})' in body
        cover = book["files"]["jpg"]
        assert book_root + cover["href"] in links, book["id"]
        assert (
            sha256((root / "library" / cover["href"]).read_bytes()).hexdigest()
            == cover["sha256"]
        )
    for link in links:
        if link.startswith("https://getfjell.com/"):
            guide(root, link.removeprefix("https://getfjell.com/"))
        elif link.startswith(GITHUB):
            assert link.removeprefix(GITHUB).split("/")[0] in catalog, link
        elif link.startswith(raw + ".github/main/"):
            image = (ROOT / link.removeprefix(raw + ".github/main/")).resolve()
            assert ROOT in image.parents and image.is_file(), link
        else:
            assert (
                link.startswith(book_root)
                and (root / "library" / link.removeprefix(book_root)).is_file()
            ), link
    print(
        f"Verified {len(catalog)} repository covers, {len(named)} language variants, "
        f"{len(editions)} book covers and {len(links)} profile URLs."
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("public", type=Path, help="The guide's built public directory")
    check(parser.parse_args().public.resolve())
