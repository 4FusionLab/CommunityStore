# Ornament Buddy
**Rapidly configure and export personalized ornaments.**

<img src="OrnamentBuddyAppIcon.png" alt="Ornament Buddy Icon" style="width:33%; height:auto;">

## Introduction: The "Why" and "What"
Let's be honest: manually editing a sketch to change a name, then hunting through the timeline to suppress and unsuppress different background patterns for every single ornament order is a tedious nightmare. I built this tool because I wanted to spend less time clicking through menus and more time printing.

**Ornament Buddy** is a dedicated Palette for Fusion 360 that acts as a "remote control" for your design. It links directly to specific sketches and timeline groups, allowing you to configure unique ornaments in seconds.

* **Instant Text Updates:** Update the name and font height without ever entering the Sketch environment.
* **One-Click Styling:** Switch between different background patterns (Timeline Groups) instantly.
* **Batch Exporting:** Auto-generates filenames and exports to STL, 3MF, and STEP simultaneously.

## Installation

### Manual Installation Options

Ornament Buddy requires a quick manual installation. You can choose to install it in Fusion's default directory or a custom folder of your choice.

#### Option 1: Install in the Default Fusion Directory
1. **Download:** Download the source code as a ZIP file and extract the `OrnamentBuddy-main` folder. Rename the folder to `OrnamentBuddy` (remove the `-main` suffix) — Fusion requires the folder name to match the add-in name exactly, so it won't run correctly if you skip this step.
   Download the zip file using the green `Code` button above or simply click this link: [OrnamentBuddy Main Branch](https://github.com/edjohnson100/OrnamentBuddy/archive/refs/heads/main.zip)
   *(Alternatively, grab the `OrnamentBuddy-vX.Y.Z.zip` asset from the [latest Release](https://github.com/edjohnson100/OrnamentBuddy/releases/latest) — its folder is already named `OrnamentBuddy`, so you can skip the rename step.)*
2. **Move the Folder:** Move the entire `OrnamentBuddy` folder into your native Fusion Add-Ins directory:
   * **Windows:** `%appdata%\Autodesk\Autodesk Fusion 360\API\AddIns`
     * *Note: This path is hidden by default in Windows. Copy and paste the entire path above into the File Explorer address bar to navigate there directly, bypassing the need to toggle hidden files/folders on.*
   * **Mac:** `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns`
     * *Note: `~/Library` is hidden by default on macOS as well. In Finder, press `Cmd+Shift+G` (Go to Folder), paste the path above, and press Enter to navigate there directly. (Unverified on an actual Mac as of this writing — please confirm and adjust this note if it's not accurate.)*
3. **Open Fusion:** Press `Shift + S` to open the **Scripts and Add-Ins** dialog.
4. **Run the Add-in:** Make sure the **Add-Ins** filter checkbox is checked. You should see **OrnamentBuddy** in the list of add-ins. You may want to check the **Run on Startup** option so it automatically runs when Fusion starts. Click the **Run** icon to execute the add-in.

#### Option 2: Install in a Custom Directory
1. **Download:** Download the source code as a ZIP file and extract the `OrnamentBuddy-main` folder. Rename the folder to `OrnamentBuddy` (remove the `-main` suffix) — Fusion requires the folder name to match the add-in name exactly, so it won't run correctly if you skip this step.
   Download the zip file using the green `Code` button above or simply click this link: [OrnamentBuddy Main Branch](https://github.com/edjohnson100/OrnamentBuddy/archive/refs/heads/main.zip)
   *(Alternatively, grab the `OrnamentBuddy-vX.Y.Z.zip` asset from the [latest Release](https://github.com/edjohnson100/OrnamentBuddy/releases/latest) — its folder is already named `OrnamentBuddy`, so you can skip the rename step.)*
2. **Organize:** Create a dedicated folder on your computer for your Fusion tools (e.g., `Documents\Fusion_Tools`) and move the `OrnamentBuddy` folder inside it.
3. **Open Fusion:** Press `Shift + S` to open the **Scripts and Add-Ins** dialog.
4. **Add the Add-in:** Click the grey **"+"** icon next to the search box at the top of the dialog and select **Script or add-in from device**.
5. **Locate:** Navigate to your custom folder, select the `OrnamentBuddy` folder, and click **Select Folder**.
6. **Run the Add-in:** Make sure the **Add-Ins** filter checkbox is checked. You should see **OrnamentBuddy** in the list of add-ins. You may want to check the **Run on Startup** option so it automatically runs when Fusion starts. Click the **Run** icon to execute the add-in.

### Verify Installation
Once installed, **Ornament Buddy** should be available in Fusion.

1.  Open Fusion.
2.  Look for the **Ornament Buddy** icon in the **Solid > Modify** panel.
3.  If you don't see it, repeat step 4 of whichever installation option you used above.

<details>
<summary>Legacy installer (original v1.0 release only)</summary>

The original `v1.0` release shipped as a compiled Windows/Mac installer instead of a manual ZIP install. That installer build is retired as of `1.2.0` — new installs and updates should use the Manual Installation steps above. If you specifically need the old installer, it's attached to the [`v1.0` release](https://github.com/edjohnson100/OrnamentBuddy/releases/tag/v1.0).

</details>

## Using Ornament Buddy

### Preparing Your File
For the add-in to work, your Fusion design needs two specific things:
1.  A sketch named **`nameText`** containing the text you want to change.
2.  Timeline Groups named starting with **`BG_`** (e.g., `BG_Snowflake`, `BG_Stars`) containing the bodies/features for that specific style.

### The Palette Interface
Click the **Ornament Buddy** button in the Modify panel to open the palette. The palette is split into two tabs:

**Design tab** — everything you need for a single ornament:
* **Name (Text):** Type a name here to instantly update the `nameText` sketch.
* **Font Height:** Adjusts the size of the text (in mm).
* **Style List:** Shows all timeline groups that start with `BG_`. Clicking one will unsuppress that group and suppress all others.
* **Export:** Select your output folder and file formats (STL, 3MF, STEP). The filename is auto-generated based on the Name and Style you selected.
* **Live Preview:** Toggle at the top of the tab — when on, edits push to your Fusion design immediately; turn it off to make several changes before syncing.

**Themes tab** — customize how the palette itself looks:
* Switch between Light, Dark, and Sepia from the dropdown in the header.
* Open **Theme Manager** to adjust font family/size, import or export a full `style.css` theme bundle or a single `.theme.json`, remove a custom theme, or factory-reset back to the built-in three.

## Tech Stack

For the fellow coders and makers out there, here is how Ornament Buddy was built:

* **Language:** Python (Fusion 360 API)
* **Interface:** HTML/CSS/JavaScript (Palette based)
* **Data Handling:** JSON for communicating between the Python backend and the JavaScript frontend.

## Acknowledgements & Credits

* **Developer:** Ed Johnson ([Making With An EdJ](https://www.youtube.com/@makingwithanedj))
* **AI Assistance:** Developed with coding assistance from Google's Gemini.
* **Lucy (The Cavachon Puppy):**
    ***Chief Wellness Officer & Director of Mandatory Breaks***
    * Thank you for ensuring I maintained healthy circulation by interrupting my deep coding sessions with urgent requests for play.
* **License:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License.

***

*Happy Making!*  
*— EdJ*
