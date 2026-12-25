[![Fjell. One record, many forms. Open-source data libraries for TypeScript, Python and Rust.](https://raw.githubusercontent.com/fjellgrunn/.github/main/art/fjord.jpg)](https://getfjell.com/)

**[Start here](https://getfjell.com/getting-started.html)** &nbsp; · &nbsp; [Explore the libraries](https://getfjell.com/components.html) &nbsp; · &nbsp; [Try Fjell Studio](https://getfjell.com/studio/index.html) &nbsp; · &nbsp; [For coding agents](https://getfjell.com/agents.html)

## What makes it the same record?

Entry `0` on your November statement and entry `0` on mine have different owners. A SQL row can say that with three columns. A document path can say it with three segments of identity. A cached view has to remember which reader was allowed to see it, too.

Fjell carries a typed key through those changes. Start with a **PItem** for a record with its own identity, like an account. Use a **CItem** for a record that needs its parents, like a statement entry. Keep an independently owned record, like a merchant, behind a reference. [Follow the same purchase through five forms →](https://getfjell.com/bridge.html)

## Take a working example apart

| | Question | Try it |
| --- | --- | --- |
| [<img alt="Team jerseys" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/transfer.jpg" width="165">](https://getfjell.com/team.html) | **Can a transfer change last month’s score?** Sign a player, retry the change and inspect the match-day lineup. | [Fjell Cup](https://getfjell.com/team.html) · [Source](https://github.com/fjellgrunn/example-team) |
| [<img alt="A ledger and a calculator" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/ledger.jpg" width="165">](https://getfjell.com/rust-react.html) | **Can two APIs share one answer?** Edit a category in React, compare REST with GraphQL and run the Rust service on PostgreSQL. | [Travel ledger](https://getfjell.com/ledger/index.html) · [Source](https://github.com/fjellgrunn/example-rust-react) |
| [<img alt="Bridges between islands" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/shops.jpg" width="165">](https://getfjell.com/graph.html) | **Do two purchases mean two shops?** Resolve a shared merchant, then turn off directory access and run the same query. | [Graph lab](https://getfjell.com/graph.html) · [Source](https://github.com/fjellgrunn/graph-api) |

## Choose the smallest piece that fits

| Work | TypeScript | Python | Rust |
| --- | --- | --- | --- |
| Define identity | [Types](https://github.com/fjellgrunn/types) | [Types](https://github.com/fjellgrunn/python-types) | [Types](https://github.com/fjellgrunn/rust-types) |
| Store in SQL | [Sequelize](https://github.com/fjellgrunn/lib-sequelize) | [SQL](https://github.com/fjellgrunn/python-lib-sql) | [SQL](https://github.com/fjellgrunn/rust-lib-sql) |
| Read a graph | [Graph API](https://github.com/fjellgrunn/graph-api) | [Graph API](https://github.com/fjellgrunn/python-graph-api) | [Graph API](https://github.com/fjellgrunn/rust-graph-api) |
| Cache a view | [Cache](https://github.com/fjellgrunn/cache) | [Cache](https://github.com/fjellgrunn/python-cache) | [Cache](https://github.com/fjellgrunn/rust-cache) |
| Move a snapshot | [Bridge](https://github.com/fjellgrunn/bridge) | [Bridge](https://github.com/fjellgrunn/python-bridge) | [Bridge](https://github.com/fjellgrunn/rust-bridge) |

[Compare implementations and release status](https://getfjell.com/languages.html#matrix) before installing. The guide distinguishes stable npm packages, source releases and previews. A shared model still leaves transactions, access checks and freshness policies to the application and its store.

**Working with an agent?** Give it a concrete question, a small fixture and the expected answer. Start with the [playbooks](https://getfjell.com/agents.html), check the result with [Doctor](https://github.com/fjellgrunn/doctor) and keep a failing example in [Conformance](https://github.com/fjellgrunn/conformance).
