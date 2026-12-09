[← goSSMS Home](https://github.com/radix29/gossms/wiki)

# Options and the terminal

What you can turn, where goSSMS keeps it, and what a terminal does to the keys and colours
you think you asked for.

## Tools ▸ Options

Eleven settings across four sections (**Appearance**, **Query Editor**,
**Results**, **Extended Events**), applied **live** — no restart, and no screen
tear:

| | |
|---|---|
| **Color theme** | `Dark` (the default) / `Light` / `mc` / `mc - retro`. The active style is read from the palette at draw time, so switching is a palette swap and everything repaints in place. `mc` and `mc - retro` bring Midnight Commander styling (with `mc - retro` adding `/`-prefixed fixed folders, orange name/size emphasis, hidden outer grid edges, and a `/..` parent row in Object Explorer Details) |
| **Tree style** | `[+]` (expander boxes, default for `Dark` and `Light`) / `lines` (connected `├`/`└` branches, default for `mc` and `mc - retro`). Saved **separately per color theme** |
| **Object Explorer icons** | `Emoji` (the default) / `Symbols` / `Portable` / `None`. Symbols uses geometric glyphs instead of emoji; Portable replaces the one glyph not every font has (the column mark) with a plain bullet; None draws no icons. The tree is rebuilt on OK, so the change shows at once |
| **SQL format style** | `Standard` (the default) / `Lowercase` — the default style used by **Edit ▸ Format Document** (**Alt+Shift+F** / **Alt+F**) |
| **Indent size (spaces)** | The editor's tab width, pushed into every open query panel and property sheet immediately, and used for new ones |
| **Enable IntelliSense (autocomplete)** | On or off for the whole feature |
| **Max default cell length** | How many characters a results-grid cell shows before truncating; a column dragged wider shows more |
| **Max characters per column (text)** | The same cap for Results To Text — SSMS's "Maximum number of characters displayed in each column" |
| **Max fetch rows (0 = unlimited)** | How many rows a query panel keeps of each result set, in grid, text and file mode alike. Reaching it **cancels the rest of the script**, later `GO` batches included, and the results status line and Messages say so — see [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor#max-fetch-rows). A run reads it when it starts |
| **Neutralize spreadsheet formulas on export** | On by default. In CSV and TSV exports (Results To File and Export Results), prefixes `'` to text cells starting with `=`, `+`, `-`, `@`, a tab, or a carriage return so spreadsheets do not execute them as formulas; numeric columns are exempt |
| **Viewer holds (events)** | How many events the live Extended Events viewer keeps, which is what bounds its memory on a chatty session. A viewer takes it when it opens; open ones keep theirs |

`OK` writes the config; `Cancel` or `Esc` closes without applying. The indent size is the one
setting with a second step behind it — it lives in each editor, so the dialog pushes it into
the panels that are already open rather than waiting for them to be recreated.

## Where the state lives

| | |
|---|---|
| **Config and saved connections** | `<user config dir>/gossms/config.json` — one file holding both the settings above and the connection history, so a machine's worth of servers and a personal theme travel together. Connections are addressed by server and instance, the way Object Explorer shows them |
| **Log** | `<user config dir>/gossms/gossms.log`, rotated at a size cap; the path is shown in **Help ▸ About**. Logging is on by default and needs no environment variable |
| **Recovered query text** | Written when the process would otherwise lose it: see [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor) |

The user config directory is `%APPDATA%` on Windows (for the Microsoft Store
build: `%LOCALAPPDATA%\Packages\radix29.goSSMS_<id>\LocalCache\Roaming`),
`$XDG_CONFIG_HOME` or `~/.config` on Linux, and
`~/Library/Application Support` on macOS.

Config saves are atomic; when several instances wait on the config file lock,
stale lock files are recovered safely. **Help ▸ Check for Updates** queries
GitHub's latest release API on demand (the Microsoft Store build delegates
updates to the Store).

## The terminal is part of the product

goSSMS is a terminal application, and the terminal decides what it can promise.

- **Clipboard.** On Windows, goSSMS uses the native Win32 clipboard directly; on
  macOS and Linux it uses the terminal/OS clipboard and reports when a terminal
  does not support OSC 52. Every text field in every dialog, and read-only text
  views, also offer a right-click Cut/Copy/Paste/Select All menu.
- **24-bit colour.** `COLORTERM=truecolor|24bit` — or a `TERM` value that is known to have
  it, such as `xterm-256color`, `alacritty`, `foot-direct` or `wezterm`. Windows Terminal
  advertises it through `WT_SESSION` (**use [Windows Terminal](https://aka.ms/terminal) on
  Windows**; the legacy `conhost.exe` shows visual artifacts). Without true colour the 16
  ANSI colours are used and the theme reads *roughly* rather than as designed: goSSMS
  themes use custom palette shades that sit between the basic box colours.
- **Mouse.** Mouse reporting is enabled for the whole window, so click, drag, resize and the
  wheels work in the tree, the grids, the splitters and the tabs. The price is that the
  terminal no longer hands you its own select-to-copy: copy is in-app (**Ctrl+C** where a
  copy would mean that — `Shift+Click` to follow a URL), and the terminal's own copy is still
  available with `Shift` held where the terminal keeps a key for it.
- **Keys.** See [Keys and mouse](https://github.com/radix29/gossms/wiki/Keys-and-Mouse): a
  window manager, a terminal multiplexer or an IME can claim a chord before goSSMS sees it.
  **Help ▸ Key Diagnostics** prints every key and mouse event with its modifiers and timing,
  which is the difference between a wrong binding and a key your terminal kept.
- **A terminal that quits on a dropped connection** (a closed SSH session, a window closed
  out from under the process) gets an emergency save rather than a lost buffer, because the
  alternative is a rule nobody learns before they need it.
- **Performance** is a per-frame budget rather than a polling loop: the screen redraws when
  something changes, and a 100,000-row grid that is not on screen is not drawn. The result is
  that idle CPU is what your terminal's own blinking cursor costs, and a query that returns a
  hundred thousand rows streams into a grid instead of freezing it.

If the mouse does not work, set `TERM` to `xterm-256color`, or use Windows Terminal; if the
colours look off, check `COLORTERM`; if a key does nothing, check Key Diagnostics before
blaming the app.

## See also

- [Keys and mouse](https://github.com/radix29/gossms/wiki/Keys-and-Mouse)
- [Connecting](https://github.com/radix29/gossms/wiki/Connecting) — what is saved, and how secrets are kept
- [Query Editor](https://github.com/radix29/gossms/wiki/Query-Editor)

[← Home](https://github.com/radix29/gossms/wiki)
