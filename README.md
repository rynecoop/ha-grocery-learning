# Local List Assist

Local List Assist is a Home Assistant custom integration that gives you a local-first list app with clean list management, category-based organization, a phone-friendly Shopping Mode, frequent-item shortcuts, saved meals, duplicate handling, review-and-learn routing, and voice-friendly add and remove flows.

![Local List Assist main list](docs/screenshots/main-list.png)

## What It Is
- 100% Home Assistant hosted
- local-first by design
- built for household lists, errands, grocery runs, projects, camping, travel, and similar list workflows
- no cloud sync service outside Home Assistant

## Highlights
- dedicated sidebar app: `Local List Assist`
- **phone-first bottom tab bar**: `List` · `Shop` · `Meals` · `Plan`, each one tap away
- **Shopping Mode**: a focused, big-tap-target screen for when you are at the store
- **Quick Add autocomplete**: type-ahead suggestions of items you've added before, each with its category already resolved
- **Frequent quick-add**: choose a staple, confirm its quantity, and add
- **saved Meals**: define a meal once (ingredients + directions), add it with a confirm checklist, and cook from the numbered steps
- **meal planner (dated calendar)**: assign meals to real dates, page between weeks, and add a day's or the whole week's ingredients at once — nothing ever auto-clears
- **smarter automatic categories** so far fewer items land in `Other`, with a checkbox list to turn categories on or off
- quick add with per-user attribution where Home Assistant provides user context
- multiple local lists with color theming
- category sections with per-list category order (your store walk order)
- in-place category editing in `List Settings`
- drag-and-drop reordering of items and lists
- duplicate decision flow: `Add anyway` or `Skip`
- review-and-learn flow for uncategorized items
- completed section with restore and clear support
- backup & restore: export/import all your data as a local JSON file
- follows your Home Assistant theme (light, dark, or custom)
- `App Settings` and `List Settings` inside the app
- `Activity` moved under `App Settings -> Tools`
- automatic provisioning/repair for required helpers and todo lists
- near-real-time refresh across open Home Assistant devices using Home Assistant's own state updates

## Key Features

### Shopping Mode
Tap the **Shop** tab in the bottom bar to switch into Shopping Mode: a stripped-down, phone-first view that shows only the unchecked items, grouped in your list's category (store) order, with large tap targets, a progress bar, and a quick add for anything you forgot. Check items off as you move through the store; tap `Done` or the `List` tab to return to the full list.

![Shopping Mode](docs/screenshots/shopping-mode.png)

### Quick Add Autocomplete
As you type in Quick Add, a dropdown suggests items you've added before — each with its category already resolved — so you can choose a known item without retyping or re-categorizing. Selecting a suggestion fills in its name and focuses the quantity field; confirm or change the quantity, then tap Add or press Enter. This works on both the List and Shop tabs. Suggestions are drawn from your frequent items, item history, and what's already on your lists, ranked by how often and how recently you add them; use the arrow keys and Enter to pick one before confirming the quantity, or keep typing and choose "Add … as new item". It also cuts down on near-duplicates like "milk" vs "Milk" vs "whole milk".

![Quick Add autocomplete](docs/screenshots/autocomplete.png)

### Frequent Quick-Add
The `FREQUENT` row above the list shows the staples you add most often as shortcut chips. Tap a chip to fill in the item name and focus the quantity field, then confirm or change the quantity and tap Add or press Enter. Common items need no retyping, and any quantity entered before choosing a chip is preserved. Suggestions appear once you have added an item a couple of times, hide anything already on the current list, and the tally survives clearing completed items.

### Saved Meals
Open `Meals` from the menu (⋯) to define a meal once — a name, its ingredients (one per line), and optionally its directions (one step per line). Tapping a meal opens a detail view with two tabs: **Add to list**, a pre-checked ingredient checklist so you just uncheck anything you already have (or grew in the garden) and add the rest; and **Directions**, a numbered step list you can tap to check off as you cook. Each ingredient is auto-categorized as it goes on the list, and meals are stored locally like everything else.

![Saved Meals detail — Add to list tab](docs/screenshots/meals.png)
![Saved Meals detail — Directions cook mode](docs/screenshots/meal-directions.png)

