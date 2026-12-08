# ProjectVault
**Version:** 2.4.0

**Author:** Ed Johnson (Making With An EdJ)

**Back up an entire Fusion cloud project (or any folder in it) to your local drive, from a dockable palette.**

<img src="ProjectVaultAppIcon.png" alt="App Icon" width="300">

## Introduction: The "Why" and "What"

Fusion stores your designs in the cloud, and exporting them by hand means opening each file and saving a local copy one at a time. That gets old fast when a project has hundreds of designs spread across nested folders.

**ProjectVault** is an add-in that crawls a cloud project and exports every design to your computer, recreating the cloud folder structure locally. Repeat backups are fast, because designs that haven't changed are skipped without being opened.

* **Whole-project or single-folder export:** Back up the entire project, or pick a single folder (such as `Folder/Subfolder`) from a dropdown.
* **Fast repeat backups:** Skip files that are already up to date. In testing, a 313-design project took about 5 minutes on a repeat pass, compared with 46 minutes for the first full export.
* **Non-design files too:** Optionally download txt, csv, zip, image and other uploaded files alongside your designs.
* **Drawings:** Drawings can't be downloaded, so they can be opened and exported to PDF (and DXF/DWG where the API allows), or opened for you to export by hand.
* **Design archives:** Designs are exported as Fusion archive (`.f3d`) files. Designs with linked external components are saved as `Name.f3z.f3d` so Fusion recognizes them when you upload them again. These keep their links to the original designs but, unlike a true `.f3z`, do not embed the referenced parts.
* **Optional STEP, STL and 3MF:** Tick the formats you want alongside (or instead of) the `.f3d`. Each exports the whole design as a single file with all visible bodies; STL and 3MF use high mesh refinement. STEP also carries the geometry of linked components.
* **Reports and a running log:** A progress panel with live counters and a Stop button runs during the export. The full report (counts, linked assemblies, failures, elapsed time) goes to the Text Commands window and is appended to `!Project_Export_Log.txt` in the export folder.
* **Search your whole library:** Every backup also builds a local index of your cloud files and reads each design's Changelog Sidecar stats, so the Search tab can find any file by name, folder, project, type, date, changelog or backup state.
* **Backup profiles and themes:** Save your settings as named profiles, and choose from the seven standard themes (plus System).

---
## ✨ What's New in v2.4.0

* **Every backup keeps its own data:** The search index, changelog stats and backup history now live in a `!ProjectVault_Data` folder inside each backup destination. Different backups never mix, and the data travels with the backup if you copy or move it. A new **Backup data** section on the Search tab shows which backup Search is using and lets you switch (see "Data Storage" below).
* **Unreachable drive is handled:** If the backup location is not available, Search says so instead of silently falling back.

## ✨ What's New in v2.3.0

* **Drawings go last:** Fusion closes the palette when a drawing opens, so drawings are now processed as a final phase after everything else. The palette stays available for the main backup, and it comes back (in its old position, with the result) when the drawings are done.
* **Optional ZIP:** Tick **Create ZIP after backup** to also get a timestamped ZIP of the project folder beside it in the destination, handy for copying or moving the whole backup. The backup folder itself is unchanged.
* **A second toolbar button:** ProjectVault is now also under **Utilities → Add-Ins**.

## ✨ What's New in v2.2.0

* **Self-contained F3Z tracking for linked assemblies:** A backup can only save a linked design with its links (`Name.f3z.f3d`). Find them with the Search tab's new **Linked F3Z** filter (**Needs F3Z export** / **F3Z saved**), click **Open in Fusion**, export an F3Z, and save it as `Name.f3z` in the **Show Backup** folder (the card shows the exact name). The next search marks it saved, and flags it **out of date** if the cloud design changes later or **not readable** if the file is not a valid F3Z. Nothing is stored or written to your designs.
* **Smaller app icons:** The add-in icon images are much smaller, so the download is about half the size.

## ✨ What's New in v2.1.0

