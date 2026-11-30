# ![](AnyShortcutPlusAppIcon.png) 

# AnyShortcut+

AnyShortcut+ is a fork of Thomas Axelsson's [AnyShortcut](https://github.com/thomasa88/AnyShortcut) add-in for Autodesk® Fusion™, extended with always-on command capture, persistent assigned shortcuts, and enhanced command discovery. It makes it easy to assign keyboard shortcuts to commands that aren't normally accessible through the toolbar — things buried in right-click context menus, or commands that only appear under specific conditions. It also includes a handful of built-in commands for things Fusion can't easily expose on its own (like *Look At Sketch*).

If you run into issues, check the [Fusion Quirks](#fusion-quirks) section first.

---

## How It Works

AnyShortcut+ runs in the background and automatically tracks the last 10 commands you use in Fusion, keeping them in a **Recent Commands** history. No need to turn anything on — just work normally, then come back and assign shortcuts when you find something worth binding.

The real value is in commands you can't reach from the toolbar at all. A good example is *Cycle Component Color*, which only appears in the right-click context menu when *Inspect → Display Component Colors* is enabled. With AnyShortcut+, use it once, find it in Recent Commands, add it to Assigned Shortcuts, and bind a key.

---

## Panel Layout

The AnyShortcut+ panel lives under the **Utilities** workspace and has three sections:

### Built-in Commands

Commands that are always available regardless of your recent activity. Assign shortcuts to them the usual way (right-click → Change Keyboard Shortcut).

| Command | What it does |
|---|---|
| Look At Sketch | Rotates the view to face the sketch you're currently editing |
| Look At Selected or Sketch | Looks at the selected object, or falls back to the active sketch |
| Activate (containing) Component | Activates the component that contains your selection |
| Repeat Last Command | Re-runs the last command (works reliably with a shortcut, unlike Fusion's native repeat) |
| Timeline → Roll to Beginning/Back/Forward/End | Navigate the history marker |
| View Orientation → Front/Back/Top/Bottom/Left/Right | Snap the camera to a standard view |

![Built-in Commands panel](builtin_screenshot.png)

### Assigned Shortcuts

A persistent list of commands you've decided to bind shortcuts to. Commands stay here across sessions so they're always available for right-clicking to assign or change a key.

Click **Manage Assigned Shortcuts...** to open a dialog that shows your recent command history alongside anything already assigned. Check a command to add it; uncheck to remove it.

![Assigned Shortcuts panel](assigned_shortcuts_sample.png)

### Recent Commands

The last 10 commands you ran in Fusion, updated automatically as you work. Oldest entries roll off as new ones come in. Use this as a quick reference for what you've been doing, or open **Manage Assigned Shortcuts...** to promote something to the Assigned list.

**Clear Recent History** wipes the list if you want a clean slate.

![Recent Commands panel](recent_command_sample.png)

---

## Finding Hidden Commands

**Recent Commands → Dump Command List...** writes a tab-delimited file (`available_commands.txt`) to the add-in folder with every command Fusion knows about. It scans the entire toolbar tree to identify which commands are and aren't accessible from any menu, and splits the output into two sections:

- **NOT IN ANY TOOLBAR MENU** — commands only reachable via context menus, API calls, or specific UI states. These are the best candidates for shortcuts.
- **All commands with toolbar locations** — everything else, with the full menu path showing where each one lives.

Open the file in Excel or any text editor that handles tabs.

---

## How Shortcuts Work in Fusion

A few things worth knowing before you start assigning shortcuts:

- **Shortcuts persist without AnyShortcut+ running.** Once assigned, a shortcut is stored by Fusion itself and works even if this add-in is disabled or uninstalled.

- **Shortcuts sync across computers.** They're tied to your Autodesk account, not the machine or the design file. Open Fusion on another computer and your shortcuts are already there.

- **A newly assigned shortcut may not appear in the UI until you restart Fusion**, but it works immediately. You can verify it via *Change Keyboard Shortcut* on the command in the Assigned Shortcuts list.

- **Mac CMD key ≠ Windows.** If you assign a shortcut using the CMD key on a Mac, it will likely not work on Windows — CMD is interpreted as the Meta key (Windows key) on a PC, which Fusion doesn't handle. Use Ctrl-based shortcuts if you work across both platforms.

---

## Fusion Quirks

A few things to be aware of:

- **Shortcuts may not display after restart**, but they still work. You can verify them via *Change Keyboard Shortcut* or the [KeyboardShortcutsSimple](https://github.com/thomasa88/KeyboardShortcutsSimple/blob/master/README.md) add-in.

- **Some key combinations can't be saved** by Fusion across restarts (e.g. Alt+Left). If a shortcut disappears, try a different key combination.

- **Menu items in sub-menus aren't always clickable** ([known API bug](https://forums.autodesk.com/t5/fusion-360-api-and-scripts/api-bug-cannot-click-menu-items-in-nested-dropdown/td-p/9669144)), but you don't need to click them to assign a shortcut — the shortcut will still work.

- **Not everything becomes a command.** Some actions in Fusion don't fire a command event at all (e.g. *Pick Circle/Arc Tangent*), so they'll never show up in Recent Commands.

---

## Ideas for Commands to Assign

| Command | Notes |
|---|---|
| Cycle Component Color | Only appears in right-click when *Inspect → Display Component Colors* is on. Classic example of what this add-in is for. |
| Isolate | Hides everything except the selected component. |
| Rename (timeline) | Select a timeline item and press the shortcut to rename it inline. |
| Find in Browser | Highlights the selected item in the component browser. |
| Find in Window | The reverse — highlights in the viewport. |
| Remove | Like Delete, but appears as a timeline feature. |
| Activate Component | Works on components and occurrences in 3D space, not bodies or faces. |
| Simulate (or any workspace) | Quick-switch to a workspace without hunting through the toolbar. |

---

## Installation

Download `AnyShortcutPlus.zip` from the [Releases](https://github.com/edjohnson100/AnyShortcutPlus/releases) page and extract the `AnyShortcutPlus` folder. Then choose one of the two options below.

### Option 1: Install in the Default Fusion Directory

1. Move the `AnyShortcutPlus` folder into your Fusion add-ins directory:
   - **Windows:** `%appdata%\Autodesk\Autodesk Fusion 360\API\Addins`
   - **Mac:** `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/Addins`
2. Press **Shift+S** in Fusion to open the **Scripts and Add-Ins** dialog.
3. Select the **Add-Ins** tab. You should see **AnyShortcutPlus** in the list. Check **Run on Startup**, then click **Run**.

### Option 2: Install in a Custom Directory

1. Place the `AnyShortcutPlus` folder anywhere you like (e.g. `Documents\Fusion_Tools\AnyShortcutPlus`).
2. Press **Shift+S** in Fusion to open the **Scripts and Add-Ins** dialog.
3. Click the **+** icon next to the search box and select **Script or add-in from device**.
4. Navigate to your folder, select `AnyShortcutPlus`, and click **Select Folder**.
5. Select the **Add-Ins** tab. You should see **AnyShortcutPlus** listed. Check **Run on Startup**, then click **Run**.

The **Utilities → AnyShortcut+** panel will appear immediately. To temporarily disable the add-in, press **Shift+S**, go to the **Add-Ins** tab, select AnyShortcut+, and click **Stop**.

---

## License

MIT. See [LICENSE](LICENSE).

Originally created by [Thomas Axelsson](https://github.com/thomasa88/AnyShortcut). This fork adds always-on command capture, a rolling Recent Commands history, the Assigned Shortcuts workflow with a dialog-based manager, Pause/Resume history capture, and an enhanced command dump that identifies commands not accessible from any toolbar. Fork maintained by Ed Johnson.

---

## Changelog

* v 1.3.0
  * Dedicated icons for Pause/Resume History Capture (previously shared the *record* icon)
  * New icons for Manage Assigned Shortcuts, Assigned Shortcuts dropdown, Clear History, and Dump Command List (previously used generic placeholder)
  * Removed unused legacy icon folders (`anyshortcut`, `bak`, `banner`, `stop`)
* v 1.2.0
  * Always-on command capture — no more start/stop recording; recent history updates automatically
  * Rolling 10-command history with automatic eviction of oldest entries
  * Assigned Shortcuts list persists across sessions
  * **Manage Assigned Shortcuts** dialog for adding and removing commands without editing JSON
  * Dump Command List now identifies commands with no toolbar location (context-menu / API only) as prime shortcut candidates, and shows full toolbar paths for all other commands
  * Removed manual start/stop recording toggle and "Mark Last Command as Assigned" button
* v 1.1.2
  * Fix selecCmd error for Look At commands
* v 1.1.1
  * Fix disabled Record button after Fusion update
* v 1.1.0
  * New custom icons for *Look At*, *Activate*, and timeline actions
* v 1.0.3
  * Promote *Record*/*Stop* button to toolbar
* v 1.0.2
  * Enable *Run on Startup* by default
* v 1.0.1
  * Fix no options under AnyShortcut on Mac
* v 1.0.0
  * Promote menu to top-level; icons; fix *Activate Component* for root entities; rename *Tracker* to *Recorder*
* v 0.4.x
  * MIT license; Repeat last command; restructured menus
* v 0.3.0
  * View orientation commands