### Recipe Photos

Import a recipe link to capture its primary photo when available, or choose a full-size
phone photo while creating or editing a meal. Originals up to 100 MB are resized
and compressed automatically on your device before upload; no manual editing is
needed. JPEG, PNG and WebP work across supported browsers; HEIC/HEIF photos use
your browser’s native decoder where available. Replace or remove
photos in the same editor. Photos appear in Meals and recipe details; imported
meals also retain a link to the source recipe. An unavailable photo never blocks
recipe import.

Photos are resized to at most 1200 pixels and stored locally in Home Assistant.
They are served through authenticated requests, survive restarts, and are included
in JSON backups. Older backups remain supported. Photos increase backup file size;
Home Assistant or reverse-proxy request limits may limit very large restores.

### Meal Planner
In `Meals`, switch to the **This Week** tab for a dated calendar. Each day is a real date (today is highlighted), and you can page between weeks with the ‹ › arrows — nothing ever expires or clears on its own, so past and future weeks stay exactly as you left them. Assign your saved meals to days, then add a single day's ingredients or the whole shown week's to your list in one go — they're combined and de-duplicated across meals and shown in the same confirm checklist, so you just uncheck what you already have. The plan is stored locally and included in backups.

![Meal planner dated calendar](docs/screenshots/meal-planner.png)

### Smarter Automatic Categories
Items are sorted into category sections automatically using an expanded built-in knowledge of common grocery items, with matching that prefers the most specific match (for example `tomato sauce` routes to `Pantry`, not `Produce`). New lists start with a full default set — Produce, Bakery, Seafood, Meat, Dairy, Frozen, Snacks, Beverages, Pantry, Household, Personal Care, and Pharmacy — so common items land in the right place instead of `Other`. When something still lands in `Other`, the review-and-learn flow lets you teach the correct category once and it sticks.

### Backup & Restore
From `App Settings -> Tools`, `Export backup` downloads a single JSON file with all your lists, saved meals, item history, and learned categories; `Import backup` restores it. Handy for moving to a new Home Assistant install or keeping a safety copy. Import replaces your current data, so run `Repair Local Setup` afterwards if you use voice.

### Theme-Aware UI
The panel follows your Home Assistant theme, so it looks at home in light, dark, or a custom theme.

![Dark theme](docs/screenshots/main-list-dark.png)

## Install
### HACS
1. Install `Local List Assist` from HACS.
2. Restart Home Assistant.
3. Go to `Settings -> Devices & Services`.
4. Add `Local List Assist`.
5. Open `Local List Assist` from the sidebar.

### Optional automatic software updates

Use the free automation blueprint if you install Local List Assist through HACS or
Home Assistant Marketplace. Installing the integration does **not** enable auto-updates.

