# Fjell on GitHub

[![Fjell. One record, many forms.](art/fjord.jpg)](https://getfjell.com/)

[Organization profile](profile/README.md) · [Field guide](https://getfjell.com/) · [Library map](https://getfjell.com/architecture.html) · [Agent guides](https://getfjell.com/agents.html)

New to Fjell? [Read the five books](https://getfjell.com/books.html), [trace a goal through PostgreSQL and MongoDB](https://getfjell.com/example-crossing.html) or [compare storage operations](https://getfjell.com/storage.html). [Navigator](https://getfjell.com/navigator.html) explains when a dependency helps and which test could change that decision.

For a coding assistant, [find a package guide](https://getfjell.com/agents.html#component-guides) or use [the offline reader](https://github.com/fjellgrunn/agent-guides). The component index records source revisions, package versions, public APIs and file digests. The [third edition](https://github.com/fjellgrunn/books/releases/tag/v0.3.0) shows how to turn a prompt into a reproducible experiment.

To check a specific package, try the [Node.js Lab](https://getfjell.com/example-node.html). Compare the result from a [published npm example](https://github.com/fjellgrunn/example-node) with a [reference check](https://getfjell.com/navigator.html#checks) before adding a dependency.

This repository holds the public organization profile, Fjell mark and repository covers. Each image illustrates a role in the data model. A squirrel stores a pine cone for Cache. A bridge carries a train across the fjord for Item Bridge. Rings of a pine tree record the past for Time.

Use [the vector mark](brand/fjell.svg) or the [512px PNG](brand/fjell-512.png) for a square icon. A cover is decorative. Always keep the project name, install status and essential links in readable Markdown as well.

## Render the covers

The input is the public assets directory of the illustrated Fjell site, including its locally served fonts, prints and panorama. Use the same revision as the guide. See [the catalog](catalog.json) for the project names, languages, descriptions and artwork. Install Playwright with Chromium for Python in a disposable environment. Set `FJELL_BROWSER_CHROMIUM` for an existing browser.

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
