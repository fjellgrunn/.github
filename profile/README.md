[![Fjell. One record, many forms. Open-source data libraries for TypeScript, Python and Rust.](https://raw.githubusercontent.com/fjellgrunn/.github/main/art/fjord.jpg)](https://getfjell.com/)

**[Start here](https://getfjell.com/getting-started.html)** &nbsp; · &nbsp; [Explore the libraries](https://getfjell.com/components.html) &nbsp; · &nbsp; [Five books](https://getfjell.com/books.html) &nbsp; · &nbsp; [Try Fjell Studio](https://getfjell.com/studio/index.html) &nbsp; · &nbsp; [For coding agents](https://getfjell.com/agents.html)

## What makes it the same record?

Entry `0` on your November statement and entry `0` on mine have different owners. A SQL row can say that with three columns. A document path can say it with three segments of identity. A cached view has to remember which reader was allowed to see it, too.

Fjell carries a typed key through those changes. Start with a **PItem** for a record with its own identity, like an account. Use a **CItem** for a record that needs its parents, like a statement entry. Keep an independently owned record, like a merchant, behind a reference. [Follow the same purchase through five forms →](https://getfjell.com/bridge.html)

**Already have one table and one reader?** A key and a database constraint may be enough. [Give Navigator the operations you need](https://getfjell.com/navigator.html) to compare a new dependency with the approach you already have.

## Give your coding agent one task

Start with the [guide for your package](https://getfjell.com/agents.html#component-guides). In Claude Code, point to the local `AGENTS.md` and adjacent `FJELL_AGENT.json`. In a chat without project access, attach the component's Markdown brief. Try this first.

> Find the installed package and its exact version or Git revision. Show how its public API identifies entry zero under two accounts. Propose a test that fails if a reader returns the other account’s entry. Before changing code, tell me when the existing database constraint would be enough.

The [offline guide reader](https://github.com/fjellgrunn/agent-guides) can match lockfile entries and check a package before installation. [Export one skill](https://getfjell.com/agents.html#skill-files) to bring its API map, task and checks into a project. Use [the two local MCP tools](https://github.com/fjellgrunn/agent-guides/blob/main/docs/clients.md#local-mcp) to find and read a single guide. Run an isolated check before accepting an answer.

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

Five 50-page books take a change from an initial brief through implementation and independent review. [Quick Start](https://getfjell.com/library/html/quickstart.html#introduction) shows how to brief an agent. [Fjell Basics](https://getfjell.com/library/html/overview.html#introduction) explains record identity across stores. Choose Node.js, Python or Rust for a working implementation.

[Try the lookup](https://getfjell.com/library/html/quickstart.html#task-1). Entry 0 in account A holds 1250 cents. Switch to B and the same entry number returns 900.

[<img width="143" alt="Fjell Basics" src="https://raw.githubusercontent.com/fjellgrunn/books/6f485563919ce23b40817b0c3712391101a8a1ff/output/cover/overview.jpg">](https://getfjell.com/library/html/overview.html) [<img width="143" alt="Fjell Quick Start" src="https://raw.githubusercontent.com/fjellgrunn/books/6f485563919ce23b40817b0c3712391101a8a1ff/output/cover/quickstart.jpg">](https://getfjell.com/library/html/quickstart.html) [<img width="143" alt="Fjell for Node.js" src="https://raw.githubusercontent.com/fjellgrunn/books/6f485563919ce23b40817b0c3712391101a8a1ff/output/cover/node.jpg">](https://getfjell.com/library/html/node.html) [<img width="143" alt="Fjell for Python" src="https://raw.githubusercontent.com/fjellgrunn/books/6f485563919ce23b40817b0c3712391101a8a1ff/output/cover/python.jpg">](https://getfjell.com/library/html/python.html) [<img width="143" alt="Fjell for Rust" src="https://raw.githubusercontent.com/fjellgrunn/books/6f485563919ce23b40817b0c3712391101a8a1ff/output/cover/rust.jpg">](https://getfjell.com/library/html/rust.html)

**Timothy O'Brien · Discursive** &nbsp; · &nbsp; [Read online](https://getfjell.com/books.html) · [PDF and EPUB](https://github.com/fjellgrunn/books/releases/tag/v0.3.0) · [Run the examples](https://github.com/fjellgrunn/books/tree/v0.3.0/examples)

Open [Fjell Basics](https://getfjell.com/library/html/overview.html#task-1) for the key and its SQL equivalent, or go straight to the commands for [Node.js](https://getfjell.com/library/html/node.html#task-1), [Python](https://getfjell.com/library/html/python.html#task-1) or [Rust](https://getfjell.com/library/html/rust.html#task-1).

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
