# Work on Fjell’s GitHub presentation

This is the public GitHub profile and art repository. Keep private information out of all assets and metadata. Do not introduce global community files, workflows or organization rules as a side effect of an art change.

For implementation work, begin with the [agent guide](https://getfjell.com/agents.html) and [library manifest](https://getfjell.com/components.json). Choose a repository based on the guarantee the caller needs, for example a guarded write or a point-in-time answer. Start with a local failing example. Distinguish stable packages, source releases and previews.

For an art change, check the profile in `profile/README.md`, the matching `catalog.json` entry, visible link names and the target page. Render only the affected art using the README instructions. Verify each affected link, language and thumbnail. Pin references to images from other repositories to a reviewed commit. Preserve existing source links and release status.

Use [Navigator](https://getfjell.com/navigator.html) when comparing operations and [the role index](https://getfjell.com/agents/index.json) to check the proposed test. Match each reference check to its exact source and runtime. Keep these results separate from checks performed on a reader’s own application. Run `python3 verify.py /path/to/field-guide/public` against the candidate build before publishing a profile change. Test a narrow display and a wide display. Confirm that a reader can reach each example and book with images disabled.
