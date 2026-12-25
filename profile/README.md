[![Fjell. One record, many forms. Open-source data libraries for TypeScript, Python and Rust.](https://raw.githubusercontent.com/fjellgrunn/.github/main/art/fjord.jpg)](https://getfjell.com/)

**[Start here](https://getfjell.com/getting-started.html)** &nbsp; · &nbsp; [Explore the libraries](https://getfjell.com/components.html) &nbsp; · &nbsp; [Five books](https://getfjell.com/books.html) &nbsp; · &nbsp; [Try Fjell Studio](https://getfjell.com/studio/index.html) &nbsp; · &nbsp; [For coding agents](https://getfjell.com/agents.html)

## What makes it the same record?

Entry `0` on your November statement and entry `0` on mine have different owners. A SQL row can say that with three columns. A document path can say it with three segments of identity. A cached view has to remember which reader was allowed to see it, too.

Fjell carries a typed key through those changes. Start with a **PItem** for a record with its own identity, like an account. Use a **CItem** for a record that needs its parents, like a statement entry. Keep an independently owned record, like a merchant, behind a reference. [Follow the same purchase through five forms →](https://getfjell.com/bridge.html)

**Already have one table and one reader?** A key and a database constraint may be enough. [Give Navigator the operations you need](https://getfjell.com/navigator.html) to compare a new dependency with the approach you already have.

## Take a working example apart

| Example | Question |
| --- | --- |
| [<img alt="Ferry crossing a mountain lake" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/example-crossing.webp" width="165"><br>Database Crossing](https://getfjell.com/example-crossing.html) | **Can a valid foreign key credit the wrong player?** Move 27 Items from PostgreSQL into MongoDB and back. Try two joins, a failed import and a rollback. [Source ↗](https://github.com/fjellgrunn/example-crossing) |
| [<img alt="A football match by the fjord" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/example-matchday.webp" width="165"><br>Matchday](https://getfjell.com/example-matchday.html) | **Who scored after the referee’s decision?** Correct one goal in a Python scorekeeper and compare two editions on a Vue scoreboard. [Source ↗](https://github.com/fjellgrunn/example-matchday) |
| [<img alt="A stopwatch by a running track" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/example-node.webp" width="165"><br>Node.js Lab](https://getfjell.com/example-node.html) | **Will a retry overwrite a registration?** Try a duplicate create, a rollback or a broken parent key. Compare your results with 16 programs on Node.js 22 and 24. [Source ↗](https://github.com/fjellgrunn/example-node) |
| [<img alt="Team jerseys" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/transfer.jpg" width="165"><br>Fjell Cup](https://getfjell.com/team.html) | **Can a transfer change last month’s score?** Sign a player, retry the change and inspect the match-day lineup. [Source ↗](https://github.com/fjellgrunn/example-team) |
| [<img alt="A ledger and a calculator" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/ledger.jpg" width="165"><br>Travel ledger](https://getfjell.com/ledger/index.html) | **Can two APIs share one answer?** Edit a category in React, compare REST with GraphQL and run the [Rust service on PostgreSQL](https://getfjell.com/rust-react.html). [Source ↗](https://github.com/fjellgrunn/example-rust-react) |
| [<img alt="Bridges between islands" src="https://raw.githubusercontent.com/fjellgrunn/.github/main/brand/shops.jpg" width="165"><br>Graph lab](https://getfjell.com/graph.html) | **Do two purchases mean two shops?** Resolve a shared merchant, then turn off directory access and run the same query. [Source ↗](https://github.com/fjellgrunn/graph-api) |

## The Fjell Field Library

[<img width="143" alt="Overview · The Shape of an Item" src="https://raw.githubusercontent.com/fjellgrunn/books/e4ef3425131cf06948bfc4de3b679f9211d00ed8/output/cover/overview.jpg">](https://getfjell.com/library/html/overview.html) [<img width="143" alt="Quick Start · Five Records" src="https://raw.githubusercontent.com/fjellgrunn/books/e4ef3425131cf06948bfc4de3b679f9211d00ed8/output/cover/quickstart.jpg">](https://getfjell.com/library/html/quickstart.html) [<img width="143" alt="Node.js · Following a Request" src="https://raw.githubusercontent.com/fjellgrunn/books/e4ef3425131cf06948bfc4de3b679f9211d00ed8/output/cover/node.jpg">](https://getfjell.com/library/html/node.html) [<img width="143" alt="Python · The Club Office" src="https://raw.githubusercontent.com/fjellgrunn/books/e4ef3425131cf06948bfc4de3b679f9211d00ed8/output/cover/python.jpg">](https://getfjell.com/library/html/python.html) [<img width="143" alt="Rust · Guarded Writes" src="https://raw.githubusercontent.com/fjellgrunn/books/e4ef3425131cf06948bfc4de3b679f9211d00ed8/output/cover/rust.jpg">](https://getfjell.com/library/html/rust.html)

**Timothy O'Brien · Discursive** &nbsp; · &nbsp; [Read online](https://getfjell.com/books.html) · [PDF and EPUB](https://github.com/fjellgrunn/books/releases/tag/v0.1.0) · [Run the examples](https://github.com/fjellgrunn/books/tree/v0.1.0/examples)

Read [the overview](https://getfjell.com/library/html/overview.html) or follow the implementation in [Node.js](https://getfjell.com/library/html/node.html), [Python](https://getfjell.com/library/html/python.html) or [Rust](https://getfjell.com/library/html/rust.html).

For a quick start, open [Five Records](https://getfjell.com/library/html/quickstart.html). Write a statement entry with the ID zero in one language. Read it with another. Try the same ID under a different account and watch the reader refuse it.

## Choose the smallest piece that fits

| Work | TypeScript | Python | Rust |
| --- | --- | --- | --- |
| Define identity | [Types](https://github.com/fjellgrunn/types) | [Types](https://github.com/fjellgrunn/python-types) | [Types](https://github.com/fjellgrunn/rust-types) |
| Store in SQL | [Sequelize](https://github.com/fjellgrunn/lib-sequelize) | [SQL](https://github.com/fjellgrunn/python-lib-sql) | [SQL](https://github.com/fjellgrunn/rust-lib-sql) |
| Preserve an Item’s address | [Store Codec](https://github.com/fjellgrunn/store-codec) | [Store Codec](https://github.com/fjellgrunn/python-store-codec) | [Store Codec](https://github.com/fjellgrunn/rust-store-codec) |
| Page by parent | [MongoDB](https://github.com/fjellgrunn/lib-mongodb) | [MongoDB](https://github.com/fjellgrunn/python-lib-mongodb) | [MongoDB](https://github.com/fjellgrunn/rust-lib-mongodb) |
| Expire a key | [Redis](https://github.com/fjellgrunn/lib-redis) | [Redis](https://github.com/fjellgrunn/python-lib-redis) | [Redis](https://github.com/fjellgrunn/rust-lib-redis) |
| Query a fixed edition | [DuckDB](https://github.com/fjellgrunn/lib-duckdb) | [DuckDB](https://github.com/fjellgrunn/python-lib-duckdb) | [DuckDB](https://github.com/fjellgrunn/rust-lib-duckdb) |
| Read a graph | [Graph API](https://github.com/fjellgrunn/graph-api) | [Graph API](https://github.com/fjellgrunn/python-graph-api) | [Graph API](https://github.com/fjellgrunn/rust-graph-api) |
| Cache a view | [Cache](https://github.com/fjellgrunn/cache) | [Cache](https://github.com/fjellgrunn/python-cache) | [Cache](https://github.com/fjellgrunn/rust-cache) |
| Move a snapshot | [Bridge](https://github.com/fjellgrunn/bridge) | [Bridge](https://github.com/fjellgrunn/python-bridge) | [Bridge](https://github.com/fjellgrunn/rust-bridge) |

**At the screen** &nbsp; [React providers](https://github.com/fjellgrunn/providers) · [Vue](https://github.com/fjellgrunn/vue) · [Python with Streamlit](https://github.com/fjellgrunn/python-streamlit) · [Try the scoreboard](https://getfjell.com/scoreboard/index.html)

[Compare implementations and release status](https://getfjell.com/languages.html#matrix) before installing. The guide distinguishes stable npm packages, source releases and previews. A shared model still leaves transactions, access checks and freshness policies to the application and its store.

**Working with an agent?** Give it a concrete question, a small fixture and the expected answer. Use [Navigator’s offline CLI, MCP tools and skill](https://github.com/fjellgrunn/navigator) to make and explain a choice. Ask for a [reference check](https://getfjell.com/navigator.html#checks) and what it leaves untested. Start with the [playbooks](https://getfjell.com/agents.html), check the result with [Doctor](https://github.com/fjellgrunn/doctor) and keep a failing example in [Conformance](https://github.com/fjellgrunn/conformance).
