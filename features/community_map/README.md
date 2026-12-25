# Community free food map

A map where people tag places giving out free food, and anyone nearby can see what
is available and when.

**Problem it solves:** food that is shared locally (community fridges, food bank
sessions, community meals, surplus giveaways) is hard to find, so people who need
it miss it.

## Flow

1. Visitor opens the map and allows location, or types a postcode.
2. The map shows active listings within a chosen radius.
3. Anyone can add a listing: place, what is offered, when, optional notes.
4. Listings expire automatically after their end time. Anyone can report one.

## Files

| File | Job |
| --- | --- |
| `routes.py` | Blueprint and JSON endpoints |
| `schema.sql` | Postgres table for listings and reports |
| `geo.py` | Distance and bounding-box helpers (plain lat/lng, no PostGIS needed) |
| `moderation.py` | Validation, report threshold, expiry rules |
| `templates/community_map.html` | Map page |
| `static/community_map.js` | Leaflet map, search, add-listing form |
| `tests/` | Unit tests |

## Decisions to make

- **Privacy:** listings are for public places only. No home addresses. The form says so and rejects obvious ones.
- **Abuse:** no accounts, so use a tight rate limit, a hidden honeypot field, hide a listing after a few reports, and review new listings before they show widely.
- **Map tiles:** OpenStreetMap with Leaflet. Check the tile usage policy before launch.
- **Postcode lookup:** postcodes.io is free for UK postcodes.
- **Cold start:** an empty map looks dead, so seed it with real, public food bank and community fridge locations (for example from the Give Food API) with attribution.
