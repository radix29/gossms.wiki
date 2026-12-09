# goSSMS Wiki Update — Handover Document

**Date:** 2026-12-09  
**Wiki repository:** `/home/radu/go/gossms.wiki` (branch `master`, clean baseline at `0355f89`)  
**Source repository:** `/home/radu/go/gossms` (branch `main`, checked at `c62f7d6`, after tag `v1.0.1`)

---

## 1. Context and Scope

The goSSMS wiki was last updated on **2026-10-31** (around `v0.1.1`, commits `41d3f69` and `6f87a2c`; subsequent November–December commits only touched `linkedin/` promotional assets).

Since `v0.1.1`, `/home/radu/go/gossms` shipped six releases plus post-release commits:
- `v0.1.2` (2026-11-03) — Group by Schema, 5 creation/property dialogs (Schema, Database Role, Application Role, Sequence, Synonym), Details double-click navigation, Query Store wait-category drill-down
- `v0.2.0` (2026-11-10) — Initial CLI release, `audit.jsonl` (later rotated at 10 MiB), `Generate Scripts...` on databases, `New Server Role`, SQL format style option, dimmed disabled objects
- `v0.2.1` (2026-11-17) — Microsoft Fabric Data Warehouse support, Fabric T-SQL editor highlighting, right-click clipboard menu on text fields, Picture Viewer, Result export, saved profile name on OE root, Connect `Reset` → `New`, mirroring endpoints
- `v0.2.2` (2026-11-24) — Hide/restore Object Explorer (`[x]` / `View > Object Explorer`), IntelliSense UDTs/DDL/DML/`OPENROWSET(BULK)`/Fabric AI functions, Picture Viewer brightness & contrast + `File > Open` image detection, CSV/TSV formula neutralization, Find & Replace rescoping, native Win32 clipboard, strict CLI `--max-rows-affected` and output escaping
- `v1.0.0` (2026-12-01) — Active database highlight + `Use Database`, catalog-backed Object Explorer Details columns, `EngineEdition`-based Azure SQL Database detection (`explorer_features.go`), IntelliSense `GRANT`/`DENY`/`REVOKE`/`QUALIFY`/`OVER`, Microsoft Store MSIX packaging, strict CLI parameter & collation checks
- `v1.0.1` (2026-12-08) — Fabric Data Warehouse Activity Monitor (`internal/fabricdw`, `internal/tui/fabricdw`), composite Table & View Details panels, full-panel SQL module definitions, `gossms <file>.sql` startup & Linux `.desktop` association, Midnight Commander (`mc` / `mc - retro`) tree & Details styling, `AUTO_DROP` & `PERSIST_SAMPLE_PERCENT` in Statistics, CLI FK/edge-constraint/case-sensitivity write-safety hardening
- Post-`v1.0.1` (`2a8c6aa..c62f7d6`, including PR #107 `fefd308`) — Options dialog dropdowns/tree-style-per-theme/numeric alignment, theme grid edges in Details & query results, Details lifecycle/focus/F5 hardening

Live CLI inspection via `go run ./cmd/gossms agent schema` in `/home/radu/go/gossms` reports **83 commands** across **14 top-level groups** (21 groups including sub-groups, plus `version` and `help`), up from 66 commands in 12 groups.

---

## 2. Already Completed (Uncommitted in `/home/radu/go/gossms.wiki`)

Eleven files have been updated and verified against `gossms` source files and live CLI schema output (`git status` shows only these 11 modified files):

| Wiki file | What was updated |
|---|---|
| [_Sidebar.md](file:///home/radu/go/gossms.wiki/_Sidebar.md) | Added `Fabric Data Warehouse` under TUI Server features and `Jobs and maintenance` (`CLI-Jobs-and-Maintenance`) under CLI Commands by area |
| [Home.md](file:///home/radu/go/gossms.wiki/Home.md) | Bumped release to `v1.0.1`; added Azure SQL Database and Microsoft Fabric Data Warehouse; added `winget install 9N8KB271SVXK --source msstore`, Windows Terminal note, `gossms script.sql`; updated CLI Security & added `Jobs and maintenance`; removed stale "landed after v0.1.1" note; added contributor Jovan Popovic |
| [TUI.md](file:///home/radu/go/gossms.wiki/TUI.md) | Added `gossms script.sql`, Table/View Details, module definitions, Picture Viewer, Fabric DW Activity Monitor, Group by Schema, Use Database, `[x]` hide Explorer, `mc`/`mc - retro` themes, Application Roles, `Generate Scripts...`, `WITH STANDBY`, `Fabric Data Warehouse` index row; updated `TUI or CLI?` table |
| [Connecting.md](file:///home/radu/go/gossms.wiki/Connecting.md) | Renamed `Reset` → `New`; documented `Profile...` (`Profile Name`, `Allowed Operations` ceiling, exempt from 30-entry trim); added Store `config.json` path (`%LOCALAPPDATA%\Packages\radix29.goSSMS_<id>\LocalCache\Roaming\gossms\`) and `gossms script.sql` behaviour |
| [Options-and-Terminal.md](file:///home/radu/go/gossms.wiki/Options-and-Terminal.md) | Updated from 8 to 11 settings across 4 sections (`Appearance`, `Query Editor`, `Results`, `Extended Events`) matching [options_dialog.go](file:///home/radu/go/gossms/internal/tui/options_dialog.go) and [config.go](file:///home/radu/go/gossms/internal/config/config.go); added `mc` / `mc - retro` themes, per-theme `Tree style` (`[+]` / `lines`), `SQL format style` (`Standard` / `Lowercase`), `Neutralize spreadsheet formulas on export`, Store update/config paths, native Win32 clipboard, and Windows Terminal note |
| [Keys-and-Mouse.md](file:///home/radu/go/gossms.wiki/Keys-and-Mouse.md) | Synced with [help_dialog.go](file:///home/radu/go/gossms/internal/tui/help_dialog.go): right-click clipboard menu, Explorer `[x]`/`View`, `Alt+G`, `Left`/`Backspace`, Details `Enter`/`Alt+Up/Down`/`/..`, `Ctrl+F3`, Picture Viewer section, Query Wait Statistics drill-down, Activity Monitor `R`/`V`/`D`/`S`/`A` & Fabric controls, Connect `Profile...`/`New`, row-number gutter selection & `Export Results` |
| [Command-Line.md](file:///home/radu/go/gossms.wiki/Command-Line.md) | Removed post-v0.1.1 note; added `gossms <file>.sql` mode, `--csv-neutralize-formulas` global option, 83 commands in 14 groups (plus `version`/`help`), `security` write commands, and `job`/`maint` rows |
| [CLI-Getting-Started.md](file:///home/radu/go/gossms.wiki/CLI-Getting-Started.md) | Added `gossms <file>.sql` mode, updated `--version` snippet to `v1.0.1`/`gosmo v0.6.0`, added UTF-16/UTF-32 BOM & PowerShell `'@args.txt'` quoting notes, added `job` and `maint` to connecting commands |
| [CLI-Output-and-Exit-Codes.md](file:///home/radu/go/gossms.wiki/CLI-Output-and-Exit-Codes.md) | Updated command count to 83, updated `version` output to `v1.0.1`, added PowerShell `[Console]::OutputEncoding` note, C0/DEL/C1/bidi escaping rules, `±2^53−1` integer string rule, `--csv-neutralize-formulas`, `--no-messages` on CSV/TSV stderr summary, Markdown HTML/inline escaping, and `--max-col-width` cutoff rule |
| [CLI-AI-Agents.md](file:///home/radu/go/gossms.wiki/CLI-AI-Agents.md) | Updated `agent context` with `--target-database`, `profile`, `targetDatabase`, and expanded `missing_permissions` probes (`job` msdb roles, `server log`, `traceflag`, `CREATE DATABASE`, target-DB scoping for `db set`/`db scoped-config set`/`maint backup`/`maint checkdb`) |
| [CLI-Objects-and-Scripting.md](file:///home/radu/go/gossms.wiki/CLI-Objects-and-Scripting.md) | Documented `script db --objects` and `--include-permissions` (matching TUI `Generate Scripts...`) |

> [!IMPORTANT]
> `_Sidebar.md`, `Home.md`, `TUI.md`, `Command-Line.md`, `CLI-Getting-Started.md`, and `CLI-Output-and-Exit-Codes.md` already link to **`CLI-Jobs-and-Maintenance`** and **`Fabric-Data-Warehouse`**. Both new pages must be created before committing so there are no broken wiki links.

---

## 3. Remaining Work

### A. CLI Wiki Pages (Source of truth: `/home/radu/go/gossms/docs/cli.md` & `go run ./cmd/gossms agent schema`)

1. **Create `CLI-Jobs-and-Maintenance.md`**
   - Document `job list`, `job show`, `job history`, `job start`, `job stop` (`docs/cli.md` §§ Commands & Agent jobs, lines 650–654, 1538–1576).
   - Document `maint backup`, `maint backup-history`, `maint restore`, `maint checkdb`, `maint index-fragmentation`, `maint index-rebuild`, `maint update-stats` (`docs/cli.md` §§ Commands & Maintenance, lines 655–661, 1577–1643).
   - Include permission requirements (`sysadmin` vs `SQLAgentUserRole`/`ReaderRole`/`OperatorRole`, `BACKUP DATABASE`/`LOG`, `CREATE DATABASE`, `db_owner`, `VIEW DATABASE STATE`, `ALTER`), `--confirm` rules (`maint backup --init`, `maint restore` over existing DB), exit codes (`PARTIAL`/`BLOCKED`/`UNSUPPORTED`), and recipes.

2. **Update [CLI-Security.md](file:///home/radu/go/gossms.wiki/CLI-Security.md)**
   - Add the 5 write commands (`security grant`, `security deny`, `security revoke`, `security role add-member`, `security role remove-member`) per `docs/cli.md` lines 648–649 and 1495–1536.
   - Note application role resolution in `security permissions` (explicit works; `--effective` exits 2 because roles cannot be impersonated).

3. **Update [CLI-Safety-and-Audit.md](file:///home/radu/go/gossms.wiki/CLI-Safety-and-Audit.md)**
   - Update **The operation classes** table (`COPY INTO`, `RECEIVE`/`WRITETEXT`/`UPDATETEXT`, `NEXT VALUE FOR`, `ADD/DROP SENSITIVITY CLASSIFICATION`, DDL system procs `sp_updatestats`/`sp_rename`/etc., `RAISERROR ... WITH LOG`, `sp_settriggerorder` of `SERVER` trigger, `msdb` proc qualification, `xp_` qualification, `sp_spaceused @updateusage`) per `docs/cli.md` lines 1647–1697.
   - Update **The write layer** table to include `security grant/deny/revoke`, `security role add-member/remove-member`, `job start/stop`, and `maint backup/restore/checkdb/index-rebuild/update-stats` (`docs/cli.md` lines 1713–1734).
   - Update **The flags that lift a check** with `--confirm <database>` for `maint backup --init` and `maint restore` (`docs/cli.md` lines 1775–1799).
   - **Fix the Audit log section** (line 171 currently states `"The log is never rotated or trimmed by gossms."` — incorrect since `v0.2.0`; `audit.jsonl` rotates at **10 MiB** to `audit.jsonl.1` under `WithLock`, see `docs/cli.md` lines 1844–1849).

4. **Update [CLI-Query-and-Plans.md](file:///home/radu/go/gossms.wiki/CLI-Query-and-Plans.md)**
   - **Fix `--top` default on `plan estimated`** (line 218 currently says `default 10`; live schema & `docs/cli.md` show default is `0`, keeping all operators).
   - Update `T-SQL input` (`--file` supports UTF-8, UTF-16, or UTF-32 with BOM), `--timeout` range (`0` to `2147483647`), and `plan estimated` `statements`/`operators` column list.
   - Expand **Parameters** (`docs/cli.md` lines 861–935): strict ISO 8601 dates/times, `time` 24-hour format, `bit` (`0`/`1`/`true`/`false`), `money`/`smallmoney` validation, `decimal`/`numeric` scale, `uniqueidentifier` GUID check, blank/length refusal before connecting, and post-connect `char`/`varchar` code-page validation under the session collation.
   - Expand **Transactions** (`docs/cli.md` lines 937–1028): `SET ANSI_DEFAULTS ON`, full `not-in-transaction` list (including resumable index ops & event sessions), `sequence-advance` warning + identity/default gap note, and `--max-rows-affected` hardening (`uncounted` statements like `RECEIVE`/`WRITETEXT`/`UPDATETEXT`/`TRUNCATE`/`DROP TABLE`/`ALTER TABLE ... SWITCH|DROP COLUMN|ALTER COLUMN`, plus post-connect write-target inspection for DML triggers, FK cascade/SET NULL/SET DEFAULT, graph `ON DELETE CASCADE` edge constraints, views, linked servers, CTE/derived/rowset targets, case-mismatched aliases under `_CS_`, and unreadable FK/table visibility).

5. **Update [CLI-Data.md](file:///home/radu/go/gossms.wiki/CLI-Data.md)**
   - Mention `--csv-neutralize-formulas` interaction with `data export` / `data import`.
   - Update `data import` conversion details (`docs/cli.md` lines 1270–1296): UTF-8 BOM stripped, trailing zeros allowed in `decimal`/`time`, `smalldatetime` seconds rejected, `datetime` 1/300 s grid (`0`/`3`/`7` ms), and `char` database code-page check.

6. **Spot-check [CLI-Databases.md](file:///home/radu/go/gossms.wiki/CLI-Databases.md), [CLI-Server.md](file:///home/radu/go/gossms.wiki/CLI-Server.md), [CLI-Monitoring.md](file:///home/radu/go/gossms.wiki/CLI-Monitoring.md)**
   - Verify no small mismatches against `docs/cli.md` (e.g., `xevent sessions` on Azure SQL Database `scope` `database`, `db set` `--timeout` / `Query Store` options, `server config set` `--accept-risk`).

---

### B. TUI Wiki Pages

1. **Create `Fabric-Data-Warehouse.md`**
   - Detection via `EngineEdition` (`internal/tui/explorer_features.go`, `internal/db/`).
   - Object Explorer tree: `Databases` (bank emoji for warehouses, `master` keeps database icon) and `Security` only; `External Data Sources` and `External Functions`; no Constraints, Triggers, Indexes, Server Objects, Agent, Replication, Management, Query Store, or Backup/Restore/Shrink/Detach/Create DB.
   - Table Details & Statistics: Fabric table health metrics (`internal/tui/detail_browser_table_summary.go`), `sys.stats` + `DBCC SHOW_STATISTICS` details, `n/a` for unsupported properties (`internal/tui/database_props.go`, `statistics_props.go`).
   - Activity Monitor (`internal/tui/fabricdw/`): `Pool Activity` & `Warehouse Activity` tabs, Query Insights 5-minute buckets, 15-minute ingestion lag exclusion, `1 h`–`24 h` history, `5`/`15`/`30 min` refresh, `V` pool dropdown, `D` details dialog, local + UTC pin/callout.
   - Query Editor & IntelliSense: `QUALIFY`, FROM-first queries, named `WINDOW`, `MEDIAN`/`QUANTILE`/`APPROX_MEDIAN`/`APPROX_QUANTILE`, Fabric AI functions, Query Insights views/schema; Estimated Plan works while Actual Plan and Live Query Statistics are disabled.

2. **Update [Object-Explorer.md](file:///home/radu/go/gossms.wiki/Object-Explorer.md)**
   - `[x]` hide / `View ▸ Object Explorer` restore (`internal/tui/app_focus.go`).
   - `Group by Schema` (`Alt+G`, View menu, title-bar button with tooltip) across Tables, Views, Synonyms, Stored Procedures, Functions, Sequences, Types, and Details.
   - Active database highlight (bold / yellow in Dark theme) + `Use Database` context menu item (`internal/tui/query_panel_database.go`).
   - Saved profile root `Profile (server)`; disabled objects dimmed in tree.
   - Tree style (`[+]` vs `lines`) and Midnight Commander (`mc` / `mc - retro`) styling (`/` folder prefixes, orange property/size emphasis, `/..` parent row, hidden outer grid edges, `(Stopped)` suffix on event sessions).
   - **Object Explorer Details**: **Table and View Details** composite panels (`detail_browser_object_pane.go`, `detail_browser_table_summary.go`), full-panel read-only **module definitions** (`detail_browser_module_definition.go` for procedures, functions, DML/database/server triggers), **Enter** & double-click navigation, catalog-backed columns for most folders.
   - New objects & maintenance: `New Schema`, `New Sequence`, `New Synonym`, DML trigger `Enable`/`Disable` (`explorer_dml_trigger_toggle_test.go`), Index `Rebuild...`/`Reorganize...`/`Disable...` (`explorer_index_actions.go`), Statistics `AUTO_DROP` & `PERSIST_SAMPLE_PERCENT` (`new_statistics_dialog.go`, `statistics_props.go`).
   - Note Azure SQL Database (`EngineEdition 5`) & Fabric DW tree gating (`explorer_features.go`).

3. **Update [Query-Editor.md](file:///home/radu/go/gossms.wiki/Query-Editor.md)**
   - **Export Results** (`query_panel_export.go`: CSV, TSV, JSON, XML via `File ▸ Export Results` or grid/corner context menu; formula neutralization option).
   - **Picture Viewer** (`picture_panel.go`: `Show Value` on binary PNG/JPEG/GIF/BMP/TIFF/WebP cell or `File ▸ Open`, fit/zoom/pan, sextant/ASCII toggle, brightness/contrast, `Ctrl+S` save original bytes).
   - Right-click clipboard menu on dialog fields & read-only text views (`Messages`, `Results To Text`, Plan XML, Log Viewer filter).
   - Find & Replace rescoping (`find_replace_dialog.go`) and `Ctrl+F3` word-at-cursor.
   - `SQL format style` (`Standard` / `Lowercase`) in Options and `Edit ▸ Format Document` submenu.
   - Fabric T-SQL highlighting and IntelliSense additions (`GRANT`/`DENY`/`REVOKE`, `QUALIFY`, `OVER`, `OPENROWSET(BULK)`, UDTs, DDL/DML positions, Fabric AI & Query Insights).

4. **Update [Scripting.md](file:///home/radu/go/gossms.wiki/Scripting.md)**
   - Document **`Generate Scripts...`** on a database node (`generate_scripts_dialog.go`: dependency-ordered user objects, optional permissions, Background Task with progress/cancel, query window or file).

5. **Update [Security.md](file:///home/radu/go/gossms.wiki/Security.md)**
   - **Fix outdated line 88–89**: `"Application roles are a separate principal type and are not covered."` — goSSMS now has **New Application Role** (`new_application_role_dialog.go`) and **Application Role Properties** (`application_role_props.go`), listed beside Database Roles and included in permission/principal matrices.
   - Document **New Schema**, **New Database Role**, and **New Server Role** dialogs.

6. **Update [Activity-Monitor.md](file:///home/radu/go/gossms.wiki/Activity-Monitor.md)**
   - Add **Fabric Data Warehouse** (`Pool Activity` and `Warehouse Activity` tabs, linking to `Fabric-Data-Warehouse.md`).
   - Document shared header & compact `Refresh` button, `S` (all sleeping sessions) / `A` (`additional_info`) switches on `Sessions`, `Show Live Execution Plan` / `Kill Process` right-click items, and preserved dragged column widths.

7. **Update [Backup-and-Restore.md](file:///home/radu/go/gossms.wiki/Backup-and-Restore.md)**
   - Document Restore **`WITH STANDBY`** (with `Standby file:` / `ROLLBACK_UNDO_<target>.BAK`) and **point-in-time (`STOPAT`)** options (`restore_dialog.go`), plus backup/snapshot filename sanitization.

8. **Update [Query-Store.md](file:///home/radu/go/gossms.wiki/Query-Store.md)**
   - Document **Query Wait Statistics** drill-down (`Enter` / double-click a category or `"All categories"`, `Esc` / `Backspace` back) and Details navigation / 7-report fallback listing.

9. **Update [Always-On.md](file:///home/radu/go/gossms.wiki/Always-On.md)**
   - Document **New Database Mirroring Endpoint...** (`new_endpoint_dialog.go`: cross-instance public certificate exchange over TDS without copying files).

10. **Update [Azure-SQL-Managed-Instance.md](file:///home/radu/go/gossms.wiki/Azure-SQL-Managed-Instance.md)**
    - Note `EngineEdition`-based Azure SQL Database detection (`explorer_features.go`), `Use Database` disabled on database-scoped engines (`query_panel_database.go`), and cross-link to `Fabric-Data-Warehouse.md`.

11. **Final Link & Consistency Pass**
    - Verify all `https://github.com/radix29/gossms/wiki/...` links and `#anchors` across every page in `/home/radu/go/gossms.wiki`, especially ensuring `CLI-Jobs-and-Maintenance.md` and `Fabric-Data-Warehouse.md` exist and match `_Sidebar.md`, `Home.md`, `TUI.md`, and `Command-Line.md`.
