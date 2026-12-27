# Fjell on GitHub

This repository contains the [Fjell organization profile](profile/README.md), project catalog, shared logos and repository covers.

For installation and API documentation, see the [SQLite QuickStart](https://getfjell.com/getting-started.html#sqlite), [library reference](https://getfjell.com/components.html) and [language support matrix](https://getfjell.com/languages.html#matrix). Each package page lists the source revision, public entry points and verification steps.

[Runnable examples](https://getfjell.com/example-node.html) · [Storage adapters](https://getfjell.com/storage.html) · [Books](https://getfjell.com/books.html) · [Agent guides](https://getfjell.com/agents.html#component-guides)

Use [the vector mark](brand/fjell.svg) or the [512px PNG](brand/fjell-512.png) for a square icon. A cover is decorative. Always keep the project name, install status and essential links in readable Markdown as well.

## Render the covers

The input is the public assets directory of the Fjell documentation site, including its locally served fonts, prints and panorama. Use the same revision as the guide. See [the catalog](catalog.json) for the project names, languages, descriptions and artwork. Install Playwright with Chromium for Python in a disposable environment. Set `FJELL_BROWSER_CHROMIUM` for an existing browser.

```sh
python render.py /path/to/field-guide/assets
python render.py /path/to/field-guide/assets cache python-cache rust-cache
```

The first command renders every cover. The second limits the work to three. Check the letterforms, thumbnail crop, text and contrast on both light and dark backgrounds. Keep the labels short enough to fit without shrinking the type. A change to this directory must never publish an application package.

## Verify the profile

Build the guide from its reviewed source revision. Run the following command with Python 3.11 or later.

```sh
python3 verify.py /path/to/field-guide/public
```

The offline check compares the repository list with the component catalog and agent index. It verifies unique covers, guide links, diagram anchors, programming languages and the exact edition of each book. It also checks profile links against local files and known GitHub project names. Check the rendered profile on GitHub separately after publishing.