[![Import the Local List Assist automatic update blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Frynecoop%2Fha-grocery-learning%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flocal_list_assist_auto_update.yaml)

1. Configure automatic backups in **Settings → System → Backups** (include the Home Assistant configuration, and keep a recoverable copy). Make a portable Local List Assist backup before opting in.
2. Import the blueprint above, then create an automation from it.
3. Select the **Local List Assist** update entity (not Home Assistant Core or another integration).
4. Choose the daily maintenance time (default 03:00 local time). Backup before install defaults to on.
5. Leave automatic restart off for manual restart, or explicitly enable it for unattended updates. Save the automation.

The automation installs only an available, numbered stable release from this
repository (not beta/RC builds or branch commits), using the update entity and
the exact offered tag. Keep pre-release updates disabled in HACS/Marketplace;
a beta offered as the latest candidate is skipped, not replaced with another
version. Updates may take time to appear in HACS/Marketplace. It never
updates Home Assistant Core or other repositories. If the backup or install
action fails, the sequence stops; check the automation trace and retry after
resolving the problem. No restart is performed unless the selected entity
reports the expected installed version. The installed integration may still
need a Home Assistant restart before the new code is active.

Automatic restarts briefly interrupt the entire Home Assistant instance;
if you use both project blueprints or other update/backup automations, keep
their maintenance times far enough apart to avoid overlapping work. Leave
auto-updates disabled if you prefer to review every release note or have
critical automations that must not be interrupted. Disable the automation at
any time under **Settings → Automations & scenes**. Manual installs are not
supported by this blueprint. Imported blueprints are local copies; re-import
from the same link to receive changes to the blueprint itself.

### Manual
1. Copy `custom_components/grocery_learning` into your Home Assistant `custom_components` directory.
2. Restart Home Assistant.
3. Add the integration from `Settings -> Devices & Services`.

## Quick Start
1. Open `Local List Assist` from the sidebar.
2. Create your first list with the `+` button.
3. Add a few items with Quick Add.
4. Open `App Settings` and click `Install Voice Phrases` if you want to add and remove items by voice.
5. Open `List Settings` on the active list to edit categories, color, and voice aliases.
6. If an item lands in `Other`, use the review actions once to teach the category.

## Current UI Model
- **bottom tab bar**: switch between `List`, `Shop` (Shopping Mode), `Meals`, and `Plan` (the meal-plan calendar) — every main screen is one tap away
- `+` button (List screen): create a new list
- active list chip: open `List Settings`
- long-press on touch or right-click on desktop: reorder lists
- `⋯` menu: `App Settings`, `List Settings`, and `Activity`
- `App Settings`: sync/repair/tools/links/backup

## Live Updates
- changes made on one Home Assistant device propagate to other open Local List Assist panels almost immediately
- panels subscribe to a WebSocket push channel and refresh when the integration reports a change; if that subscription is unavailable the panel automatically falls back to Home Assistant's normal pushed state updates
- a device ignores the update triggered by its own change, so only the other panels refresh
- active editing is protected: the panel waits to reload until dialogs/editors close

## Screenshots
| Main list | Mobile | Shopping Mode |
| --- | --- | --- |
| [![Main list](docs/screenshots/main-list.png)](docs/screenshots/main-list.png) | [![Mobile view](docs/screenshots/mobile-view.png)](docs/screenshots/mobile-view.png) | [![Shopping Mode](docs/screenshots/shopping-mode.png)](docs/screenshots/shopping-mode.png) |

More captures live in [docs/screenshots](docs/screenshots).

## Documentation
- Setup guide: [docs/setup.md](docs/setup.md)
- Usage guide: [docs/usage.md](docs/usage.md)
- Voice guide: [docs/voice.md](docs/voice.md)
- Troubleshooting: [docs/troubleshooting.md](docs/troubleshooting.md)
- FAQ: [docs/faq.md](docs/faq.md)
- Regression checklist: [docs/regression-checklist.md](docs/regression-checklist.md)
- Media capture checklist: [docs/media-capture-checklist.md](docs/media-capture-checklist.md)

## Service APIs
- `grocery_learning.route_item`
- `grocery_learning.add_to_list`
- `grocery_learning.install_voice_sentences`
- `grocery_learning.apply_review`
- `grocery_learning.confirm_duplicate`
- `grocery_learning.learn_term`
- `grocery_learning.forget_term`
- `grocery_learning.sync_helpers`

## Compatibility Note
- display name is `Local List Assist`
- domain and service namespace remain `grocery_learning` for compatibility

## Development
- Pure, Home-Assistant-independent logic lives in small modules (`item_logic.py`, `matching.py`, `multilist_ops.py`, `list_templates.py`, `storage.py`, `frontend/state-helpers.js`) so it can be unit tested without a Home Assistant instance.
- Run the Python tests: `python -m unittest discover -s tests -p "test_*.py"`
- Run the frontend helper tests: `node --experimental-default-type=module --test tests/test_state_helpers.mjs`
- Lint/parse gate (matches CI): `ruff check custom_components/` and `python -m compileall custom_components`
- CI (`.github/workflows/validate.yml`) runs the tests, the lint/parse gate, a byte-order-mark check, HACS validation, and hassfest.

## Support
- Issues: [https://github.com/rynecoop/ha-grocery-learning/issues](https://github.com/rynecoop/ha-grocery-learning/issues)
- Changelog: [CHANGELOG.md](CHANGELOG.md)

