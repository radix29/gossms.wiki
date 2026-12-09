[← goSSMS Home](https://github.com/radix29/gossms/wiki) ·
[← TUI](https://github.com/radix29/gossms/wiki/TUI)

# Microsoft Fabric Data Warehouse

goSSMS recognises a Microsoft Fabric Data Warehouse from its SQL Server
`EngineEdition`, then presents the features that Fabric supports rather than a
tree full of SQL Server operations that cannot work. It uses the normal
Connect dialog and query editor; save a profile as usual.

## Object Explorer

Fabric's root contains **Databases** and **Security**. Warehouses in the
Databases folder use a bank icon; `master` retains the normal database icon.
Inside a warehouse, the explorer includes Fabric objects such as **External
Data Sources** and **External Functions** alongside the applicable schema
objects.

Server and database capabilities not exposed by Fabric are deliberately
absent: Constraints, Triggers, Indexes, Server Objects, Agent, Replication,
Management, Query Store, and database Backup, Restore, Shrink, Detach, and
Create Database actions. That is a capability boundary, not a permissions
failure.

**Details** remain useful on Fabric. Table Details and Statistics expose the
available Fabric table-health metrics; statistics use `sys.stats` and `DBCC
SHOW_STATISTICS`. Properties which Fabric does not provide display `n/a`,
rather than a misleading empty or zero value. See [Object
Explorer](https://github.com/radix29/gossms/wiki/Object-Explorer) for Details
navigation and the shared Explorer controls.

## Fabric Activity Monitor

Open **Activity Monitor** from the View menu or the Object Explorer context
menu. On a Fabric warehouse it has two tabs:

- **Pool Activity** shows capacity/pool activity. Press `V` to select a pool
  in the drop-down and `D` to open the selected item’s details.
- **Warehouse Activity** uses Query Insights to show workload history in
  five-minute buckets. The ingestion delay is accounted for: the newest 15
  minutes are excluded rather than shown as an artificial dip.

Choose a history range from **1 h** through **24 h**, and a compact refresh
interval of **5**, **15**, or **30 min**. The monitor labels both local time
and UTC where a timestamp, pinned range, or callout needs an unambiguous
clock. The normal Activity Monitor keys remain available; see [Activity
Monitor](https://github.com/radix29/gossms/wiki/Activity-Monitor).

## Query editor, highlighting, and IntelliSense

Fabric T-SQL receives its own highlighting and completion vocabulary. The
editor recognises Fabric's FROM-first query form, `QUALIFY`, named `WINDOW`
clauses, and analytics functions such as `MEDIAN`, `QUANTILE`,
`APPROX_MEDIAN`, and `APPROX_QUANTILE`. IntelliSense also covers Fabric AI
functions and the Query Insights schemas and views.

**Estimated Plan** remains available: it compiles the query without executing
it. **Actual Plan** and **Live Query Statistics** are disabled for Fabric,
where their SQL Server execution-plan facilities are not available. For the
rest of the editor workflow — formatting, export, Find/Replace, and image
cells — see [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor).

## Related connections

Azure SQL Database and Fabric are detected independently from their
`EngineEdition` values, so they receive their own compatible Object Explorer
trees. [Azure SQL Managed
Instance](https://github.com/radix29/gossms/wiki/Azure-SQL-Managed-Instance)
has its separate platform notes.
