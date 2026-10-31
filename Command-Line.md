[← goSSMS Home](https://github.com/radix29/gossms/wiki)

# Command Line

goSSMS is also a command line. `gossms` with **any argument** runs a command
instead of the UI: it parses the arguments, does one thing, writes one parseable
answer, and exits with a code that says how it went. No raw mode, no screen, no
log file — the same catalog reads, plans, monitoring and writes the TUI does,
for scripts, cron jobs, CI and AI agents.

The complete contract lives in the repository at
[docs/cli.md](https://github.com/radix29/gossms/blob/main/docs/cli.md), and
`gossms agent guide` is the same manual generated from the live command tree —
so the binary always describes its own version. This page is the tour.

*(The command line landed after v0.1.1 and ships with the next release.)*

## Modes

| Invocation | Behaviour |
|---|---|
| `gossms` (no argument) | Starts the interactive UI — but only with both stdin and stdout on a terminal. Otherwise it exits `1` with a line pointing at `gossms agent guide` |
| `gossms --version` / `-v` | The version block, byte-identical to earlier releases; extra arguments are ignored |
| `gossms <anything else>` | The command line. The UI is never started |

## Syntax

```text
gossms <command> [arguments] [options]
gossms <group> <command> [arguments] [options]
gossms <group> <sub-group> <command> [arguments] [options]
gossms help [<group>] [<command>...]
```

- `--name value` and `--name=value` are the same; bools are `--name`, or
  `--no-name` for false. A list option repeats and/or takes comma-separated
  items; a non-list option given twice is an error — there is no "last one
  wins".
- `--` ends the options; `-` is a value or a positional argument (stdin where
  a file is expected), never an option.
- An absent option takes its environment variable (where one is defined), else
  its default.
- `@path` is a **response file**: its lines replace it, which avoids shell
  quoting. A line starting with `-` is one option, any other line one token:

  ```text
  version
  -o json
  ```

Everything the parser refuses — unknown command or option, missing or extra
arguments, a bad value, a repeated option — is `USAGE_ERROR`, exit `2`.
**Unknown options are never ignored.** A name close to a typo (edit distance
≤ 2) gets a did-you-mean hint naming the command or option it guessed.

## Global options

| Option | |
|---|---|
| `-o, --output <text\|json\|jsonl\|csv\|tsv\|markdown>` | Output format (default `text`) |
| `-q, --quiet` | Text and markdown: leave out the header block |
| `--verbose` | Diagnostic logging to stderr (`-v` is `--version`) |
| `--max-rows <n>` | Rows kept per result set on stdout (default 200; `0` keeps all) |
| `--max-col-width <n>` | Characters kept per cell (default 256; `0` keeps all) |
| `--max-output-bytes <n>` | Cap on stdout (default 1048576; `0` is no cap) |
| `--null-text <text>` | How text and markdown show NULL (default `NULL`) |
| `--no-headers` / `--no-messages` | Leave out column headers / PRINT messages |
| `--out-file <path>` | Write every row to a file; stdout gets the summary |
| `--force` | Replace an existing `--out-file`, `--plan-file` or `--script-file` |

The output options are global: every command's answer goes through the same
limits, so `profile list --max-rows 5` is cut like a query's result.

## Help, and the agent commands

`gossms help`, `gossms help <group> [<command>...]` and `<command> --help`
print plain text generated from the command tree. The three `agent` commands
describe gossms to a machine:

| Command | |
|---|---|
| `agent guide [--brief] [--topic <id>]` | The manual an AI agent reads before its first call: overview, rules, calling, output contract, exit codes, the command index, recipes. `--brief` fits a system prompt (~1,500 tokens); `--topic` prints one section or one command group. Given a profile it adds a `Your environment` section read live from the server |
| `agent schema [<group> [<command>...]]` | The command catalog as JSON: every command, its arguments, options (types, enums, defaults, env vars) and examples — what an agent builds tool definitions from |
| `agent context [-p <profile>]` | Connects and answers who you are: server version and edition, your login and roles, the databases you can reach, and `missing_permissions` — each permission your login lacks, the commands it affects, and what it would let you do |

Every `gossms …` named in help text, hints and recipes is tested to parse, so a
pointer can never name a command that does not exist.

## Profiles and connecting

A **profile** is a saved connection you named in the TUI's Connect dialog
(Profile… on a History entry), with an operation ceiling (**Allowed
Operations**: `read`, `write`, `ddl` or `admin`). Commands take it by name:
`-p dev`, case-insensitive; `GOSSMS_PROFILE` works too. An unnamed recent
connection can be used by its generated name `server,port,database,user`.

Ad hoc connections need at least `--server`:

| Option | Env | |
|---|---|---|
| `-S, --server <host[\instance][,port]>` | `GOSSMS_SERVER` | The Connect dialog's syntax |
| `--port <n>` | | When `--server` names none |
| `-d, --database <name>` | `GOSSMS_DATABASE` | Initial database |
| `--auth <method>` | `GOSSMS_AUTH` | `sql`, `windows`, `entra-default`, `entra-password`, `entra-msi`, `entra-sp`, `entra-azcli` |
| `-U, --user <name>` | `GOSSMS_USER` | Login (sql, windows, entra-password) |
| `--tenant-id`, `--client-id` | `GOSSMS_TENANT_ID`, `GOSSMS_CLIENT_ID` | Entra |
| `--password-env <VAR>` / `--password-stdin` | | The password's only two routes |
| `--encrypt`, `--trust-server-certificate`, `--host-name-in-certificate` | `GOSSMS_ENCRYPT` | TLS |
| `--connect-timeout <sec>` | | 1–30, default 15 |

Precedence is **command line > environment > profile > default**.

- **No password on the command line, ever** — it would reach process lists,
  shell history and agent logs. A profile's saved password (Remember Password)
  is used as the TUI uses it; a saved password goes only where it was saved
  for, so an override of server, user, auth or a weaker TLS leaves it out.
- **Entra MFA and Device Code are refused**: they prompt a person, and a
  command line has none.
- The command line only **reads** `config.json` — it never writes it, never
  creates the key file, never opens the TUI's log. A running TUI writes
  atomically, so both can live side by side.
- A failed connect maps to an exit code by error type, never by message text:
  `AUTH_FAILED` (4), `NOT_FOUND` (8) for a database you cannot open,
  `TIMEOUT` (6), `CONNECTION_FAILED` (3).

## Output

Results — and errors — go to **stdout** in the `--output` format, so the caller
parses one stream. On an error, stderr also gets one line,
`gossms: <CODE>: <message>`. UTF-8, `\n` line ends on every OS. Ctrl+C cancels
the command: `CANCELLED`, exit `130`; a second Ctrl+C kills the process.

Every command answers through the same **envelope**: status, command, server,
database, duration, rows affected — then a record, result sets, messages,
warnings, errors. `status` is `ok`, `error`, `blocked` or `cancelled`.

```text
$ gossms version
STATUS: OK
COMMAND: version
DURATION_MS: 0

VERSION: v0.2.0
COMMIT: 72a0e3c
CLI_SCHEMA: 1.0
```

**`json`** is the same envelope with every key always present (`null` or `[]`);
cells are typed by the column's SQL type — a number stays a number, `decimal`,
`money` and friends stay strings so no parser rounds them:

```json
{
  "schemaVersion": "1.0",
  "status": "ok",
  "command": "version",
  "server": null,
  "database": null,
  "durationMs": 0,
  "rowsAffected": null,
  "outFile": null,
  "data": { "version": "v0.2.0", "commit": "72a0e3c", "cliSchema": "1.0" },
  "resultSets": [],
  "messages": [],
  "warnings": [],
  "errors": []
}
```

- **`jsonl`** streams one object per row, a `_resultSet` line per set and a
  final `_summary` line — always written, also on an error.
- **`csv`/`tsv`** are rows only, by the TUI's Results To File writer (RFC 4180,
  NULL an empty field, `""` the empty string). Everything else — header block,
  messages, errors — goes to stderr; the exit code carries the status.
- **`markdown`** is the text envelope with each set as a GitHub table.
- Result sets report `rowCount` vs `totalRowCount` and `truncated`/`truncatedBy`,
  so a reader always knows whether it saw everything.

**Limits** drop rows from the output, never from the run: the whole script runs
whatever `--max-rows` keeps, so a later `UPDATE` still runs. `--max-col-width`
cuts a cell as `…[+12,345 chars]`; `--max-output-bytes` drops whole trailing
rows so JSON is never cut inside a value.

**`--out-file <path>`** writes every row — no limits at all — in the format the
extension names (`.csv .tsv .jsonl .json .md .txt`); stdout gets the summary.
The rows go to a temporary file renamed over the target only on success: an
error or a cancel leaves the old file alone. `data export` is the same idea as
a command of its own.

## Exit codes

| Code | Name | Meaning |
|---|---|---|
| 0 | `OK` | Success (output may still be truncated — check `truncated`) |
| 1 | `GENERAL_ERROR` | Unexpected or internal error |
| 2 | `USAGE_ERROR` | Invalid or unknown arguments |
| 3 | `CONNECTION_FAILED` | Server unreachable, TLS or network error |
| 4 | `AUTH_FAILED` | Login failed or credentials are missing |
| 5 | `SQL_ERROR` | The server returned an error (severity 11+) |
| 6 | `TIMEOUT` | Command or connect timeout |
| 7 | `BLOCKED` | Refused by the safety model or a missing `--confirm` |
| 8 | `NOT_FOUND` | Profile, database or object does not exist |
| 9 | `PERMISSION_DENIED` | The login lacks the required permission |
| 10 | `PARTIAL` | Some batches succeeded and some failed |
| 11 | `UNSUPPORTED` | The server's version or edition does not support it |
| 130 | `CANCELLED` | Ctrl+C or SIGINT |

## The commands

Everything the command line can do, by group. The connection options above are
accepted by every command that connects; they are not shown.

| Group | Commands |
|---|---|
| `profile` | `list` · `show <name>` · `test <name>` — saved connections, the ceiling, where the password came from, and a live connect with latency |
| `agent` | `guide` · `schema` · `context` — self-description for people and agents |
| `db` | `list` · `info <name>` · `create` · `drop` · `files` · `space` · `log-usage` · `table-sizes` · `set` · `scoped-config list/get/set` — the server's own figures: `db space` and `db table-sizes` equal `sp_spaceused`'s output under `--unit kb` |
| `server` | `info` · `memory` · `volumes` · `log` (error log, server-side search) · `config list/get/set/reset` (`sp_configure`, aliases like `maxdop`, `max-memory`) · `traceflag list/on/off` |
| `object` | `list` · `search` (name, definition, column) · `describe` · `definition` · `dependencies` · `indexes` (optional fragmentation) · `stats` — over the connection's database, with Object Explorer's filter semantics |
| `query` | `run` · `parse` · `classify` — T-SQL from `--sql`, `--file` or `--sql-base64`; parameters via `sp_executesql`; transaction wrapping; `GO` batches share one session |
| `plan` | `estimated` · `actual` · `cached <plan_handle>` — the plan viewer's data as sets: ranked `operators`, `missing_indexes`, `warnings`; `--plan-file x.sqlplan` opens in SSMS |
| `script` | `object <object> [--as <verb>]` · `db <name>` — exactly what Object Explorer's Script As writes, to stdout and/or `--script-file` |
| `data` | `top` · `sample` · `count` · `profile` · `export` · `import` — read and profile a table, round-trip CSV/TSV/JSONL through bulk copy |
| `monitor` | `sessions` · `blocking` (chains built into a tree) · `waits` (`--interval` measures a window without resetting the server's baseline) · `top-queries` · `querystore` (the SSMS reports) · `deadlocks` (from `system_health`, `.xdl` files) · `kill <spid>` |
| `xevent` | `sessions` · `capture` — one short-lived session per run from a template (`standard`, `tsql`, `batches`, `statements`, `waits`, `connections`, `deadlocks`, `errors`), cleaned up on every exit path |
| `security` | `logins list` · `users list` (orphaned users flagged) · `roles list` · `role-members <role>` · `permissions <principal> [--effective]` |

A command's full contract is one call away: `gossms help <group> <command>`,
or `gossms agent schema <group> <command>` as JSON.

## Safety

Every statement is classified **read / write / ddl / admin** by its leading
keywords — a keyword in a comment or literal means nothing, and the classifier
fails closed (dynamic SQL and unknown procedures are at least `write`). The
allowed class is the lower of `--allow` (default `read`) and the profile's
ceiling, which no `--allow` raises. A refusal is `BLOCKED`, exit 7, **before
anything connects**, naming the statements above the allowed class:

```text
$ gossms query run --sql "UPDATE Sales.Customer SET X=1 WHERE 1=1;"
STATUS: BLOCKED
COMMAND: query run
DURATION_MS: 0

DETECTED_CLASS: write
ALLOWED_CLASS: read
STATEMENTS: UPDATE Sales.Customer (line 1)

ERROR_CODE: BLOCKED
MESSAGE: the script is write; the allowed class is read
HINT: Re-run with --allow write if the change is intended.
```

`query classify --sql …` answers the class of every statement without
connecting; `query run --dry-run` is the same check without running.

The commands that change the server through gosmo — `server config set/reset`,
`server traceflag on/off`, `db set`, `db scoped-config set`, `db create/drop`,
`data import`, `monitor kill`, `xevent capture` — share one write layer:

- **Gated before connecting** by the same `--allow` / ceiling check.
- **`--dry-run`** reads everything it would check, then prints `tsql` —
  gosmo's exact batch, statement for statement what the real run sends.
- **Before and after.** A real run reads the state again and answers a `change`
  set (`before`, `requested`, `after`), so the answer is the server's, not the
  request echoed; an `after` that is not what was asked is a warning.
- **`--confirm <name>`** for the operations that destroy: `db drop` and
  `--truncate-first` always, `db set --rollback-immediate` — the name must
  match exactly as given, or exit 7 before connecting.
- Risk flags lift gossms's own checks, never the server's: `--accept-risk`
  (a MAXDOP above the CPU count, max memory above physical memory),
  `--override` (`RECONFIGURE WITH OVERRIDE`), `--force` (replace a file).

`query run --transaction rollback` wraps a whole script in one transaction, so
you can take a write's real execution plan (`plan actual`) or rehearse a fix
without keeping the change; `--max-rows-affected n` commits only if the change
stays under `n` and rolls back otherwise.

### Audit log

Every call above class `read`, and every refusal, appends one JSON line to
`audit.jsonl` beside `config.json` — timestamp, profile, server, login,
command, class, outcome, exit code, and the arguments with any T-SQL replaced
by `sha256:`. A password never reaches the command line, so it never reaches
the log. The log is always on, and **a change the log cannot record is not
made**: if the log cannot be opened, the write is refused.

## Recipes

```bash
# Explore a schema
gossms db list -p dev
gossms object list -p dev --type table,view --schema Sales
gossms object describe -p dev Sales.SalesOrderDetail -o json
gossms object dependencies -p dev Reporting.usp_MonthlySales --direction used-by --depth 3

# Read data
gossms data top -p dev Sales.SalesOrderHeader --rows 20 \
  --columns SalesOrderID,OrderDate,TotalDue --order-by "OrderDate DESC"
gossms data profile -p dev Sales.Customer --top-values 5
gossms query run -p dev --file - -o json <<'SQL'
SELECT TOP (20) h.SalesOrderID, h.OrderDate, c.AccountNumber
FROM Sales.SalesOrderHeader h JOIN Sales.Customer c ON c.CustomerID = h.CustomerID
ORDER BY h.OrderDate DESC;
SQL

# Tune a slow query
gossms plan estimated -p dev --file slow.sql                # runs nothing
gossms plan actual -p dev --file slow.sql --transaction rollback
gossms monitor querystore -p dev --regressed
gossms query run -p dev --file fix_index.sql --allow ddl --dry-run

# Diagnose a slow server
gossms monitor waits --interval 10 -p dev
gossms monitor top-queries --by cpu --top 10 -p dev
gossms monitor blocking -p dev
gossms monitor deadlocks -p dev --top 5             # the last 24 hours
gossms monitor deadlocks -p dev --since 2026-10-25 --deadlock-file dl/

# A safe data fix
gossms query run -p dev --file fix.sql --allow write \
  --transaction rollback            # trial run: nothing is kept
gossms query run -p dev --file fix.sql --allow write \
  --max-rows-affected 1000          # commits only the change you sized for

# Script and export
gossms script object -p dev Sales.Customer --as create --script-file customer.sql
gossms data export -p dev Sales.vw_LargeView --out-file rows.csv
```

The full recipe set is in `gossms agent guide --topic recipes`, and it only
ever names commands the build actually has.

## Scripting tips

- Prefer `--file -` (stdin) or `--sql-base64` to `--sql` for anything but one
  line — no shell quoting can damage them. `--file -` and `--password-stdin`
  both want stdin, so they are refused together.
- Parse stdout only, and trust the exit code plus `truncated`/`totalRowCount`
  over any text. `-o jsonl` streams and `-o csv`/`tsv` are the lossless row
  formats.
- `agent context` first in an unfamiliar environment: it says which permissions
  the login is known to lack and which commands each one affects, so a failure
  is predicted instead of discovered.

## Code

`cmd/gossms/main.go` (mode switch), `internal/cli` (`Main`, help, the command
tree), `internal/cli/spec` (the tree as data), `internal/cli/args` (parser),
`internal/cli/output` (envelope, renderers, exit codes),
`internal/cli/connect`, `internal/cli/safety` (the T-SQL classifier),
`internal/cli/audit`, `internal/cli/cmd` (handlers), `internal/cli/agent`
(guide and schema). `internal/cli` never imports the TUI or tcell: the command
line runs without a screen.

---

*See also: [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor)
for the interactive side of running T-SQL,
[Scripting](https://github.com/radix29/gossms/wiki/Scripting),
[Execution Plans](https://github.com/radix29/gossms/wiki/Execution-Plans),
[Activity Monitor](https://github.com/radix29/gossms/wiki/Activity-Monitor) and
[Connecting](https://github.com/radix29/gossms/wiki/Connecting) for profiles in
the UI.*
