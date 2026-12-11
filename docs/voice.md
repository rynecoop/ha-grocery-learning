# Voice Guide

## Supported Voice Intake
- common list-name phrases like `shopping list` and `grocery list` can still be routed into Local List Assist
- the integration also exposes a direct internal add path:
  - `grocery_learning.add_to_list`
- a first-class Assist intent handler is registered as:
  - `LocalListAssistAddItem`

## Supported Voice Removal
- a second Assist intent handler checks an item off a list:
  - `LocalListAssistRemoveItem`
- removing by voice marks the item completed, the same as ticking it in the app; restore it or clear it from the completed section as usual
- say `my list` or `the list` without naming one (`remove milk from my list`) and the grocery list is searched first, then your other lists
- name a list (`remove batteries from the Ryne list`) and that list is searched on its own first
- the phrase needs a list in it: a bare `remove milk` is not recognised
- an exact match always wins (`remove milk` leaves `almond milk` alone when plain `milk` is listed)
- with no exact match, a loose match is used only when exactly one item fits; if `milk` could mean `almond milk` or `oat milk`, nothing is removed

## Recommended Setup
- best compatibility: keep the legacy bridge behavior available as a fallback
- best long-term path: route Assist directly into `LocalListAssistAddItem` or `grocery_learning.add_to_list`
- easiest setup path in the app:
  - `App Settings -> Install Voice Phrases`

## Recommended Phrases
- `Add milk to shopping list`
- `Add eggs to grocery list`
- `Add ibuprofen to shopping list`
- `Add batteries to Ryne list`
- `Add paper towels to test`
- `Remove milk from the grocery list`
- `Take batteries off the shopping list`
- `Cross off eggs from my grocery list`

## Verification Checklist
1. speak an add command
2. open `Local List Assist`
3. confirm the item appears in the expected category or in `Other`
4. confirm the item is not stranded in a generic todo list

## If Voice Items Do Not Route
1. open `App Settings`
2. click `Install Voice Phrases`
3. run `Repair Local Setup` if required helpers/lists are missing
4. restart Home Assistant if Assist still has stale sentence data
5. retest the voice add
6. if you use custom Assist sentences, confirm they target `LocalListAssistAddItem` or `grocery_learning.add_to_list`

## If Voice Removal Says It Can't Find The Item
1. check the item is still on the list and not already completed
2. say the item the way it appears on the list, or name the list (`remove batteries from the Ryne list`); a short phrase that fits more than one item removes nothing
3. if the phrase is not recognised at all, click `Install Voice Phrases` once so the remove phrases are written, then retry

## Notes
- installed voice phrases are refreshed automatically when an upgrade changes them
- voice behavior stays fully inside Home Assistant
- list aliases and internal list naming still matter for accurate routing in multi-list mode
