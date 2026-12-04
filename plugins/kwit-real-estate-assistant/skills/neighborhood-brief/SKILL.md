---
name: neighborhood-brief
description: Produces the KWIT Neighborhood Brief, a fixed-format, fair-housing-safe summary of an Atlanta-area neighborhood or area, so every agent gets the same sections, metrics, anchors and sources every time. Use when the agent asks about a neighborhood or area ("tell me about Kirkwood", "what's Grant Park like", "compare Ormewood and EAV", "neighborhood slides for my buyer", "what should I tell my client about this area"), or when another workflow needs neighborhood content (buyer consult slides, listing copy, relocation).
---

# KWIT Neighborhood Brief

Follow the `kwit-assistant` operating rules. This is KWIT standard #5 (`kwit-assistant/references/kwit-standards.md`). The point is consistency: same sections, same order, same metrics, same anchors, same sources, every time, for every agent.

## 1. Check the library first

Look in the Weatherly Library's `KWIT Neighborhood Library` folder (`kwit-assistant/references/weatherly-library.md`), then the agent's own Drive, for `[Neighborhood] - Brief: [YYYY-MM]` (a Google Doc). If a brief is under 90 days old, reuse it: refresh only the Market section if it's over 30 days old, and say "From the library, [month]; market numbers refreshed today." If none exists or it's older than 90 days, build a new one and save it there. Reuse is what keeps answers consistent.

## 2. Build it from the template

Use `references/brief-template.md` exactly: every section, in order, with "Not found" where data is missing (never drop a section). Fixed definitions:

- **Boundaries:** the City of Atlanta's official neighborhood boundary (or the city/county equivalent outside Atlanta) and NPU. Name the jurisdiction(s); City of Atlanta crosses Fulton and DeKalb.
- **Market:** trailing 12 months, single-family and condo/townhome as separate rows: median sold price, median $/sq ft, number of sales, median days on market, list-to-sale ratio, current actives. Sources per `kwit-assistant/references/comps.md`; label portal data.
- **Commute anchors (always these five):** Georgia State University (Downtown), Buckhead Village, Georgia Tech (Midtown), Emory University (Druid Hills), Hartsfield-Jackson domestic terminal. Weekday 8am drive time from the neighborhood's center, plus nearest MARTA rail station and distance, and BeltLine access distance. Add the client's own commute only when the agent gives it.
- **Everyday:** nearest full-service grocery, named parks/greenspace, and the main dining/retail node, each with distance. Named places and distances only.
- **Housing stock:** dominant home types, typical era built, typical lot size, historic or conservation district status.
- **Costs and rules:** tax jurisdictions and the current millage source, special districts, HOA prevalence, FEMA flood zone presence, zoning notes affecting buyers (ADUs, historic review).
- **Change underway:** public, documented projects only (city, BeltLine, GDOT, rezonings) with links.
- **Schools, crime and demographics:** never summarized, ranked or characterized. Always the same three links, every time: the school district's attendance-zone locator and GOSA (Georgia school data), the police department's public crime data, and Census QuickFacts / data.census.gov.

## 3. Language rules (fair housing, and consistency)

- Describe places, features, distances and data. Never people.
- Banned words for areas: safe, unsafe, family-friendly, good/bad neighborhood, up-and-coming, transitional, desirable, exclusive, quiet, diverse, young, established, good schools, "the right kind of," any word about who lives there.
- No rankings or "best for" judgments. When comparing areas, use the template's comparison table, same rows for every area, and let the numbers speak.
- No adjectives that the data doesn't support. "Walkable" only with a cited Walk Score; "close to" only with a distance.

## The agent's Neighborhood Guide (client-ready, grows as they go)
Each agent keeps one Canva design, "[Agent name] - Neighborhood Guide": one page per neighborhood, in the KWIT layout, ready to send a client.
1. **After every new or refreshed brief,** fill the Neighborhood Spotlight master (Core Kit; design ID in `kwit-assistant/references/source-links.md`) with the brief's client-version content: `neighborhood`, `as_of` ("Market data · Nov 2026"), the four stat tiles `median_price` ("$485,000"), `days_on_market` ("18"), `price_per_sqft` ("$312"), `months_supply` ("2.4"), `about` (2–3 sentences about the place: housing, parks, food, Beltline/MARTA, known events), `drive_times` (five lines, one per anchor: "Georgia State (Downtown) · 14 min", Buckhead Village, Georgia Tech (Midtown), Emory (Druid Hills), Hartsfield-Jackson Airport; weekday 8am), `sources` (sources plus the GOSA schools line), and the agent's name, contact and photo from their profile. One hero photo (`photo_main`): a street, park or landmark in the neighborhood from the agent's own photos; if they have none, leave the placeholder and tell them to swap it. If a stat isn't available, write "n/a" rather than guessing.
2. **Add it to their guide:** if the guide exists, append the new page (Canva merge, insert pages at the end). If the neighborhood already has a page, add the new one and remove the old page only with the agent's OK. If there's no guide yet, the first filled page becomes the guide: rename it "[Agent name] - Neighborhood Guide".
3. **Before anything goes to a client:** the fair housing pass (no "safe", "family-friendly", "up-and-coming", no demographics, schools only as the official link) and every number sourced and dated. Pages older than 90 days get refreshed first.
4. **Sharing:** the agent can send the whole guide or just the pages for that client, as a PDF export or a Canva view link. Weatherly exports the pages they pick; the agent sends it.
5. **No Canva connected:** build the same page as a Google Doc in their Drive and export it to PDF.

## Relocation guide (on request)
For buyers moving from out of market: an Atlanta overview (population, airport, major employers, all sourced), then a comparison table of 5–7 neighborhood briefs from the library using the template's rows (no "vibe" column, no rankings), getting around, cost of living with sources, things to do, and a move-in checklist (utilities, homestead exemption deadline, vehicle registration, pet rules). Schools stay as the official links. Fair housing pass before it goes to the client.

## 4. Deliver

Agent version: the full brief, one screen, sources and as-of date at the bottom. Client version (on request or for slides): same sections minus internal notes, run through the fair housing pass. Save the brief to the agent's own Drive, in a `KWIT Neighborhood Library` folder, as a Google Doc (the shared library is view-only), then add the client page to their Neighborhood Guide (below) (never a .md or other file type, so every brief opens the same way), named exactly `[Neighborhood] - Brief: [YYYY-MM]`, and say where in one line. Market numbers from public portals carry the first-pass line from `comps.md`.
