Welcome to the goSSMS wiki!

<p align="center">
  <img src="https://github.com/radix29/gossms/raw/main/gossms_logo.png" alt="gossms" width="720"><br/>
  <strong>Manage SQL Server without leaving macOS or Linux</strong>
</p>

<p align="center">
  <a href="https://github.com/radix29/gossms/commits/main"><img src="https://img.shields.io/github/last-commit/radix29/gossms?style=flat" alt="Last commit"></a>
  <a href="https://github.com/radix29/gossms/releases/latest"><img src="https://img.shields.io/github/v/release/radix29/gossms?sort=semver" alt="Latest release"></a>
  <a href="https://github.com/radix29/gossms/blob/main/LICENSE"><img src="https://img.shields.io/github/license/radix29/gossms?style=flat" alt="License"></a>
</p>

# goSSMS

A terminal-based SQL Server Management Studio for Linux, macOS, and Windows.
One executable — no GUI, no installer, no SQL client tools or drivers required.

Current release: **v1.0.1**. See
[RELEASE.md](https://github.com/radix29/gossms/blob/main/RELEASE.md) for what
changed and
[CHANGELOG.md](https://github.com/radix29/gossms/blob/main/CHANGELOG.md) for
the detail behind it. Supported servers: **SQL Server 2016 SP1 and later** on
Windows and Linux, **Azure SQL Managed Instance**, **Azure SQL Database**, and
**Microsoft Fabric Data Warehouse**. Features unavailable on the connected
version or engine edition are hidden or greyed with the reason, not left to fail
at the server.

**Two interfaces, one executable.** Run `gossms` with no argument and you get
the interactive **TUI**; give it any argument and you get the **command line**
— scriptable, JSON-answerable, built for CI, cron and AI agents. The wiki is
organised along those two topics.

Questions and feedback: [goSSMS on Discord](https://discord.gg/7YVKzB3vZ).
Bugs and feature requests: [issues](https://github.com/radix29/gossms/issues).

## Install

```bash
brew install radix29/tap/gossms                  # macOS and Linux
winget install 9N8KB271SVXK --source msstore     # Windows (Microsoft Store)
```

Debian, Ubuntu and derivatives install from the APT repository at
[radix29.github.io/apt](https://radix29.github.io/apt); single-file binaries
for Windows (amd64 and arm64), Linux (amd64 and arm64) and macOS (Apple
silicon and Intel) are on the
[releases page](https://github.com/radix29/gossms/releases/latest). On Windows,
use [Windows Terminal](https://aka.ms/terminal) (`conhost.exe` shows visual
artifacts). You can also launch the TUI directly on a script with
`gossms script.sql`. The full instructions, including what to expect on first
run, are in
[README.md](https://github.com/radix29/gossms/blob/main/README.md#installation).

## The two topics

<p>
  <a href="https://github.com/radix29/gossms/wiki/TUI"><strong>TUI — the interactive interface</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/radix29/gossms/wiki/Command-Line"><strong>CLI — the command line</strong></a>
</p>

### [TUI](https://github.com/radix29/gossms/wiki/TUI)

The terminal application: Object Explorer, the query editor, result grids,
execution plans, Activity Monitor, and the SSMS feature families. Start here
for the pages:

| | |
|---|---|
| [TUI overview](https://github.com/radix29/gossms/wiki/TUI) | The interface at a glance, and every TUI page indexed by area |
| [Connecting](https://github.com/radix29/gossms/wiki/Connecting) · [Options and the terminal](https://github.com/radix29/gossms/wiki/Options-and-Terminal) · [Keys and mouse](https://github.com/radix29/gossms/wiki/Keys-and-Mouse) | Getting connected: the Connect dialog, configuration and themes, the keyboard and mouse (**F1** is the always-current reference) |
| [Object Explorer](https://github.com/radix29/gossms/wiki/Object-Explorer) · [Scripting](https://github.com/radix29/gossms/wiki/Scripting) · [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor) | Browsing, Script As, executing and results |
| [Security](https://github.com/radix29/gossms/wiki/Security) · [Encryption and keys](https://github.com/radix29/gossms/wiki/Encryption-and-Keys) · [Server and database properties](https://github.com/radix29/gossms/wiki/Server-and-Database-Properties) · [Database tasks](https://github.com/radix29/gossms/wiki/Database-Tasks) · [Backup and Restore](https://github.com/radix29/gossms/wiki/Backup-and-Restore) · [SQL Server Agent](https://github.com/radix29/gossms/wiki/SQL-Server-Agent) | Management dialogs, and the operations that only ever script |
| [Execution plans](https://github.com/radix29/gossms/wiki/Execution-Plans) · [Query Store](https://github.com/radix29/gossms/wiki/Query-Store) · [Activity Monitor](https://github.com/radix29/gossms/wiki/Activity-Monitor) · [Log File Viewer](https://github.com/radix29/gossms/wiki/Log-File-Viewer) · [Replication](https://github.com/radix29/gossms/wiki/Replication) | Diagnosing and tuning |
| [Always On](https://github.com/radix29/gossms/wiki/Always-On) · [Service Broker](https://github.com/radix29/gossms/wiki/Service-Broker) · [Extended Events](https://github.com/radix29/gossms/wiki/Extended-Events) · [Full-Text Search](https://github.com/radix29/gossms/wiki/Full-Text-Search) · [Resource Governor](https://github.com/radix29/gossms/wiki/Resource-Governor) · [Database Mail](https://github.com/radix29/gossms/wiki/Database-Mail) · [Azure SQL Managed Instance](https://github.com/radix29/gossms/wiki/Azure-SQL-Managed-Instance) · [Fabric Data Warehouse](https://github.com/radix29/gossms/wiki/Fabric-Data-Warehouse) | Server features, monitored — and partly editable — plus platform specifics |

### [CLI](https://github.com/radix29/gossms/wiki/Command-Line)

`gossms <command>` — one thing done, one parseable answer, one exit code. For
scripts, pipelines, and AI agents; safe by default and auditable above a read.

| Page | |
|---|---|
| [Command Line](https://github.com/radix29/gossms/wiki/Command-Line) | The hub: modes, a two-minute tour, global options, exit codes, the command groups |
| [Getting started](https://github.com/radix29/gossms/wiki/CLI-Getting-Started) | Syntax, response files, environment variables, help, profiles, connecting, passwords |
| [Output and exit codes](https://github.com/radix29/gossms/wiki/CLI-Output-and-Exit-Codes) | The envelope, six formats, limits, `--out-file`, every exit code |
| [AI agents](https://github.com/radix29/gossms/wiki/CLI-AI-Agents) | `agent guide` / `agent schema` / `agent context`, and how to drive gossms from an agent |
| [Databases](https://github.com/radix29/gossms/wiki/CLI-Databases) | `db` — inventory, files, space, log usage, table sizes, options, create/drop, scoped configs |
| [Server](https://github.com/radix29/gossms/wiki/CLI-Server) | `server` — facts, memory, volumes, error log, `sp_configure`, trace flags |
| [Objects and scripting](https://github.com/radix29/gossms/wiki/CLI-Objects-and-Scripting) | `object` + `script` — browse, search, describe, dependencies, indexes, stats, Script As |
| [Query and plans](https://github.com/radix29/gossms/wiki/CLI-Query-and-Plans) | `query` + `plan` — run/parse/classify T-SQL, parameters, transactions, estimated/actual/cached plans |
| [Data](https://github.com/radix29/gossms/wiki/CLI-Data) | `data` — top, sample, count, profile, export, bulk import |
| [Monitoring and Extended Events](https://github.com/radix29/gossms/wiki/CLI-Monitoring) | `monitor` + `xevent` — sessions, blocking, waits, top queries, Query Store, deadlocks, kill, capture |
| [Security](https://github.com/radix29/gossms/wiki/CLI-Security) | `security` — logins, users, roles, members, effective permissions, grant/deny/revoke, role membership |
| [Jobs and maintenance](https://github.com/radix29/gossms/wiki/CLI-Jobs-and-Maintenance) | `job` + `maint` — Agent jobs, backups, backup history, restore, DBCC CHECKDB, index maintenance, statistics |
| [Safety and audit](https://github.com/radix29/gossms/wiki/CLI-Safety-and-Audit) | Operation classes, `--allow` and the profile ceiling, the write layer, `--dry-run`/`--confirm`, `audit.jsonl` |

## Reading this wiki next to the app

**The F1 help dialog is the TUI's keyboard reference.** It is part of the
binary, so it is always the version you are running; the
[Keys and mouse](https://github.com/radix29/gossms/wiki/Keys-and-Mouse) page
lists the keys people reach for most and does not try to replace it. The CLI's
equivalents are `gossms help` and `gossms agent guide`, generated from the
live command tree.

Sections marked *(Screenshots for this section are not captured yet.)* describe
shipped behaviour whose capture has not landed yet — the feature is there, the
picture is not. The captures live beside the wiki's source in the repository at
`screenshots/` in the wiki repository;
a new one is a commit to that folder plus one line in the page that
uses it.

## Contributors & License

- [Jovan Popovic](https://www.linkedin.com/in/jovan-popovic/) — Microsoft Fabric Data Warehouse support

goSSMS is © 2026 Radu Colceriu and licensed under
[GPL-3.0-or-later](https://github.com/radix29/gossms/blob/main/LICENSE). The
bundled [sp_WhoIsActive](https://github.com/amachanic/sp_whoisactive) is
© 2007–2026 Adam Machanic and retains its own GPL-3.0 copyright.
