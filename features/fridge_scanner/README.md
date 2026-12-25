# Fridge scanner

Take a photo of your fridge or cupboard. A vision model lists what is in it, you
confirm the list, and the meal planner builds a day of meals around it that still
hits your macro targets and only needs a short shopping list for what is missing.

**Problem it solves:** food waste and cost. Use what you already own before buying more.

## Flow

1. `POST /fridge-scanner/scan` takes an image and returns detected items.
2. The user edits the list (remove wrong items, add missed ones, set quantities).
3. `POST /fridge-scanner/plan` takes the confirmed items plus macro targets and returns a meal plan.
4. A "Try a sample fridge" button runs the same flow on a bundled demo image, so a
   reviewer can see the full result in one click without uploading anything.

## Files

| File | Job |
| --- | --- |
| `routes.py` | Blueprint and endpoints |
| `vision.py` | Provider-agnostic image-to-items interface, so the AI provider can be swapped in one place |
| `ingredients.py` | Cleans and merges detected names (plurals, synonyms, duplicates) |
| `planner.py` | Builds the meal plan from confirmed items and macro targets |
| `schemas.py` | Data classes shared by the other files |
| `templates/fridge_scanner.html` | Upload, review and results page |
| `static/fridge_scanner.js` | Preview, upload, editable item list |
| `tests/` | Unit tests |

## Decisions to make

- Which vision provider to use first (see `vision.py`).
- Image handling: resize client side, never store the photo, process in memory only.
- Limits: max file size, accepted types, tighter rate limit than the rest of the site.