* **One pass does it all:** A backup now also refreshes the Search index and reads each design's changelog stats. Up-to-date designs that were never scanned are opened (without exporting) just for the scan.
* **Index and scan only:** A new **What to do** choice on the Backup tab runs the index and scan without exporting anything or needing a destination.
* **Several projects at once:** Choose **Several projects, whole** under **Scope**, tick your projects, and run them one after another. Each project saves its results as it finishes, so a Stop or a crash only loses the project in progress.
* **Backup history in Search:** Each result shows when and in which formats it was last backed up, and warns when the cloud has a newer version. Filter by **Backed up** or **Never backed up**. **Show Backup** highlights the file in Explorer or Finder; **Open output folder** opens the backup location.
* **Duplicate names and renames handled:** Files that share a name in a folder are saved with a short id suffix instead of overwriting each other. Renaming or moving a design moves its old backup copy to a `!Superseded` folder (nothing is deleted), and **Clean up renamed files** finds older leftovers.
* **Open in browser:** View and use Search in a normal browser window for a larger view (see "Open in browser and security" below).
* **Polish:** The title and tabs stay pinned, results are collapsible, and buttons, pills and sections use your theme's colors.

*Earlier releases follow.*

## ✨ What's New in v2.0.0

* **Now an add-in with a dockable palette:** The step-by-step prompts of v1 are now fields on a **Backup** tab, with the **Start Backup** button and progress bar pinned to the bottom of the palette.
* **Pick, don't type:** The project and folder fields are dropdowns, with **Use current** for the project open in the Data Panel. The cloud lists load only when you click **Load list**, because reading a large hub can pause Fusion.
* **Clear destination:** The destination is labeled as the *parent* folder, and a live line shows the exact folder the backup will use.
* **Backup profiles:** Save and reload your backup settings by name.
* **Design formats:** Export STEP, STL and 3MF alongside the Fusion archive. Sketch-only designs are detected and reported instead of failing.
* **Live progress and Stop:** Counters for exported, skipped, failed and no-body designs, and a **Stop after next export** button. A stopped run is recorded in the report and log.
* **Open the log in one click:** **Open log file** and **Open log folder** buttons under **Last backup result**.
* **Standard themes:** Seven themes plus System, with theme import and export compatible with Theme Designer Pro.
* **Reminder:** Install it as an **add-in** (`API\AddIns`), not a script.

*For older release notes, please see the **CHANGELOG**.*

## Installation

### Manual Installation Options

This add-in requires a quick manual installation. You can choose to install it in Fusion's default directory or a custom folder of your choice.

