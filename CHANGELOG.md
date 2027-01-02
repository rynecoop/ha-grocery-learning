# Changelog

## 0.39.1
- Added an optional Home Assistant automation blueprint for scheduled stable Local List Assist updates through HACS or Marketplace. Backups are enabled by default; automatic Home Assistant restart is opt-in. Import the blueprint from the README. Existing user data and manual updates are unchanged.

## 0.39.0
- Grocery lists suggest units locally as you type. Change the dropdown when adding or editing to remember your choice for that item across devices on the same list.
- Enter decimals or use half-pound and half-kilogram steps. Other units step by one. Existing entries retain their original counts. Different units stay on separate lines.
- Try “add three pounds of chicken breast to the grocery list” with Assist. Explicit measures override defaults for that entry.

## 0.38.0
- Remove items by voice. Say "remove milk from the grocery list", "take batteries off the shopping list", or "cross off eggs from my list" and the item is checked off, exactly as if you had ticked it in the app, so it can still be restored or cleared with the rest of your completed items. If you say "my list" without naming one, the grocery list is checked first and then your other lists; if you name a list, that list is checked on its own first; an exact match always wins, so "remove milk" won't check off "almond milk" when plain milk is on the list, and a loose match is only used when there is exactly one candidate, so nothing is removed on a guess.
- Voice phrases now update themselves. If you have already installed the voice phrases, upgrading rewrites them with the new remove commands; there is no need to click Install Voice Phrases again. If you never installed them, nothing is added.

## 0.37.0
- Show large quantity badges on every active item in List and Shopping Mode, with accent highlighting for multiples.
- Add list progress, remaining and completed counts, a Start shopping shortcut, stronger category headings, and larger checkboxes.
- Add direct quantity adjustment buttons in Shopping Mode using the existing local item update flow.

## 0.36.1
- Recipe photos now accept full-size phone originals up to 100 MB and automatically resize/compress them on your device before uploading. Detailed photos are reduced further when needed; no manual cropping or compression is required. Saved images remain at most 1200px and 256 KiB.
- Added a browser image-decoder fallback for phone photo compatibility, including HEIC/HEIF on browsers with native support, plus JPEG encoding fallback when WebP encoding is unavailable. Photo processing stays local and preserves orientation and aspect ratio.

## 0.36.0
- Recipe photos: import the primary image from a recipe link, or upload, replace and remove a photo in the meal editor. Photos appear in Meals and recipe details, stay local, and are included in JSON backups. Older backups still restore.
- Imported recipes retain their source link. A photo download failure preserves the recipe text and offers manual upload.
- Shopping Mode now shows who added each item beneath its name, including contributors to a merged item, without leaving the shopping screen.

## 0.35.13
- Quick Add suggestions and Frequent chips now fill in the item name and focus the quantity field instead of adding immediately. Confirm or change the quantity, then tap Add or press Enter. Quantities entered before choosing a suggestion are preserved.
- Added the same quantity control to Shopping Mode, and return focus to its add field after adding so the next item is ready to type.

## 0.35.12
- Added a persistent Home Assistant menu button on every app screen, including startup, connection errors, shopping, meals, planning, and dialogs. The button opens the main Home Assistant sidebar directly without using browser Back.
- Kept navigation reachable while scrolling, adjusted shopping and dialog layouts below the header, and added mobile, desktop, and keyboard navigation regression tests.

## 0.35.4
- Hardened the automatic recovery added in 0.35.3. Closed two timing gaps where a change could still get stuck in the "Couldn't save" banner even though the connection was already back — one where a save failed a split second after the connection was restored, and one where a second change made during an in-progress auto-resend was left behind — so recovery now re-sends reliably in both cases (still de-duplicated, so nothing is added twice). Also stopped the app from endlessly re-trying a change the server has actually rejected (for example, editing an item that someone else already removed): it now shows the error once and moves on instead of resending it on every update.

## 0.35.3
- Made the app recover on its own from a brief connection drop. After 0.35.2 moved saving onto Home Assistant's realtime connection, a save attempted in the split second while the app was reconnecting (for example, right after unlocking your phone or switching back to the app) could fail with a "Home Assistant connection not ready" error and sit in the "Couldn't save your last change" banner until you tapped Retry. Now the app waits a moment for the connection to come back before giving up, and any change that still couldn't go through is re-sent automatically the instant the connection returns — so those blips heal themselves without the error banner or a manual retry. (Re-sends are de-duplicated, so nothing gets added twice.)

## 0.35.2
- Fixed the outage where the app stopped saving for everyone — adds, removes, and edits failed with an authentication error while the list still displayed. The panel had been talking to Home Assistant over a channel that used a short-lived access token, and in long-running app sessions that token could go stale faster than it was refreshed, so writes were rejected. The panel now sends every read and write over Home Assistant's built-in realtime connection — the same always-authenticated channel it already used for live updates — which Home Assistant keeps signed in for you. That removes the stale-token failure entirely. No setup or re-login needed; just update.

