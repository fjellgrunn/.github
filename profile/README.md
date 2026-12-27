# Fjell

Fjell is a set of open-source data access libraries for **TypeScript, Python and Rust**. Use them to identify records, validate relationships, read and write data in a database, and expose selected fields through an API.

[Run a SQLite query](https://getfjell.com/getting-started.html#sqlite) · [Browse the APIs](https://getfjell.com/components.html) · [Compare language support](https://getfjell.com/languages.html#matrix)

## Read a record by key

Fjell calls a record an [Item](https://getfjell.com/items.html). A primary Item has its own identifier. A contained Item also needs the keys of its parents.

For example, the primary key of a table of account entries is `(account_id, entry_id)`. Two accounts can each have an entry numbered `0`. To select one row, include both columns.

```sql
SELECT cents FROM entries
WHERE account_id = 'A' AND entry_id = 0;
```

The corresponding Fjell key contains the record type, its local ID and the location of its parent.

```json
{
  "kt": "entry",
  "pk": 0,
  "loc": [
    {"kt": "account", "lk": "A"}
  ]
}
```

The [SQLite QuickStart](https://getfjell.com/getting-started.html#sqlite) reads `1250` for A and `900` for B. Try it in any of the three languages or [inspect a stored record in your browser](https://getfjell.com/studio/index.html).

## Libraries

Install the components your application uses. The [version matrix](https://getfjell.com/languages.html#matrix) distinguishes npm releases, Git source releases and source previews. The APIs and storage formats vary by implementation.

| Work | TypeScript | Python | Rust |
| --- | --- | --- | --- |
| Define identity | [Types](https://github.com/fjellgrunn/types) | [Types](https://github.com/fjellgrunn/python-types) | [Types](https://github.com/fjellgrunn/rust-types) |
| Store in SQL | [Sequelize](https://github.com/fjellgrunn/lib-sequelize) | [SQL](https://github.com/fjellgrunn/python-lib-sql) | [SQL](https://github.com/fjellgrunn/rust-lib-sql) |
| Encode a stored record | [Store Codec](https://github.com/fjellgrunn/store-codec) | [Store Codec](https://github.com/fjellgrunn/python-store-codec) | [Store Codec](https://github.com/fjellgrunn/rust-store-codec) |
| Query direct children | [MongoDB](https://github.com/fjellgrunn/lib-mongodb) | [MongoDB](https://github.com/fjellgrunn/python-lib-mongodb) | [MongoDB](https://github.com/fjellgrunn/rust-lib-mongodb) |
| Expire a key | [Redis](https://github.com/fjellgrunn/lib-redis) | [Redis](https://github.com/fjellgrunn/python-lib-redis) | [Redis](https://github.com/fjellgrunn/rust-lib-redis) |
| Query a fixed edition | [DuckDB](https://github.com/fjellgrunn/lib-duckdb) | [DuckDB](https://github.com/fjellgrunn/python-lib-duckdb) | [DuckDB](https://github.com/fjellgrunn/rust-lib-duckdb) |
| Read a graph | [Graph API](https://github.com/fjellgrunn/graph-api) | [Graph API](https://github.com/fjellgrunn/python-graph-api) | [Graph API](https://github.com/fjellgrunn/rust-graph-api) |
| Cache a view | [Cache](https://github.com/fjellgrunn/cache) | [Cache](https://github.com/fjellgrunn/python-cache) | [Cache](https://github.com/fjellgrunn/rust-cache) |
| Copy a snapshot | [Bridge](https://github.com/fjellgrunn/bridge) | [Bridge](https://github.com/fjellgrunn/python-bridge) | [Bridge](https://github.com/fjellgrunn/rust-bridge) |

[React providers](https://github.com/fjellgrunn/providers) · [Vue](https://github.com/fjellgrunn/vue) · [Streamlit](https://github.com/fjellgrunn/python-streamlit) · [All components](https://getfjell.com/components.html)

## Examples

- [Node.js examples](https://getfjell.com/example-node.html) include installation commands and expected output for 16 packages.
- [REST and GraphQL](https://getfjell.com/rust-react.html) read the same PostgreSQL record through a Rust server and React client. [Inspect the client](https://getfjell.com/ledger/index.html).
- [Storage and query optimization](https://getfjell.com/example-adaptive.html) covers revision checks, PostgreSQL observations, dry-run planning and verified archive reads.
- [Peer applications](https://github.com/fjellgrunn/example-peer-apps) show how to reconcile reports from independent data owners.
- [Database Crossing](https://getfjell.com/example-crossing.html) tests a PostgreSQL to MongoDB transfer. [Matchday](https://getfjell.com/example-matchday.html) demonstrates projections and cache invalidation.
- [Historical references](https://getfjell.com/team.html) and the [graph query example](https://getfjell.com/graph.html) demonstrate how containment and independent references affect a result.

## Reference and tools

[Storage adapters](https://getfjell.com/storage.html) · [Item operations](https://getfjell.com/crud.html) · [Portable Item specification](https://github.com/fjellgrunn/specification) · [Conformance tests](https://github.com/fjellgrunn/conformance)

Use [Navigator](https://getfjell.com/navigator.html) to compare supported operations. The [guide reader](https://github.com/fjellgrunn/agent-guides) matches a package version or revision to its [API and test instructions](https://getfjell.com/agents.html#component-guides).

## Books

[Fjell Basics](https://getfjell.com/library/html/overview.html) · [Fjell Quick Start](https://getfjell.com/library/html/quickstart.html) · [Fjell for Node.js](https://getfjell.com/library/html/node.html) · [Fjell for Python](https://getfjell.com/library/html/python.html) · [Fjell for Rust](https://getfjell.com/library/html/rust.html)

[Read online](https://getfjell.com/books.html) · [Download the fourth edition in PDF and EPUB](https://github.com/fjellgrunn/books/releases/tag/v0.4.0) · [Source and examples](https://github.com/fjellgrunn/books)

<details>
<summary>Book covers</summary>

[<img width="121" alt="Fjell Basics" src="https://raw.githubusercontent.com/fjellgrunn/books/5a40230bad15a31914cc28cfb930d5a9ff1cf5e3/output/cover/overview.jpg">](https://getfjell.com/library/html/overview.html) [<img width="121" alt="Fjell Quick Start" src="https://raw.githubusercontent.com/fjellgrunn/books/5a40230bad15a31914cc28cfb930d5a9ff1cf5e3/output/cover/quickstart.jpg">](https://getfjell.com/library/html/quickstart.html) [<img width="121" alt="Fjell for Node.js" src="https://raw.githubusercontent.com/fjellgrunn/books/5a40230bad15a31914cc28cfb930d5a9ff1cf5e3/output/cover/node.jpg">](https://getfjell.com/library/html/node.html) [<img width="121" alt="Fjell for Python" src="https://raw.githubusercontent.com/fjellgrunn/books/5a40230bad15a31914cc28cfb930d5a9ff1cf5e3/output/cover/python.jpg">](https://getfjell.com/library/html/python.html) [<img width="121" alt="Fjell for Rust" src="https://raw.githubusercontent.com/fjellgrunn/books/5a40230bad15a31914cc28cfb930d5a9ff1cf5e3/output/cover/rust.jpg">](https://getfjell.com/library/html/rust.html)

</details>
