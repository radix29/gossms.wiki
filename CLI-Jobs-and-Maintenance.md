[← goSSMS Home](https://github.com/radix29/gossms/wiki) ·
[← CLI](https://github.com/radix29/gossms/wiki/Command-Line)

# CLI — Jobs and maintenance

`job` works with SQL Server Agent jobs in `msdb`. `maint` backs up, restores,
checks, and maintains databases.  The commands deliberately separate
inspection from work: job and backup history reads need no `--allow`; every
change is guarded by the same safety gate as the rest of the CLI. See
[Safety and audit](https://github.com/radix29/gossms/wiki/CLI-Safety-and-Audit)
for dry runs, profile ceilings, audit records, and exit codes.

## SQL Server Agent jobs

```bash
gossms job list -p prod-ro
gossms job show "Nightly ETL" -p prod-ro
gossms job history "Nightly ETL" --failed --since 2026-12-01 -p prod-ro
gossms job start "Nightly ETL" --wait 600 -p prod --allow admin
gossms job stop "Nightly ETL" -p prod --allow admin
```

| Command | What it does |
|---|---|
| `job list` | Lists jobs, including enabled state, category, owner, current state, last outcome and next run. Use `--enabled`, `--category`, or `--failed-since` to narrow it. |
| `job show <name>` | Shows one job's properties, notifications, steps, and schedules. |
| `job history <name>` | Shows job and step history, including messages. `--top` defaults to 20; `--since` and `--failed` filter it. |
| `job start <name>` | Starts at the first step, or `--step <n>`; `--wait <seconds>` (1–86400) waits for the recorded run to finish. This is `admin`: add `--allow admin`. |
| `job stop <name>` | Asks Agent to stop an executing job. This is `admin`: add `--allow admin`. |

Job times are SQL Server's local wall-clock times. A `--since` or
`--failed-since` with `Z` or an offset is converted to that clock; one without
a zone is already server-local.

`job list`, `show`, and `history` are reads. `start` and `stop` support
`--dry-run`, are audited, and require `--allow admin`; they do **not** need
`--confirm`. Start is asynchronous. Without `--wait`, success means Agent
accepted the request. With it, a failed job run still exits 0 with a warning
that includes the failed step; reaching the wait bound is `TIMEOUT` (exit 6),
and Ctrl+C leaves the job running. Starting an already-running or pending job
is `BLOCKED` (exit 7). Stopping an idle job sends nothing and returns OK with
`stopped: false`; stopping is asynchronous too.

### Agent permissions and visibility

`sysadmin` has full access. Otherwise Agent's msdb roles deliberately limit
what the caller can see and do:

| Role | Jobs visible | Start/stop |
|---|---|---|
| `SQLAgentUserRole` | Jobs it owns | Its own jobs |
| `SQLAgentReaderRole` | Every job | Its own jobs |
| `SQLAgentOperatorRole` | Every job | Every job |

A job outside that visibility is `NOT_FOUND` (exit 8); no Agent role is
`PERMISSION_DENIED` (exit 9). A non-sysadmin cannot see a step's proxy unless
the proxy is granted to it, and sees only `executing` or `idle` state. If SQL
Server Agent is stopped, reads still work but `start`/`stop` are
`UNSUPPORTED` (exit 11), including a dry run. `agent context` calls out job
access when it can determine that none of these roles applies.

## Backup and restore

```bash
# inspect protection across every database
gossms maint backup-history --all --last -p prod-ro

# preview, then take a checksummed compressed full backup
gossms maint backup Sales --to /var/opt/mssql/backup/Sales_full.bak \
  --compression --checksum -p prod --allow admin --dry-run
gossms maint backup Sales --to /var/opt/mssql/backup/Sales_full.bak \
  --compression --checksum -p prod --allow admin

# verify media, then restore a copy beside the source database
gossms maint restore --from /var/opt/mssql/backup/Sales_full.bak \
  --verify-only --checksum -p prod --allow admin
gossms maint restore Sales_copy --from /var/opt/mssql/backup/Sales_full.bak \
  --move-to-default -p prod --allow admin
```

`maint backup <database>` makes a `full` backup by default; `--type`
selects `full`, `differential`, or `log`. `--to` is a server-side path (the
SQL Server service account writes it) or a shared-access-signature HTTPS URL;
repeat it to stripe a backup. With no `--to`, SQL Server uses its default
backup directory. `--compression`, `--checksum`, and `--copy-only` map to
their usual BACKUP options. The response reads the new backup set from the
media, including size, compression, and checksum metadata.

`--init` overwrites every set in the target media and therefore requires
`--confirm <database>` exactly as written, in addition to `--allow admin`.
`tempdb`, database snapshots, and a log backup of a SIMPLE database are usage
errors. A differential or log backup with no appropriate full backup is a
server error. Backup needs `BACKUP DATABASE` or `BACKUP LOG` (membership in
`db_backupoperator`, `db_owner`, or `sysadmin` covers the applicable grant).

`maint backup-history [database]` is a read of `msdb`; `--all --last` yields
one latest row per database and backup type, warning about missing full or
log protection. Use `--type`, `--since`, and `--top` (default 50) to narrow a
history. History remains after a database is dropped.

`maint restore [database] --from <path-or-url>` restores one backup set;
`--verify-only` instead runs `RESTORE VERIFYONLY`. It always inspects the
media first, including on a dry run. When a file has several sets,
`--file-number` is required. `--with-move logical=path` can be repeated, and
`--move-to-default` creates paths from the destination database and logical
file names. `--norecovery` or `--standby <undo-file>` leaves a restore chain
ready for its next differential or log backup.

Restoring over an existing database needs `--confirm <database>` exactly as
written, whether or not `--replace` is given; `--close-connections` is not a
substitute. The confirmation is not required for `--verify-only` or a
differential/log restore into a database already RESTORING. System databases
and availability-group databases are blocked, and the connection's database
cannot be the target. Reading media requires `CREATE DATABASE` (also for
verify-only); restoring over an existing database additionally needs
`dbcreator`, `sysadmin`, or `db_owner`. URL media supports the
shared-access-signature form only, using a credential named for the
container.

## Integrity, indexes, and statistics

```bash
gossms maint checkdb Sales --physical-only -p prod --allow admin
gossms maint index-fragmentation -d Sales -p prod-ro --min-percent 30
gossms maint index-rebuild Sales.OrderLine --online -p prod --allow ddl --dry-run
gossms maint update-stats Sales.OrderLine --fullscan -p prod --allow ddl
```

| Command | Safety class and purpose |
|---|---|
| `maint checkdb [database]` | `admin`. Runs DBCC CHECKDB without repair; takes `--physical-only`, `--no-index`, `--extended-logical-checks`, `--data-purity`, and `--maxdop`. Corruption is reported as a warning (exit 0) with the minimum repair level. It needs `db_owner` or `sysadmin`. |
| `maint index-fragmentation` | Read. Lists user-table and indexed-view fragmentation, with `--min-percent` (10), `--min-pages` (1000), `--mode limited|sampled|detailed`, `--schema`, and `--top` (50). The 5–30% reorganize / over-30% rebuild suggestion is guidance, not an action. Requires `VIEW DATABASE STATE`. |
| `maint index-rebuild <object>` | `ddl`. Rebuilds all indexes, or `--index <name>`; `--reorganize`, `--online`, `--maxdop`, and `--fill-factor` control it. It returns before/after LIMITED fragmentation. `--online` is unsupported outside Enterprise, Developer, Azure SQL Database, or Managed Instance. |
| `maint update-stats [object]` | `ddl`. Updates one object's stats (optionally `--statistic`) with `--fullscan`, `--sample-percent`, or `--resample`; `--all` runs `sp_updatestats` for the database and accepts only `--resample`. One object needs `ALTER`; `--all` needs `db_owner`. |

Rebuilding a disabled index enables it and warns; reorganizing a disabled one
is a usage error. `checkdb`, `index-rebuild`, and `update-stats` support a
dry run and are audited. `agent context --target-database <name>` tests the
backup and CHECKDB permissions for the intended database rather than merely
the connection database.

### Exit outcomes worth handling

All changes are gated before they connect: a missing or profile-ceiling-limited
`--allow` is `BLOCKED` (7). A multi-step action that partly succeeds is
`PARTIAL` (10); a capability the server does not support, such as an online
rebuild on an ineligible edition, is `UNSUPPORTED` (11). Permission refusals
are `PERMISSION_DENIED` (9). See [CLI output and exit
codes](https://github.com/radix29/gossms/wiki/CLI-Output-and-Exit-Codes) for
the full machine-readable contract.