## 0.35.1
- Fixed the grocery panel showing up blank/black on some devices after updating to 0.35.0. The panel's shared code file was being served from a stale browser cache that didn't match the updated panel, so it failed to load. The panel now loads all of its parts with the same version tag so an update always fetches a matching set. If you still see a blank panel, a hard refresh (or clearing the app's cache) will clear the old copy.

## 0.35.0
- Paste a whole list at once. Tap "📋 Paste a list" on the List tab (or just paste multiple lines into the Add box) and every line becomes its own item — each one auto-sorted into its category and merged with anything already on the list, exactly like typing them one by one. Bullets, numbers, and checkboxes (-, *, •, "1.", "[ ]") are cleaned off automatically, so pasting straight from a recipe or your notes app just works.

## 0.34.2
- Adding an item that's already on the list now reliably merges into the existing one (bumping its quantity) instead of creating a second copy. Matching ignores capitalization and plurals ("Toilet paper", "toilet papers", "TOILET PAPER" are the same item), and it no longer has to be in the same category to merge — so an item categorized slightly differently won't slip through as a duplicate anymore. (Items already duplicated on your list won't auto-combine — remove the extra one; new adds will merge.)

## 0.34.1
- Fixed the occasional "401 Unauthorized" where an add or remove silently didn't take. The panel was reusing an expired Home Assistant access token; it now refreshes the token before each request and, if a request is still rejected, refreshes and retries once — so those errors should be rare now.
- Added a safety net so a change is never silently lost: if a save can't reach Home Assistant (e.g. the connection drops), your change is kept and a "Couldn't save your last change — Retry" banner appears so you can send it again once you're back, instead of it just disappearing.

## 0.34.0
- Add a meal to a day right from the meal. Open a meal and tap "📅 Add to a day" — pick Today, Tomorrow, or any date — and it's planned onto that day without switching to the Plan tab first. You can add it to several days in a row, and it shows on the Plan tab as usual.

## 0.33.1
- Backups now include your meal categories and your per-person favorites. Previously a backup left these out, so restoring on a fresh install could bring meals back showing as uncategorized (and drop everyone's favorites). Restoring an older backup also migrates its meal categories the same way a normal update does.

## 0.33.0
- Meal categories are now a set you manage, and a meal can be in several at once. Instead of typing a category on each meal (easy to misspell), you set up your categories once — tap "Manage…" on the Meals tab to add ones that fit how you cook (e.g. Dinner, 30 min or less, One-pot, Sheet-pan). Then, when you create or edit a meal, you just check the ones that apply. The Meals tab has a chip for each category to filter by, and each meal shows all its category tags. Any single categories you set in 0.32.0 carry over automatically.

## 0.32.0
- Organize meals into categories. Give a meal a category when you create or edit it — pick from a built-in list (Dinner, Breakfast, Lunch, Dessert, Sides, Snack, Drink) or type your own. The Meals tab gets a row of category chips at the top: tap one to show just those meals (there's an "All" chip and an "Uncategorized" chip too). Each meal shows its category in the list and on its detail view. Works right alongside the search box.

## 0.31.2
- On the Plan tab, tap a meal's name to open it (jumps straight to the directions) instead of switching to the Meals tab to find it. The ✕ still removes it from the day.
- Renamed the meal's "Add to list" tab to "Ingredients" — it's where the ingredient checklist lives, and you still add the checked ones to your list from there.

## 0.31.1
- Meal notes now live right alongside the directions (on the "Directions & notes" tab) and are editable in place — just tap the notes box and type; it saves on its own, no need to open the editor first. Handy for notes that go with the steps, like a swap or a timing tweak. A 📝 marks meals that have notes.

## 0.31.0
- Meals now have a **Notes** field — jot down swaps, who likes it, serving ideas, or tweaks that worked. Notes show as their own tab on the meal, and meals with notes are flagged in the list.
- **Search your meals** — a search box at the top of the Meals tab filters by name or ingredient as you type.
- The **New Meal / From current list** buttons moved to the **top** of the Meals tab, so the meal list scrolls freely below them.
- Fixed the bottom tab bar covering the bottom of a meal's card (e.g. the "Add to list" button) — meal and other pop-up cards now sit above the tab bar.

## 0.30.2
- Fixed recipe import failing with "couldn't find recipe data" on essentially every site. The importer was only reading the first chunk of the page, so the recipe data — which sits further down on real recipe pages — got cut off before it could be read. It now reads the whole page, so importing from a recipe link works as intended.

## 0.30.1
- Recipe import now works on the many recipe sites that sit behind bot protection. It previously fetched pages with a bot-style identifier, which food blogs (Cloudflare/WAF) routinely block or answer with a challenge page, so the import found no recipe. It now fetches as an ordinary browser, so real recipe pages come through. Import errors are also clearer now — a blocked site, a share/shortened link, and an unreachable address each get their own guidance.

## 0.30.0
- Import a meal from a recipe link. In New Meal, paste a recipe URL and tap Import — your Home Assistant reads the page's structured recipe data and fills in the name, ingredients and directions for you to review and tweak before saving. It works with the major recipe sites that publish schema.org recipe data, and stays fully local: your HA fetches the page itself, nothing is sent to any cloud service.
- Favorite meals, per person. Each Home Assistant user can star the meals they love; favorites are personal to whoever is signed in, float to the top of the Meals list with a ★, and can be toggled from a meal's detail view.

## 0.29.3
- Restored the List tab's auto-scroll when you tap the "Add item" box, so the autocomplete suggestions land in view above the on-screen keyboard again. The 0.29.2 Shop-tab fix had removed this scroll for both tabs; now it's tab-aware — the List tab scrolls (its header isn't sticky) while the Shop tab still doesn't (so its field can't hide behind the sticky Shopping Mode header).

## 0.29.2
- Fixed the Shop tab scrolling away and hiding the "add something you forgot" box when you tapped it. The Quick Add field no longer force-scrolls itself on focus (which pushed it behind the sticky Shopping Mode header); the browser keeps the focused field in view on its own.

## 0.29.1
- Fixed the Quick Add autocomplete dropdown on the List tab being too narrow, which cut off longer item names (e.g. "Cantalini ...", "Sweet P..."). The dropdown now spans the full width of the add row like it does in Shopping Mode, so item names and their categories are fully visible.

## 0.29.0
- Shopping Mode improvements based on user feedback:
  - The "add something you forgot" box now has the same Quick Add autocomplete as the List tab, so it suggests items you've added before (with their category) as you type.
  - Category sections are now collapsible: each header shows its item count (e.g. "Meat (1)") and a chevron — tap it to fold that section away, so you can shrink categories you've already shopped and keep more of the list in view.
  - Rows are more compact so more items fit on screen at once, with less scrolling, while staying easy to tap.
- Fixed the autocomplete suggestion text being cut off (e.g. "Bo…") so item names and the "Add … as new item" row are readable, and the suggestions now scroll into view above the on-screen keyboard on mobile when you tap the add field.

## 0.28.2
- Fixed Quick Add autocomplete so the suggestions narrow as you type. Previously the dropdown only reflected the first letter and didn't refine as you typed more, so typing "apples" still showed everything starting with "a". It now filters on the full text with every keystroke.

## 0.28.1
- Fixed Quick Add autocomplete: suggestions now show their real category (e.g. Produce) in the dropdown instead of everything reading "Other", variants of the same item are merged and shown with one consistent capitalization (so "apples", "Apples", and "APPLES" collapse into a single "Apples"), and a stray quantity like "x 3" no longer leaks into a suggestion's name.
- You can now remove a Quick Add suggestion you don't want: long-press it (or right-click on desktop) to drop it from the dropdown.

## 0.28.0
- Type-ahead suggestions in Quick Add: as you type, a dropdown shows items you've added before — each with its category already resolved — so you can add a known item in one tap without retyping or re-categorizing. Suggestions are drawn from your frequent items, item history, and what's already on your lists, ranked by how often and how recently you add them. Use the arrow keys and Enter to pick one, or keep typing and choose "Add … as new item". This also cuts down on near-duplicates like "milk" vs "Milk" vs "whole milk".

## 0.27.0
- Turn categories on and off with checkboxes: List Settings, the Create List form, and App Settings → Default categories now show every standard category (Produce, Bakery, Seafood, Meat, Dairy, Frozen, Snacks, Beverages, Pantry, Household, Personal Care, Pharmacy) as a simple checklist. Uncheck the ones you don't want and their section disappears (any items in it move to Other); check them to bring them back. Renaming and reordering still work as before.

## 0.26.0
- Bigger default category set for new lists: new grocery lists now start with Seafood, Snacks, Beverages, and Personal Care in addition to the existing sections, so common items land in the right place instead of "Other" and a fresh list feels more complete. Existing lists are unchanged — this only affects newly created lists.
- Made the review-and-learn step clearer: when an item needs a category, the prompt now explains that picking one teaches the app so future adds of that item route there automatically (and what "Keep Other" does).

## 0.25.0
- Much easier navigation, especially on phones: there's now a bottom tab bar with List, Shop, Meals, and Plan, so every main screen is one tap away instead of being buried in the menu. Meals and the planner are now full screens rather than a pop-up you had to dig for. Multiple lists work exactly as before (the list chips still live on the List screen); the ⋯ menu now just holds settings, activity, and backup.

## 0.24.0
- The meal planner is now a dated calendar instead of a single rolling week. Each day is a real date, and you can move between weeks with the ‹ › arrows (with a "Today" jump). Nothing ever expires or clears on its own — past and future weeks stay exactly as you left them until you remove them. "Clear week" now only clears the week you are looking at, and today's date is highlighted.

## 0.23.0
- Added a weekly meal planner: open Meals and switch to "This Week" to assign your saved meals to Monday–Sunday. Add a single day's ingredients or the whole week's to your list in one go — the ingredients are combined and de-duplicated across meals, then shown in the same confirm checklist so you can uncheck what you already have. Includes "Clear week", and the plan is stored locally and included in backups.

## 0.22.0
- Meals now hold directions too, so a saved meal is a full recipe. Open a meal to get a tidy detail view with two tabs: "Add to list" (the ingredient checklist) and "Directions" — a numbered step list you can tap to check off as you cook. Add the directions when you create or edit a meal (one step per line). Tapping a meal opens it; Edit and Delete moved into that view.

## 0.21.0
- Added Backup & Restore (App Settings → Tools): export a single local JSON file with all your lists, saved meals, item history, and learned categories, and import it later to restore everything — handy for moving to a new Home Assistant install or keeping a safety copy. Import replaces your current data; run Repair Local Setup afterwards if you use voice.

## 0.20.0
- Meals: added "From current list" — turn whatever is on the active list into a saved meal in one step, so a list you build often becomes a reusable meal.
- Meals: you can now edit an ingredient right in the confirm checklist (tap the pencil) before adding it, so a quick tweak no longer means editing the whole meal.
- Frequent: long-press (or right-click) a Frequent chip to hide a suggestion you never want; it stays hidden even if it gets added again later.

## 0.19.1
- Hardened the header layout on very narrow phones: the action buttons (cart, add, menu, refresh) now wrap onto a second line instead of being clipped at the edge on small screens, and a long dashboard name wraps instead of pushing the buttons off-screen.

## 0.19.0
- Added saved Meals: define a meal once (a name plus its ingredients), then add it to your list with a tap. Choosing "Add to list" opens a confirm checklist so you can uncheck anything you already have or grew in the garden before adding the rest. Meals are stored locally and each ingredient is auto-categorized as it goes on the list. Find Meals in the menu (⋯).

## 0.18.0
- Added a "Frequent" quick-add row above the list: items you add often show up as one-tap chips so common staples go on the list without typing. Suggestions only appear once you've added an item a couple of times, they hide anything already on the current list, and the tally survives clearing completed items.

## 0.17.0
- Much better automatic categorizing: greatly expanded the built-in knowledge of common grocery items and made matching prefer the most specific match, so far fewer items land in "Other" and you rarely have to teach or fix a category. For example "tomato sauce" now goes to Pantry instead of Produce.

## 0.16.0
- Added Shopping Mode: a focused, phone-friendly screen for when you're at the store — tap the cart button to get only the unchecked items, grouped in your list's category (store) order, with big tap targets, a progress bar, and a quick add for things you forgot.

## 0.15.1
- Improved the look of dragging: the whole item row (or list chip) now floats under the cursor instead of a tiny grip, the item you are moving dims, and a highlighted line shows where it will drop.

## 0.15.0
- Added drag-and-drop reordering of items within a list: grab the handle on the left of an item and drop it where you want; the order is saved and syncs to other devices.
- Made live updates list-aware: a change on one list no longer refreshes panels that are viewing a different list, so open devices do less unnecessary work.

## 0.14.0
- Rebuilt the panel UI on Lit (Home Assistant's own framework): the app now follows your Home Assistant theme (light, dark, or custom) instead of always being dark.
- Item edits and quick-add no longer lose focus or your typing when another device makes a change, because the list updates in place instead of rebuilding.
- Added drag-and-drop reordering of list chips (the long-press / right-click controls still work too).
- Added an "Undo" prompt after completing an item.
- Added a WebSocket live-update channel so open panels are notified of changes by a direct push instead of polling a helper sensor; the sensor mechanism remains as an automatic fallback.
- Scoped live updates by revision so a device no longer reloads in response to its own change, and coalesced each action into a single update instead of several.
- Serialized all list changes behind a single lock so simultaneous edits from multiple devices can no longer lose each other's writes.
- Fixed the voice response that wrongly said an item was "already on the list" when it actually increased the quantity.
- Fixed the corrupted separator dot in item subtitles.
- Made the "Repair Local Setup" button actually re-provision lists, helpers, and dashboards instead of doing nothing.
- Removed a large amount of unused code and an unused unauthenticated web endpoint, and moved the fragile item/quantity/category logic into a dedicated, unit-tested module.
- Added a lint/parse check to CI to catch undefined-name and file-encoding regressions before release.

## 0.13.27
- Fixed Home Assistant panel adds failing after the per-user list update by allowing `list_id` through the `route_item` service schema.
- Restored quick-add item creation for the list the current user actually has open.

## 0.13.26
- Fixed a Home Assistant dashboard `name '_normalize_list_id' is not defined` error introduced by the per-user list-selection update.
- Inlined request list-id normalization in the dashboard view so the panel can load again after update.

## 0.13.25
- Hardened the Home Assistant dashboard against stale runtime handlers during update/reload so it no longer silently falls back into the stripped-down empty state.
- Rebound the runtime setup on config-entry setup so the dashboard/action handlers are refreshed after updates.
- Surfaced backend payload errors directly in the panel instead of hiding them behind an empty single-list shell.

## 0.13.24
- Stopped treating the active list as shared server state for the Home Assistant panel, so one user's list switch no longer redirects other users into the wrong list.
- Defaulted panel loads back to the Grocery List unless that browser already has its own locally remembered list selection.
- Sent explicit list ids with panel actions like add, edit, complete, restore, and clear completed so multiple users can work in different lists at the same time without cross contamination.

## 0.13.23
- Normalized voice-style item names so leading articles like `a` no longer get stored as part of the item summary.
- Merged simple singular and plural forms like `lemon` and `lemons` into the same line item without collapsing distinct phrases like `oat milk` and `milk`.
- Cleaned voice add responses so the spoken item name matches what lands on the list.

## 0.13.22
- Removed quantity text from the item subtitle so the metadata no longer conflicts with the visible quantity badge.
- Switched quantity tracking to the current line-item quantity instead of an ever-growing historical total.
- Added quantity editing to the inline item editor and preserved the correct quantity when completed items are restored.

## 0.13.21
- Added quantity support to the Home Assistant panel quick-add flow and item display.
- Merged duplicate item adds into a single line item while summing quantities instead of creating repeated rows.
- Preserved contributor attribution across merged adds so shared items show the people who requested them.

## 0.13.18
- Added near-real-time dashboard refresh across open Home Assistant devices by publishing a live revision signal from the integration and reloading the panel when that revision changes.
- Deferred live reload while dialogs or editors are open so active typing and edits are not interrupted.

## 0.13.17
- Tightened the category edit control in list settings by switching it to a compact pencil-style button.

## 0.13.16
- Added in-place category editing in list settings.
- Preserved existing item categories when a category is renamed instead of dropping those items into `other`.

## 0.13.15
- Kept advanced settings open during background updates instead of collapsing them.
- Cleaned up user-facing wording around local-first behavior and preserved original item metadata during review.

## 0.13.7
- Fixed the Quick Add fallback refresh path so newly added items render immediately even when the backend action returns a plain success response instead of an embedded dashboard payload.

## 0.13.6
- Fixed a panel rendering regression so newly added items appear immediately again after Quick Add, while keeping the manual refresh button available for cross-device sync checks.

## 0.13.5
- Added a manual refresh button in the native panel header so users can pull in newly added items or cross-device changes on demand without reloading the whole Home Assistant app.

## 0.13.4
- Added inline item editing in the native panel so active items can be renamed and recategorized in a single save action.
- Added completed-item name editing so users can correct or refine completed entries before clearing history.
- Preserved item metadata across renames by migrating the stored item-meta key, keeping the added-by/time/source subtitle intact after edits.

## 0.13.3
- Added render queuing in the native panel so active fields and inline editors stay open during background Home Assistant updates instead of collapsing mid-edit.

## 0.13.2
- Removed the legacy beta toggle and old HA todo/inbox options from the integration options flow so Local List Assist stays on the supported internal multi-list mode.
- Forced the runtime settings path to keep internal multi-list mode enabled even if stale clients or old options try to disable it.

## 0.13.1
- Fixed a recursion bug in the internal multi-list model normalization that could prevent the dashboard payload from building and stop the app from loading.

## 0.13.0
- Added template-driven category autofill in the create-list form and exposed built-in list templates from the backend.
- Added persistent list ordering with pin, move-left, and move-right controls for list chips.

## 0.12.9
- Added a single `save_active_list` backend action so active-list name, categories, aliases, and color save in one request.
- Added list templates for new lists: Flat, Grocery, To-do, Camping, and Travel.

## 0.12.8
- Added direct dashboard responses for switch list, create list, rename list, delete archived list, clear completed, and save settings so more actions update without an extra reload.
- Tightened the mobile presentation of completed and recent activity cards so long histories are easier to scan.

## 0.12.7
- Moved the Recent Activity toggle into Configure so it no longer takes space in the header.
- Added richer archive/restore action responses so the panel can swap to the updated dashboard state without a second reload.

## 0.12.6
- Removed the redundant list dropdown from the header and made the color-coded chips the single list switcher.
- Cleaned up the hero/header copy so the active list is clearer and the top of the app reads less cluttered.

## 0.12.5
- Cleaned up Configure by replacing the rename prompt with an inline active-list name field and moving low-frequency list controls into an advanced section.
- Kept active-list edits on a single save path so Configure feels less crowded and more stable on mobile.

## 0.12.4
- Added optimistic local panel updates for create list, rename list, and delete archived list so those actions no longer require a full panel reload.
- Expanded frontend helper tests to cover list creation, rename, and archived-list removal behavior.

## 0.12.3
- Extracted panel-side local state mutations into a dedicated frontend helper module and added regression tests for complete, recategorize, list switch, and label behavior.
- Added Node-based frontend helper validation to CI so the mobile/input stability fixes are covered alongside backend tests.

## 0.12.2
- Extracted archive, restore, and delete-archived-list mutations into a pure helper module and added regression tests around those flows.
- Tightened backend validation for archive lifecycle behavior so list-management changes are safer to refactor.

## 0.12.1
- Extracted voice list-name matching into a pure helper module and added regression tests for display-name, alias, and list-id matching.
- Tightened release validation around voice alias behavior so custom-list voice routing changes are easier to verify safely.

## 0.12.0
- Fixed archived-list persistence so archived lists reload with the same normalized structure as active lists.
- Added a lightweight unit test suite for learned-term and multilist storage normalization, and wired it into CI.

## 0.11.3
- Added local panel-state updates for simple item actions so complete, recategorize, and clear completed feel faster and less jumpy.

## 0.11.2
- Simplified the Configure UI into clearer sections for app settings, create list, active list, and archived lists.
- Moved noisy maintenance controls into an advanced area and reduced rerender interruptions while a field is active.

## 0.11.1
- Removed the generic undo banner from the panel and made list archive a real archive with restore/delete controls in Configure.
- Reduced rerender interruptions while a field is focused, which stabilizes controls like the list color picker.

## 0.11.0
- Added an in-app undo banner for recent destructive actions.
- Users can now undo the latest complete/restore, category change, clear completed, and archive list action directly from the panel.

## 0.10.6
- Fixed item category editors so they keep their open state and focus cleanly while you pick a new category, including after background rerenders.

## 0.10.5
- Fixed inline category editors so they stay open across rerenders and keep the selected category while you are changing an item.
- Opening an item now focuses the category selector directly instead of collapsing the editor during background UI updates.

## 0.10.4
- Fixed the quick-add input so it keeps local draft state and restores focus after rerenders, which keeps the mobile keyboard open while typing.

## 0.10.3
- Fixed Configure inputs so text fields keep their local draft while typing instead of losing focus on rerender.
- Simplified active-list editing by replacing multiple save buttons with a single `Save Active List` action.

## 0.10.2
- Added per-list voice aliases so users can define one or more spoken names for each list in Configure.
- Voice routing now matches against configured aliases before falling back to the default grocery list.

## 0.10.1
- Fixed direct Assist matching for possessive custom list names like `Ryne's list` by comparing multiple normalized voice-name variants instead of a single exact form.

## 0.10.0
- Broadened direct Assist phrase coverage for custom lists and hardened internal list-name normalization so spoken custom list targets resolve more reliably.
- Moved Recent Activity into its own in-app tab so the main shopping view stays focused on the current list.
- Added per-list color theming for internal lists, including a configurable active-list color in Configure.

## 0.9.0
- Added a one-click `Install Voice Phrases` flow in Configure that writes the bundled sentence pack into Home Assistant's `custom_sentences` folder and attempts a conversation reload.
- Exposed the same capability as `grocery_learning.install_voice_sentences` for scripted setup and future automation.
- Kept the new direct Assist intent path and the legacy bridge path together so users can migrate voice safely.

## 0.8.0
- Added a first-class `LocalListAssistAddItem` Assist intent handler so Local List Assist can accept direct internal voice adds without depending only on `todo` bridge events.
- Kept the legacy `todo`/shopping-list bridge path as a fallback so existing voice setups do not break during migration.
- Updated the repo docs to reflect the internal `grocery_learning.add_to_list` service and the current voice architecture.

## 0.7.2
- Added a mobile fallback header with a menu button so the panel is still navigable when Home Assistant mobile does not expose its usual chrome.
- Changed the main app header to show the active list name instead of repeating the app name, which keeps the top of the view focused on the current list.
- Tightened the mobile layout so the panel reads more like a native list view on narrow screens.

## 0.7.1
- Moved Recent Activity below Completed so it stays available without sitting in the primary shopping flow.
- Fixed category-editor interaction in the native panel by separating checkbox clicks from row clicks, which stopped item taps from collapsing the editor by toggling completion.
- Stopped category controls from bubbling row-click events so recategorizing feels stable on mobile and desktop.

## 0.7.0
- Replaced the sidebar iframe registration with a real Home Assistant custom panel backed by a module-loaded web component.
- Added an internal `add_to_list` service for future Assist/automation ingestion that does not depend on Home Assistant `todo` entities.
- Added a persistent Recent Activity feed and Debug Mode to improve traceability and troubleshooting.
- Kept duplicate-review, recategorize, complete/restore, clear-completed, and multi-list management inside the new panel.

## 0.6.0
- Added a first-class internal `add_to_list` service so future Assist/automation paths can add directly into Local List Assist storage without depending on Home Assistant `todo` entities.
- Added a persistent Recent Activity feed in the app showing item adds, completions, restores, category changes, list operations, and completed-list clearing.
- Added a persistent Debug Mode setting in Configure to surface richer routing/activity logging without changing end-user workflows.
- Improved active-list context in the UI and expanded the settings payload so the app can reflect categorized vs flat-list state more clearly.

## 0.5.30
- Fixed mobile sidebar `401 Unauthorized` for the embedded panel by making only the app shell endpoint public again.
- Dashboard and action endpoints remain authenticated, so data access still requires valid Home Assistant auth.
- Preserved the frontend token-resolution improvements for authenticated API calls after the shell loads.

## 0.5.29
- Fixed mobile `401 Unauthorized` issues caused by the embedded app shell relying on iframe-local auth state.
- The app view now requires Home Assistant auth, and the frontend resolves tokens from the parent/top HA app context as well as local storage.
- This preserves existing dashboard/action auth while making sidebar access work consistently across desktop and mobile clients.

## 0.5.28
- Internal routing now treats both `voice_assistant` and `automation` intake sources as voice-like for list targeting.
- Any intake call with unresolved target (including source-list based automations) now routes to default Grocery list, preventing active-list bleed into custom lists.
- Added fallback mapping from source-list entity for voice/automation intake before defaulting.

## 0.5.27
- Voice routing now prioritizes explicit list-name context and no longer trusts raw bridge entity target alone when list name is missing.
- Unresolved voice list targets route to Grocery by design to prevent accidental placement into active/custom lists.
- Expanded intake compatibility for additional payload variants and domains (`shopping_list.add_item`, `list`, and `name` item fields).

## 0.5.26
- Fixed a critical `route_item` schema mismatch by allowing `source_list_name`; this restores routing for voice events that include list-name fields.
- Standardized intercepted todo intake events to use `voice_assistant` source so they do not fall back through typed/active-list behavior.

## 0.5.25
- Forced unresolved voice adds in internal multi-list mode to default Grocery list (never active-list fallback).
- Improved spoken list-name matching for possessive variants like "`Ryne's list`".
- Expanded voice intake capture for parent-context voice calls and additional list-name field variants (`todo_list_name`).

## 0.5.24
- Fixed voice intake handling for `todo.add_item` calls that include list name fields but no explicit entity target.
- Added name-based voice routing inputs (`name` / `list_name`) so spoken target list names are preserved for internal routing.
- Hardened bridge-source removal and voice intake routing with exception handling to prevent Assist from returning generic errors.

## 0.5.23
- Fixed voice-target routing to resolve internal list by both source bridge entity and source list friendly name.
- Added safe voice fallback: unresolved voice targets now route to default Grocery list instead of the currently active list.
- Included `source_list_name` in voice intake events to make spoken list names (for custom lists) map reliably.

## 0.5.22
- Fixed long-term voice bridge reliability by storing and using the actual created bridge entity IDs per list instead of assuming static IDs.
- Added persisted `voice_alias_entities` tracking so all resolved alias bridge entities route back to the correct internal list.
- Improved bridge provisioning to recover existing `todo.*` lists by friendly name when creation returns a different entity ID.

## 0.5.21
- Added voice alias bridge entities (`todo.lla_alias_<list_id>`) to improve Assist matching for phrases like "`<name> list`".
- Voice routing now accepts both primary and alias bridge entities for each internal list.
- Internal list bridge provisioning now creates voice-friendly alias names automatically where needed.

## 0.5.20
- Updated internal-list voice bridges to use the actual list name as the bridge todo title for better Assist matching.
- Made bridge routing independent from `auto_route_inbox` so voice targeting of app-created lists continues to work even if inbox auto-route is disabled.
- Kept bridge ingestion behavior: route into internal list and remove bridge item after ingestion.

## 0.5.19
- Added per-list voice bridge provisioning (`todo.lla_<list_id>`) for internal multi-list mode so voice adds can target app-created lists reliably.
- Routed voice bridge adds into the matching internal list and auto-removed bridge list items after ingestion.
- Further cleaned settings by separating default grocery behavior from per-list category controls.

## 0.5.18
- Cleaned Configure UI in internal multi-list mode by hiding legacy inbox/auto-route/auto-provision controls.
- Added a single toggle: `Use default shopping/grocery categories for new grocery lists`.
- Kept default list as Grocery with grocery categories; non-grocery lists can stay flat with no review popup noise.
- Moved all list management controls behind `Configure` and kept the active list selector in the header for a cleaner primary workflow.

## 0.5.17
- Renamed app/sidebar branding to **Local List Assist** for multi-list fit.
- Moved list management controls (create/rename/archive/per-list categories) behind `Configure` to keep the main view clean.
- Added top-level active-list selector in the app header.
- Limited smart auto-sorting + review prompts to grocery-style lists; non-grocery/flat lists now keep items in-place without review popups.
- Kept default list as Grocery with grocery-category behavior.

## 0.5.16
- Added per-list category control for experimental multi-list mode, including support for empty category sets (flat list behavior).
- New lists no longer inherit grocery categories by default; they start uncategorized unless custom categories are provided.
- Added smart grocery-category defaulting only when list names look grocery/shopping-oriented.
- Added app controls to set/clear active-list categories and optional categories at list creation time.

## 0.5.15
- Added experimental multi-list management actions: create list, switch active list, rename list, and archive non-default lists.
- Added app UI controls (experimental mode only) for managing internal lists directly from the Grocery app shell.
- Extended dashboard payload with list catalog metadata so the app can render active-list context and switching controls.

## 0.5.14
- Added experimental internal multi-list storage model (`multilist`) persisted by the integration store to begin decoupling app data from Home Assistant `todo.*` entities.
- Added runtime/internal routing path for `route_item`, `apply_review`, and `confirm_duplicate` when `experimental_multilist` is enabled.
- Added internal dashboard/action execution for add, complete/restore, recategorize, and clear-completed flows when the experimental flag is enabled.
- Kept legacy `todo.*` behavior unchanged when `experimental_multilist` is disabled (default).

## 0.5.13
- Fixed app-side user attribution to prefer Home Assistant `display_name` everywhere (panel actor bootstrap, quick-add action fallback, and service-call metadata resolution), so typed entries show real names instead of `User`.
- Hardened subtitle metadata parsing by matching `GLMETA` markers anywhere in the stored description payload, restoring relative-time rendering even when newline formatting differs.
- Switched Grocery dashboard/action API views to authenticated mode so user context is consistently available for attribution and routing metadata.

## 0.5.12
- Intake-list call-service routes are now explicitly marked as `voice_assistant` source so routed voice items no longer show `Typed` metadata.
- Voice intake routing now keeps source-list entries (`remove_from_source=false`) so native voice duplicate confirmation behavior can still occur on repeated voice adds.
- Keeps interactive duplicate popup disabled for non-QuickAdd routes, preserving app-side no-popup behavior for voice/external flows.

## 0.5.11
- Implemented permanent interactive duplicate qualifier: pending duplicate UI can only be created by typed in-app Quick Add (`interactive_duplicate=true`).
- Added schema/action wiring for `interactive_duplicate` so voice/external routes explicitly opt out.
- Added dashboard-time cleanup of legacy/stale non-interactive pending duplicate state to prevent old popup cards from resurfacing.

## 0.5.10
- Added a strict duplicate-prompt qualifier: popup flow is only allowed for typed in-app Quick Add calls.
- All non-QuickAdd routes (voice/external intake with `source_list`/`remove_from_source`) now clear pending duplicate state and skip duplicate popup flow.
- Prevented stale duplicate-pending UI cards from carrying over into subsequent voice/external add events.

## 0.5.9
- Fixed duplicate-entry attribution overwrite by rendering duplicate rows from each todo item's own description instead of shared normalized-item metadata.
- Added actor metadata propagation to duplicate-confirm actions so manually confirmed duplicates retain the confirming user's display name.
- Extended duplicate confirmation service schema to accept actor identity fields used for attribution.

## 0.5.8
- Fixed regression where app actions (add, recategorize, complete, clear completed) could fail in panel context after auth hardening changes.
- Restored action endpoint compatibility while adding token-aware frontend API requests (`Authorization: Bearer <hassTokens.access_token>` + same-origin credentials) for reliable authenticated API behavior in the iframe app shell.

## 0.5.7
- Enforced authenticated action endpoint requests so Quick Add has stable Home Assistant user identity context.
- Added server-side user display-name resolution from user ID for both quick-add action handling and route metadata fallback, ensuring subtitles use actual display names (e.g., `Ryne`, `Maang`) instead of generic `User`.
- Broadened duplicate-bypass gating for external intake paths (`source_list`/`remove_from_source`) so duplicate confirmation popups remain limited to in-app text Quick Add behavior.

## 0.5.6
- Improved Quick Add user attribution by resolving current HA user from local `hassTokens` access token against `/api/auth/current_user` when standard unauthenticated panel context does not include `hass_user`.
- Added stale duplicate-state cleanup on non-prompt duplicate-allowed routes so previously pending duplicate prompts do not persist into later voice/external add flows.

## 0.5.5
- Fixed typed-user attribution by injecting current Home Assistant user identity into the app shell at render time and forwarding actor metadata on Quick Add requests.
- Improved metadata persistence fallback so unresolved typed adds no longer store `Unknown`; they store actor name or `User`.
- Added route-level guard to always bypass duplicate confirmation for `voice_assistant` source calls, ensuring voice-confirmed repeats do not trigger additional in-app duplicate prompts.

## 0.5.4
- Fixed remaining duplicate-confirmation overlap by forcing `allow_duplicate=true` for all external todo intake listener routes (prevents secondary in-app duplicate prompt loops after voice/external add flows).
- Added frontend current-user capture (`/api/auth/current_user`) and forwarded actor metadata for Quick Add, enabling user-name attribution when context user ID is unavailable.
- Reworked item subtitle rendering to use stored metadata at read time (`last_added_at`, `last_added_by_name`, `last_source`) so timestamps show relative age (`Just now`, `5 minutes ago`, `2 hours ago`, `3 days ago`) instead of static `just now`.
- Updated typed attribution fallback to `User` (instead of `Voice Assistant`) when user identity cannot be resolved.

## 0.5.3
- Fixed voice-flow duplicate handling when intake comes through inbox-like paths by basing duplicate bypass on detected event source (`voice_assistant`) instead of only list alias mismatch.
- Improved source detection priority for todo service events so contexts with both `parent_id` and `user_id` are treated as voice assistant calls.
- Fixed attribution fallback so typed items without resolvable user context no longer default to `Voice Assistant`; they now default to `User`.

## 0.5.2
- Fixed duplicate-prompt overlap for voice assistant list-alias intake flows (`shopping list` / `grocery list`).
- Voice alias adds now bypass integration duplicate confirmation UI (`allow_duplicate=true`) so voice-confirmed duplicates do not trigger a second in-app decision loop.
- Typed/in-app add flows still keep duplicate confirmation behavior.

## 0.5.1
- Simplified main list UX by moving setup/settings behind a dedicated `Configure` button instead of always rendering wizard controls in the active shopping view.
- Added first-run `Setup Needed` notice with quick open action, while keeping day-to-day list workflow clean.
- Fixed quick-add user attribution by forwarding the authenticated Home Assistant user ID from the app API request context into routing service calls.

## 0.5.0
- Added an in-app Setup Wizard / Settings panel directly in the Grocery app.
- Added in-app reconfiguration for categories and category order (order now driven by the categories field in wizard/settings).
- Added in-app inbox entity, auto-route, and auto-provision controls.
- Added one-tap `Repair/Provision` action to self-heal required Grocery lists/helpers without manual YAML/helper setup.
- Added built-in system health display (missing required lists + runtime readiness) in the app.
- Preserved custom wizard-complete state across native HA options updates.

## 0.4.9
- Expanded add-item intake routing to support voice-assistant adds from common list aliases (for example `shopping list` / `grocery list`), not just the configured inbox entity.
- Intake routing now removes items from the source alias list after routing so items appear in the Grocery app lists instead of being stranded in generic todo lists.
- Added context-aware source labeling for routed items (`voice_assistant`, `typed`, `automation`) based on service call context.

## 0.4.8
- Added a `Clear Completed` button in the app to purge completed grocery history in one tap.
- Simplified item UI by hiding category controls by default; click an item row to open category reassignment.
- Reworked item-row event handling to avoid inline JS reference bugs that could break recategorization for certain item IDs.
- Fixed review/duplicate fallback reads so helper states like `unknown`/`unavailable` are ignored instead of being treated as real item names.
- Hardened recategorize action responses with explicit backend errors (`item_not_found`, `missing_item_reference`, `item_summary_missing`) instead of false-success responses.

## 0.4.7
- Fixed custom app API view crash (`'GroceryLearningDashboardView' object has no attribute 'hass'`) by resolving Home Assistant runtime from `request.app["hass"]`.
- Restored dashboard load and add-action functionality for the sidebar app panel.

## 0.4.6
- Fixed custom app add-action reliability by lazily initializing integration runtime from API views when state is not ready.
- Added storage-load fallbacks so runtime still starts even if saved data is malformed or migration metadata is missing.
- Updated app-shell API handling to surface backend errors in the UI instead of silently failing actions.

## 0.4.5
- Renamed the Home Assistant sidebar panel title from `Grocery App` to `Grocery List`.
- Hardened `/api/grocery_learning/dashboard` to always return a safe JSON payload shape (including startup/not-ready states) so the custom app no longer fails with raw 500 responses.
- Added dashboard payload type/state guards to prevent malformed runtime state from breaking app load.

## 0.4.4
- Fixed custom app load reliability by hardening todo list reads in dashboard payload generation (graceful fallback instead of fatal 500).
- Updated integration-managed dashboards to be hidden from sidebar so users go directly to the `Grocery App` sidebar entry.
- Removed dependency on opening nested dashboard launch cards for normal use.

## 0.4.3
- Replaced nested dashboard iframe usage with a full-height Home Assistant sidebar panel (`/grocery-app`) for proper mobile scrolling and large-list usability.
- Hardened custom app API endpoints with exception handling to avoid opaque 500 responses and surface actionable errors.
- Grocery and Grocery Admin dashboards now provide clean launch buttons into the dedicated app panel.

## 0.4.2
- Fixed iframe app-shell `401 Unauthorized` issue by allowing embedded Grocery app endpoints to load inside Lovelace iframe cards.

## 0.4.1
- Added missing Home Assistant manifest dependency declaration for `http` required by the custom Grocery app API views.

## 0.4.0
- Introduced a self-contained custom Grocery web app served by the integration at `/api/grocery_learning/app` (no native todo-card dependency for core UX).
- Switched Grocery and Grocery Admin dashboards to embedded app-shell views.
- Added app API endpoints for dashboard data and actions (`add`, `recategorize`, `complete`, `undo`, review, duplicate resolution).
- Added robust one-list style grouped UI with top-of-screen attention queues for duplicates/review to prevent missed routing decisions.
- Added default `pharmacy` category and preserved completed-list move/restore workflow.

## 0.3.5
- Added new default `pharmacy` category with starter keywords.
- Added dedicated `Grocery Completed` list flow: checked items move out of active category cards into a completed card, and unchecking in completed restores the item to its original category.
- Improved self-contained event handling for `todo.update_item` so completion and restore behavior work without extra YAML automations.

## 0.3.4
- Replaced dashboard review/duplicate status display with integration-managed sensor entities so UI remains functional even if helper YAML/entities are removed.
- Added fallback review behavior: category action buttons now pull the next uncategorized item from `Other` when pending state is missing.
- Improved review/duplicate status synchronization for a more reliable self-contained flow.

## 0.3.3
- Made uncategorized review flow fully actionable in dashboards with direct category action buttons (no fragile input-select dependency).
- Added in-memory pending-review state so Review & Learn remains functional even if helper entities are temporarily unavailable.
- Tuned todo list cards to keep completed items visible for easy undo after accidental check-offs.

## 0.3.2
- Added item `description` metadata on all add paths so todo entries can show "added by/source" secondary text in compatible Home Assistant todo UIs.

## 0.3.1
- Added automatic helper provisioning (review, duplicate, and learned-term helpers) so the integration is self-contained without manual helper YAML setup.
- Fixed admin dashboard missing/unavailable controls by ensuring required helper entities are created during setup.

## 0.3.0
- Introduced a polished in-HA app shell layout for both Grocery and Grocery Admin dashboards.
- Added status tile grids, cleaner section structure, and an operations-center style admin view.
- Kept core app behavior helper-optional while preserving advanced duplicate/review controls when helper entities are present.

## 0.2.5
- Fixed inbox auto-route listener to detect `todo.add_item` entity targets from both `service_data` and top-level `target` payload shapes (restores reliable Quick Add routing and duplicate checks).
- Improved Grocery Admin dashboard to show out-of-box operational cards (overview + list status) even when optional helper entities are not configured.

## 0.2.4
- Removed helper-dependent Quick Add mode from auto dashboard; Quick Add now always uses inbox `todo-list` create flow.
- Made duplicate/review dashboard cards render only when required helper entities exist, preventing missing-helper UI/runtime issues.

## 0.2.3
- Fixed Home Assistant options flow initialization (`TypeError: GroceryLearningOptionsFlow() takes no arguments`) by restoring a compatible constructor signature.

## 0.2.2
- Fixed Home Assistant options flow crash (`AttributeError: property 'config_entry' has no setter`) by removing manual assignment in `GroceryLearningOptionsFlow`.

## 0.2.1
- Fixed startup crash (`NotImplementedError` in Home Assistant storage loader) by keeping storage schema version at `1` while using backward-compatible data handling.

## 0.2.0
- Added item-level metadata tracking for routing decisions (`added by`, `added when`, `source`) persisted in integration storage.
- Added duplicate context helpers and dashboard UI cards that show existing item context before confirming duplicate adds.
- Added new `grocery_learning.confirm_duplicate` service with `add`/`skip` decisions.
- Improved inbox auto-route context propagation so typed entries retain user attribution.

## 0.1.9
- Moved in-repo branding assets from `branding/` to `brands/` for HACS brand validation compatibility.
- Normalized `brands/icon.png` and `brands/logo.png` to `256x256`.
- Added `custom_components/grocery_learning/brand/icon.png` and `logo.png` for HACS action brand-path validation.
- Updated documentation links to reference `brands/README.md`.

## 0.1.7
- Restored duplicate-prevention flow in `route_item` with pending confirmation support.
- Added `allow_duplicate` service option for explicit duplicate adds.
- Improved inbox/quick-add source item removal reliability with normalized matching + short retries.
- Updated auto-generated Quick Add dashboard card to helper-based input/button layout to avoid empty-state text.

## 0.1.6
- Improved keyword routing to handle common plural forms, fixing basics like `bananas` and `grapes`.
- Added branding starter assets and docs in `branding/` for Home Assistant brands submission.
- Updated docs with icon/branding publication notes.

## 0.1.5
- Rebranded user-facing integration name to `Local Grocery Assistant`.
- Updated manifest/HACS/config-flow labels and docs to use the new name.
- Kept integration domain (`grocery_learning`) and service names unchanged for backwards compatibility.

## 0.1.4
- Added auto-dashboard generation for `Grocery` and `Grocery Admin` storage dashboards.
- Dashboard category cards are now generated from configured categories and preserve user-entered order.
- Changing categories in integration options now updates routing order and dashboard card order on reload.
- Added setup/options toggle to enable or disable integration-managed dashboards.

## 0.1.3
- Added category customization in setup/options flow (comma/newline input, normalized slugs).
- Added auto-provision option and runtime provisioning of missing `local_todo` grocery lists:
  - inbox list
  - one list per selected category
  - `other` list
- Refactored routing/learning to use runtime categories from config entry instead of fixed constants.
- Updated services to accept custom categories (text selectors).
- Added options-update reload listener so changes apply cleanly.
- Updated docs for no-YAML install path via Devices & Services.

## 0.1.2
- Expanded README positioning to clearly document Alexa Shopping List replacement use case.
- Clarified local-first voice assistant migration goal and advantages over Alexa list behavior.

## 0.1.1
- Added setup wizard fields in config flow:
  - auto-route inbox toggle
  - inbox entity selection
  - optional notify service
- Added integration-managed inbox routing listener (reduces required YAML automations).
- Added optional notification dispatch from integration when review is needed.
- Improved config-flow labels/translations for beginner setup clarity.

## 0.1.0
- Initial custom integration scaffold (`grocery_learning`).
- Added persistent learned-term storage.
- Added services:
  - `grocery_learning.learn_term`
  - `grocery_learning.forget_term`
  - `grocery_learning.sync_helpers`
  - `grocery_learning.route_item`
  - `grocery_learning.apply_review`
- Added shareable dashboard examples:
  - `examples/dashboards/lovelace.grocery.json`
  - `examples/dashboards/lovelace.grocery_admin.json`
- Added example YAML snippets for helpers, automations, and scripts.

