# Fjell on GitHub

[![Fjell. One record, many forms.](art/fjord.jpg)](https://getfjell.com/)

[Organization profile](profile/README.md) · [Field guide](https://getfjell.com/) · [Library map](https://getfjell.com/architecture.html) · [Agent guides](https://getfjell.com/agents.html)

This repository holds the public organization profile, Fjell mark and repository covers. Each image illustrates a role in the data model. A squirrel stores a pine cone for Cache. A bridge carries a train across the fjord for Item Bridge. Rings of a pine tree record the past for Time.

Use [the vector mark](brand/fjell.svg) or the [512px PNG](brand/fjell-512.png) for a square icon. A cover is decorative. Always keep the project name, install status and essential links in readable Markdown as well.

## Render the covers

The input is the public assets directory of the illustrated Fjell site, including its locally served fonts, prints and panorama. Use the same revision as the guide. See [the catalog](catalog.json) for the project names, languages, descriptions and artwork. Install Playwright with Chromium for Python in a disposable environment. Set `FJELL_BROWSER_CHROMIUM` for an existing browser.

```sh
python render.py /path/to/field-guide/assets
python render.py /path/to/field-guide/assets cache python-cache rust-cache
```

The first command renders every cover. The second limits the work to three. Check the letterforms, thumbnail crop, text and contrast on both light and dark backgrounds. Keep the labels short enough to fit without shrinking the type. A change to this directory must never publish an application package.
