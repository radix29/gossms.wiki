[← goSSMS Home](https://github.com/radix29/gossms/wiki)

# TUI — the interactive interface

The **TUI** is goSSMS's main interface: the terminal application you get by
running `gossms` with no arguments in a terminal. It is a SQL Server Management
Studio for the terminal — Object Explorer, query editor with IntelliSense,
result grids, execution plans, Activity Monitor, Agent, Always On, the whole
SSMS feature families — rendered with keys and mouse in any terminal, on Linux,
macOS and Windows.

Everything in this wiki that is not under the
[CLI](https://github.com/radix29/gossms/wiki/Command-Line) topic documents the
TUI. The two share one configuration (`config.json` and its profiles), so a
connection you saved in the Connect dialog is a
[profile](https://github.com/radix29/gossms/wiki/CLI-Getting-Started#profiles)
the command line can use, and the CLI's `script object` emits exactly the text
the TUI's **Script <Noun> as ▸** writes.

## The interface at a glance

| Area | |
|---|---|
| **Object Explorer** | The server tree and the Details pane: browse, filter, Rename/Delete/Move to Schema, drag a table into the editor. [Object Explorer →](https://github.com/radix29/gossms/wiki/Object-Explorer) |
| **Query Editor** | The editor: Execute, Execute at Cursor (Ctrl+Enter), Find and Replace, Format Document, IntelliSense, result grids, Messages, Results To File. [Query Editor →](https://github.com/radix29/gossms/wiki/Query-Editor) |
| **Execution plans** | Estimated and actual plans, graph / tree / XML views, Live Query Statistics, `.sqlplan` files and Compare Showplan. [Execution plans →](https://github.com/radix29/gossms/wiki/Execution-Plans) |
| **Activity Monitor** | The charts, Sessions and Block over sp_WhoIsActive, TempDB, a session's live plan, the Azure instance tab. [Activity Monitor →](https://github.com/radix29/gossms/wiki/Activity-Monitor) |

## Pages

### Getting connected

| | |
|---|---|
| [Connecting](https://github.com/radix29/gossms/wiki/Connecting) | The Connect dialog: saved connections, every authentication method, encryption and certificate validation, where passwords are kept |
| [Options and the terminal](https://github.com/radix29/gossms/wiki/Options-and-Terminal) | Tools ▸ Options, config and key files, themes and icon styles, update checks, clipboard, crash recovery |
| [Keys and mouse](https://github.com/radix29/gossms/wiki/Keys-and-Mouse) | The keys and gestures people ask for most; **F1** is the complete, always-current keyboard reference |

### Browsing and editing

| | |
|---|---|
| [Object Explorer](https://github.com/radix29/gossms/wiki/Object-Explorer) | The tree and the Details pane, Filters Settings, drag-to-editor, and how permissions and editions grey a menu |
| [Scripting](https://github.com/radix29/gossms/wiki/Scripting) | Script <Noun> as ▸ and its destinations, Script Changes in every write dialog |
| [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor) | The editor, Find and Replace, Format Document, IntelliSense, executing, the result tabs and export |
| [Security](https://github.com/radix29/gossms/wiki/Security) | Logins, server and database roles, users, credentials, permissions and securables, auditing, row-level security |
| [Encryption and keys](https://github.com/radix29/gossms/wiki/Encryption-and-Keys) | Database master keys, certificates, asymmetric and symmetric keys, Always Encrypted key stores |
| [Server and database properties](https://github.com/radix29/gossms/wiki/Server-and-Database-Properties) | Every properties page, what it writes, and what it shows when a value could not be read |
| [Database tasks](https://github.com/radix29/gossms/wiki/Database-Tasks) | New Database, snapshots, attach and detach, offline and online, Shrink, backup history, Background Tasks |
| [Backup and Restore](https://github.com/radix29/gossms/wiki/Backup-and-Restore) | The two dialogs: what each checks before it runs, and what it refuses to do at all |
| [SQL Server Agent](https://github.com/radix29/gossms/wiki/SQL-Server-Agent) | Jobs, steps, schedules, alerts, operators and the Agent reports |

### Diagnosing and tuning

| | |
|---|---|
| [Execution plans](https://github.com/radix29/gossms/wiki/Execution-Plans) | Estimated and actual plans, the views, Live Query Statistics, `.sqlplan` and Compare Showplan |
| [Query Store](https://github.com/radix29/gossms/wiki/Query-Store) | The seven SSMS reports, the panel, forced plans and tracked queries |
| [Activity Monitor](https://github.com/radix29/gossms/wiki/Activity-Monitor) | The charts, Block and Sessions, TempDB, live plans, the Azure instance tab |
| [Log File Viewer](https://github.com/radix29/gossms/wiki/Log-File-Viewer) | SQL Server and Agent logs and archives, the client filter, the server-side search |
| [Replication](https://github.com/radix29/gossms/wiki/Replication) | Publications, subscriptions and the Replication Monitor — monitored, not configured |

### Server features

| | |
|---|---|
| [Always On](https://github.com/radix29/gossms/wiki/Always-On) | Availability groups, the dashboards, replicas, listeners, backup preferences, read-only routing |
| [Service Broker](https://github.com/radix29/gossms/wiki/Service-Broker) | The seven families, and the two you can edit |
| [Extended Events](https://github.com/radix29/gossms/wiki/Extended-Events) | XEvent Profiler, the live/target viewer, sessions and their pages, merging `.xel` files |
| [Full-Text Search](https://github.com/radix29/gossms/wiki/Full-Text-Search) | Catalogs, stoplists, search property lists, a table's full-text index and populations |
| [Resource Governor](https://github.com/radix29/gossms/wiki/Resource-Governor) | Pools, groups, the classifier function and the live counters beside each limit |
| [Database Mail](https://github.com/radix29/gossms/wiki/Database-Mail) | Status, queues, profiles and accounts, the properties sheet, the test mail |
| [Azure SQL Managed Instance](https://github.com/radix29/gossms/wiki/Azure-SQL-Managed-Instance) | What works against a Managed Instance, and what the edition refuses |

## TUI or CLI?

| Use the TUI | Use the CLI |
|---|---|
| Browsing, dialogs, property sheets, wizards | Scripted, repeatable, scheduled calls |
| Visual plans, charts, grids | `-o json`/`jsonl`/`csv` for a machine to parse |
| Editing and executing ad-hoc batches interactively | CI, cron, and AI agents (`gossms agent guide`) |
| The operations that only ever have a dialog (backup/restore, Agent jobs) | `--dry-run` + `--transaction rollback` rehearsal of a fix |

Both talk to the same servers with the same permissions model; the CLI adds an
operation ceiling per profile and an [audit log](https://github.com/radix29/gossms/wiki/CLI-Safety-and-Audit)
for anything above a read.

**→ The command line side of the wiki: [Command Line](https://github.com/radix29/gossms/wiki/Command-Line).**
