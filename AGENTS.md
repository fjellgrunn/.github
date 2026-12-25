# Using .github with an agent

The organization landing page helps readers find the implementation and its published artifact. Verify the destination before suggesting an install.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `profile/README.md`. This project provides reference material. Follow the cited implementation to test a runtime claim.

Follow the component link from the public profile. Check the repository slug, intended language, visible text without artwork and release command against a current manifest.

**Skip it when appropriate.** A user who already has a lockfile should start with the package and revision recorded there.

**First test.** Compare a preview and an npm project with a similar name. The preview must not acquire an invented registry install command.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Work on Fjell’s GitHub presentation

This is the public GitHub profile and art repository. Keep private information out of all assets and metadata. Do not introduce global community files, workflows or organization rules as a side effect of an art change.

For implementation work, begin with the [agent guide](https://getfjell.com/agents.html) and [library manifest](https://getfjell.com/components.json). Choose a repository based on the guarantee the caller needs, for example a guarded write or a point-in-time answer. Start with a local failing example. Distinguish stable packages, source releases and previews.

For an art change, check the profile in `profile/README.md`, the matching `catalog.json` entry, visible link names and the target page. Render only the affected art using the README instructions. Verify each affected link, language and thumbnail. Pin references to images from other repositories to a reviewed commit. Preserve existing source links and release status.

Use [Navigator](https://getfjell.com/navigator.html) when comparing operations and [the role index](https://getfjell.com/agents/index.json) to check the proposed test. Match each reference check to its exact source and runtime. Keep these results separate from checks performed on a reader’s own application. Run `python3 verify.py /path/to/field-guide/public` against the candidate build before publishing a profile change. Test a narrow display and a wide display. Confirm that a reader can reach each example and book with images disabled.