#### Option 1: Install in the Default Fusion Directory
1. **Download:** Download the latest release ZIP (`ProjectVault-vX.Y.Z.zip`) from the [Latest Release](https://github.com/edjohnson100/ProjectVault/releases/latest) and extract the `ProjectVault` folder (it is already named correctly for Fusion).
   *(Alternatively, download the [ProjectVault Main Branch](https://github.com/edjohnson100/ProjectVault/archive/refs/heads/main.zip) or use the green `Code` button → **Download ZIP**, then extract and rename `ProjectVault-main` to `ProjectVault` — Fusion requires the folder name to match the add-in name exactly.)*
2. **Move the Folder:** Move the entire `ProjectVault` folder into your native Fusion Add-Ins directory:
   * **Windows:** `%appdata%\Autodesk\Autodesk Fusion 360\API\AddIns`
     * *Note: This path is hidden by default in Windows. Copy and paste the entire path above into the File Explorer address bar to navigate there directly, bypassing the need to toggle hidden files/folders on.*
   * **Mac:** `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns`
     * *Note: `~/Library` is hidden by default on macOS as well. In Finder, press `Cmd+Shift+G` (Go to Folder), paste the path above, and press Enter to navigate there directly.*
3. **Open Fusion:** Press `Shift + S` to open the **Scripts and Add-Ins** dialog.
4. **Run the Add-in:** Make sure the **Add-Ins** filter checkbox is checked. You should see **ProjectVault** in the list of add-ins. You may want to check the **Run on startup** option so it automatically runs when Fusion starts. Click the **Run** icon to execute the add-in.

#### Option 2: Install in a Custom Directory
1. **Download:** Download the latest release ZIP (`ProjectVault-vX.Y.Z.zip`) from the [Latest Release](https://github.com/edjohnson100/ProjectVault/releases/latest) and extract the `ProjectVault` folder (it is already named correctly for Fusion).
   *(Alternatively, download the [ProjectVault Main Branch](https://github.com/edjohnson100/ProjectVault/archive/refs/heads/main.zip) or use the green `Code` button → **Download ZIP**, then extract and rename `ProjectVault-main` to `ProjectVault` — Fusion requires the folder name to match the add-in name exactly.)*
2. **Organize:** Create a dedicated folder on your computer for your Fusion tools (e.g., `Documents\Fusion_Tools`) and move the `ProjectVault` folder inside it.
3. **Open Fusion:** Press `Shift + S` to open the **Scripts and Add-Ins** dialog.
4. **Add the Add-in:** Click the grey **"+"** icon next to the search box at the top of the dialog and select **Script or add-in from device**.
5. **Locate:** Navigate to your custom folder, select the `ProjectVault` folder, and click **Select Folder**.
6. **Run the Add-in:** Make sure the **Add-Ins** filter checkbox is checked. You should see **ProjectVault** in the list of add-ins. You may want to check the **Run on startup** option so it automatically runs when Fusion starts. Click the **Run** icon to execute the add-in.

A **ProjectVault** button appears in the toolbar under **Solid → Create** and also under **Utilities → Add-Ins**. Either one opens the palette.

## Using ProjectVault

Click the **ProjectVault** toolbar button to open the palette. The **Backup** tab has these fields:

1. **Cloud project.** A dropdown that starts with just the project active in the Data Panel. **Use current** re-fills it from whatever is open in the Data Panel now. **Load list** reads every project in your hub into the dropdown when you want a different one (this can pause Fusion on a large hub, so it only happens when you click).
2. **Folder (optional).** Starts as **(Entire project)**, which backs up everything from the root. Click **Load list** to read the selected project's folders (as `Folder/Subfolder` paths) and pick a single one. When it finishes, the hint shows how many folders and designs were found, such as "42 folder(s), 313 design(s) loaded." Like the project list, this only happens when you click, because it can pause Fusion on a large project.
3. **Local parent folder.** Type a path or click **Browse...**. This is the *parent*: a subfolder named after the cloud project (plus matching subfolders for a chosen folder) is created inside it, and a line under the field shows the exact path the backup will use.
4. **Design formats.** Fusion archive (.f3d) is on by default; add STEP, STL and/or 3MF if you want them. Each is one file per design (`Name.step`, `Name.stl`, `Name.3mf`) next to the `.f3d`. At least one format must be selected. Designs with no visible bodies (for example sketch-only designs made for a DXF) get only the `.f3d`; they are listed in the report.
5. **Skip files that are already up to date.** Much faster for repeat backups, since unchanged designs are never opened. A design is skipped only when every selected format is current, so adding STEP later creates just the STEP files. Turn it off to overwrite everything.
6. **Also download non-design files.** Downloads txt, csv, zip, image and other uploaded files alongside your designs.
7. **Drawings.** Drawings can't be downloaded, so choose to skip them, open and auto-export them (PDF, DXF and/or DWG), or open them and leave them open for a manual export. Fusion closes the palette when a drawing opens, so drawings are processed last and the palette returns at the end.
8. **Create ZIP after backup.** Optional. Writes a timestamped ZIP of the project folder next to it in the destination (an extra copy to move or share; not created if you stop the run).

Click **Start Backup**. Progress shows in the palette, and the result appears under **Last backup result**, with buttons to open the log file or its folder. The complete report is also written to the Text Commands window and appended to `!Project_Export_Log.txt` in the project's export folder.

**Backup profiles** let you save the current settings under a name and load them later. The **Themes** tab has the theme picker, font settings, and theme import and export.

### Search, indexing and scanning

The **Search** tab searches a local index of your cloud files (`catalog.json`, kept in the backup's `!ProjectVault_Data` folder). Every backup refreshes the index for the files it walks, so you rarely need the separate **Index** section there. Each result shows where the file lives, when it was last modified and backed up, and (for designs) the Changelog Sidecar counts and latest entry. The filters (Project, Type, Modified, Changelog, Backup, Linked F3Z, Sort by) stay pinned at the top while results scroll. **Open in Fusion** opens the file; **Show Backup** opens your file manager on the backed-up copy. Linked assemblies have their own **Type** filter, and the **Linked F3Z** filter lists the ones that still need a hand-exported F3Z.

On the **Backup** tab, **What to do** chooses between a normal backup and **Index and scan only**. Index and scan only needs no destination or formats, exports nothing, and only opens designs whose changelog stats are missing or out of date. **Scope** chooses one project (optionally one folder) or several whole projects; click **Load list**, tick the projects, and they run one after another. For a first run over a whole library, expect it to open every design once. If Fusion ever crashes mid-run, `last_activity.txt` in the add-in folder names the project and file it was on, and the projects that already finished are saved.

### Renamed, moved and same-named designs

Local file names come from the cloud names, so ProjectVault tracks each design by its cloud id. If you rename or move a design, the next backup writes it under the new name and moves the old copy to a `!Superseded` folder in the project's backup folder; nothing is deleted. **Clean up renamed files** (Backup tab) finds old copies left from before this tracking and moves them there on request (run a backup or index first so the comparison is current). When several files in one cloud folder share a name, each is saved with a short id suffix such as `Name [3fa9c1]` so none overwrites another, and the report lists them.

### Open in browser and security

**Open in browser** (Search tab) shows the same Search in your default browser. Because it starts a small web server inside Fusion, it is locked down:

* It starts only when you click the button, listens on `127.0.0.1` only (never the network) on a random port, and stops when Fusion or the add-in closes.
* The link carries a random key that becomes an HttpOnly, SameSite=Strict cookie; requests without it are refused, and each session makes a new key.
* Requests that are not addressed to the server itself are refused (protects against DNS rebinding), and no cross-site access is allowed.
* Only the three page files and four actions are available: load starting data, search, Show Backup and Open in Fusion. Starting backups, changing settings and reading the cloud cannot be done from the browser.
* The server never calls the Fusion API itself; Open in Fusion is handed to Fusion's main thread, and file paths always come from the local backup history, not from the page.
* **Keep in mind:** it is plain HTTP on your own machine, and the link (with its key) is in your browser's history. Do not share it. Anyone who has it can see your file, project and changelog names in Search until you restart Fusion.

### Good to know

* **Linked assemblies:** A design with linked external components is saved as `Name.f3z.f3d`. It keeps its links to the original designs but does not embed the referenced parts, so it won't restore on its own if the cloud originals are deleted. The report lists these designs, so you can export them by hand as true F3Z files from Fusion's own export if you want a self-contained backup. Use the Search tab's **Linked F3Z** filter to track them: save each export as `Name.f3z` next to the backed-up `Name.f3z.f3d` (**Show Backup** opens that folder) and the result card turns green. If the design changes in the cloud afterwards, it is flagged out of date.
* **Drawings:** PDF export is the dependable option. DXF and DWG are preview features of the Fusion API, and exporting a drawing's tables as CSV isn't available through the API.
* **Tip:** Each design is briefly opened in Fusion during export, so a first backup of a large project can take a while. Use **Stop after next export** in the palette to stop early. It takes effect at the next file that actually exports (up-to-date files are skipped past first); anything already exported is kept.
* **Tip:** Characters that are illegal in file names (`\ / : * ? " < > |`) are stripped from folder and file names automatically.

## Tech Stack

For the fellow coders and makers out there, here is how ProjectVault was built:

* **Language:** Python (Fusion API)
* **Interface:** Dockable HTML palette (HTML/CSS/JavaScript) with Fusion's native folder dialog
* **Local web server (optional):** The Search tab's "Open in browser" uses a Python standard-library HTTP server on 127.0.0.1 (see the security notes above).
* **Data Storage:** Exported files go to the local folder you choose. Palette position, theme and saved backup profiles are stored as small JSON files in the add-in folder. The search index (`catalog.json`), changelog stats (`design_stats.json`) and backup history (`backup_history.json`) live in a `!ProjectVault_Data` folder inside each backup destination, so every backup has its own and they move with it. The first time you use a destination its data folder is created from any data the add-in kept before; the old files in the add-in folder are left alone. Deleting a `!ProjectVault_Data` folder only resets Search and history for that backup, and a backup rebuilds it.

## Acknowledgements & Credits

* **Developer:** Ed Johnson ([Making With An EdJ](https://www.youtube.com/@makingwithanedj))
* **AI Assistance:** Developed with coding assistance from Anthropic's Claude (and, for the original script, Google's Gemini 3.1 Pro model).
* **Lucy (The Cavachon Puppy):**
***Chief Wellness Officer & Director of Mandatory Breaks***
    * Thank you for ensuring I maintained healthy circulation by interrupting my deep coding sessions with urgent requests for play.
* **License:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

---

## ❤️ Support the Maker (and Lucy!)

I develop these tools to improve my own workflows and love sharing them with the community. If you find ProjectVault useful and want to say thanks, feel free to **[buy Lucy a dog treat on Ko-fi](https://ko-fi.com/makingwithanedj)**!

***

*ProjectVault is an independent add-in and is not affiliated with or endorsed by Autodesk. Autodesk and Fusion are trademarks of Autodesk, Inc.*

***

*Happy Making!*
*— EdJ*
