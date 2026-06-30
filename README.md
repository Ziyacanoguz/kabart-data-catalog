# KabArt Data Catalog Web Application

This is the frontend user interface for the KabArt Data Catalog web application developed during my internship at KabArt. 

The application is built as a single-page HTML layout using modern JavaScript templates and Ionic CSS components. It integrates a 2.5MB dataset (`dgim.json`) defined according to the DGIWG standard, containing geographic feature definitions and attributes.

## Key Features

- **Double-Method Discovery**: 
  - **İsimle Ara (Real-Time Search)**: Filters over 500 features using a debouncing technique with a 300ms delay to prevent page performance bloat. Matches name and DFDD code.
  - **Katalog (Catalog Navigation)**: A two-level hierarchical navigation menu managed via the `currentCatalogNode` state.
- **Model Wizard System**: A two-step modal window wizard (`currentStep`):
  - **Step 1: Selection**: Selects a feature using either Search or Catalog. Validation checks that a feature is selected before moving to Step 2.
  - **Step 2: Attributes**: Displays attribute details, geometry types (Point, Curve, Surface) as special IDs (`geom_P`, `geom_C`, `geom_S`), and multiplicity counters.
- **Multiplicity Counter & Interaction**: Selecting an attribute checkbox enables its multiplicity counter (which defaults to 1). Checked states are handled by `toggleMultiplicity()`.
- **Sidebar Selection Panel**: Displays active user selections grouped by their parent categories (`_parentNode` and `_parentLeaf`), and provides a two-level deletion option.
- **Data Persistence**: Stores user selections in `localStorage` using the `kabart_selections_v3` key.
- **JSON Export**: Uses the Blob API inside `exportData()` to download the user choices as `kabart_secimler_v3.json`.
- **Help Documentation**: An "About / How to Use" modal accessible from the top-right menu to assist users step-by-step.

## Design System & Color Palette
The colors are assigned as CSS variables:
- **Main Color**: Dark navy blue (`#001529`)
- **Header & Navigation**: Brown (`#7f5539`)
- **Active Statuses**: Beige (`#fff7ed`)
- **Selected Features**: Gray (`#f0f2f5`)

## How to Use the Application

Here is the step-by-step workflow of how to interact with the application:

### Step 1: Open the Data Entry Wizard
- On the main page, click the **+Ekle** (Add) button located in the header of the left sidebar. This will pop open the **Veri Ekleme Sihirbazı** (Data Entry Wizard) modal.

### Step 2: Search or Browse for a Feature
In the first step of the wizard, choose how you want to find your geographic feature:
- **İsimle Ara (Search)**: Type any keyword or code (e.g. "Aerodrome") in the search input. The system will instantly filter results using a 300ms debounce.
- **Katalog (Catalog)**: Click through the folder categories. Click on a main category (Level 1) to drill down into its leaf features (Level 2). You can use the **← Kategorilere Dön** button to go back.
- Click on your desired feature to select it. Click **Devam Et** to proceed. *(Note: You cannot click next unless a feature is selected; progress is blocked by validation).*

### Step 3: Configure Attributes and Multiplicity
In the second step of the wizard:
- You will see the selected feature's name, definition, supported geometries (Point, Curve, Surface), and attribute list.
- Check the boxes of the attributes you wish to add.
- For each selected attribute or geometry, set the **Adet** (Multiplicity/Quantity) counter. The counter is disabled by default and becomes editable only when checked. Unchecking a box automatically disables it and resets the quantity to `1`.
- Click **✓ Kaydet** (Save) to finish and add it to your selections.

### Step 4: Manage Selections on the Dashboard
- Your selections will appear in the left **Sidebar** grouped by their parent categories.
- Click on any feature in the sidebar to display its full details and selected attributes on the right-hand **Detail View** panel.
- **Two-Level Deletion**:
  - Delete a specific geometry chip (like Point or Curve) by clicking the `x` button inside the chip.
  - Delete the entire feature and its selections by clicking the red **Sil** button next to it.

### Step 5: Export Data
- When you are done configuring, click the **💾** (Save/Export) icon next to the "+Ekle" button in the sidebar.
- This will automatically bundle your selections and trigger a download of `kabart_secimler_v3.json`.

## Setup & Running

1. **How to Run**: Simply open `index.html` in any web browser.
2. **Data Transformation**:
   - The master dataset is `dgim.json`.
   - To avoid local CORS issues when loading files directly in browser, run the python script to wrap the JSON in `dgim_data.js`:
     ```bash
     python convert.py
     ```
