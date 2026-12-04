---
name: marketing-materials
description: Makes KWIT agents' marketing pieces (just listed, coming soon, open house, under contract, price update, market update and neighborhood posts; flyers, postcards, buyer and listing presentations) from KW Canva brand templates or from scratch in Claude Design, with the data and fair housing checks done first. Use when the agent says "make me a flyer / post / postcard", "just listed graphic", "open house post", "market update for Instagram", "neighborhood spotlight", "update my listing presentation", or asks for anything visual for marketing.
---

# Marketing materials

Follow the `kwit-assistant` operating rules. Weatherly makes the piece; the agent decides whether it's used. Nothing is posted, printed, sent or published without the agent's say.

## Packets (merge in Canva)
Build these by autofilling each piece, then merging the agent's copies into one design (merge, insert pages); never merge into a master.
- **Listing appointment packet:** Seller Guide pages 1–3 → Area Comps Review (2 pages) → Seller Guide pages 4–8 → Neighborhood Spotlight page for the home's neighborhood. Title: "[Seller last name] - Listing Packet: [date]."
- **Buyer consult packet:** Buyer Guide (8 pages) → one Neighborhood Spotlight page per neighborhood the buyer named (from their Neighborhood Guide if it exists). Title: "[Buyer last name] - Buyer Packet: [date]."
- **The agent's own buyer presentation (no client yet):** when they say "start my buyer presentation," "make me a buyer presentation" or similar with no buyer named, build it once as their reusable base: the Buyer Guide with `agent_line` and `agent_line_close` filled from their profile (ask for name, phone and email only if missing), `client_name` set to "Prepared for you", then one Neighborhood Spotlight page for each of the two or three neighborhoods they work most (ask which, or use their profile's areas), from the KWIT Neighborhood Brief with current data. Title: "[Agent name] - Buyer Presentation (my base)". Save its link in their profile. For each new buyer, copy this base, fill `client_name`, and add or swap neighborhood pages for that buyer's areas. Connect Canva first if it isn't connected; without Canva, give them the filled text and the Canva steps.
Check every page of the merged copy for leftover sample text before handing it over.

## 1. Pick the tool

**KWIT Core Kit first.** The kit lives in the Canva folder "KWIT Core Kit" (shared with agents). Each master carries the KWIT logo, the office line and labeled autofill fields. Never edit a master: autofill it by design ID, which creates the agent's own new copy, then hand that copy over to edit freely.

Design IDs for every master are in `kwit-assistant/references/source-links.md`.

| Piece | Autofill fields |
|---|---|
| Just Listed flyer (letter) | headline, address, beds_baths_sqft, price, description, agent_name, agent_contact, photo_main, photo_2, photo_3, photo_4, agent_photo |
| Just Listed Instagram post | address, price, home_details, agent_contact, photo_main |
| Coming Soon flyer (letter) | address, details_line, features, agent_name, agent_contact, photo_main, agent_photo |
| Open House Instagram post (2 pages) | address, price, date_time, beds_baths_sqft, photo_main, photo_2, photo_3, photo_4 |
| Under Contract Instagram post | address, photo_main |
| Price Update flyer (letter) | price_change, old_price, new_price, address, beds_baths_sqft, description, agent_name, agent_contact, photo_main, photo_2, photo_3, photo_4, agent_photo |
| Neighborhood Spotlight page (letter; one page of the agent's Neighborhood Guide) | neighborhood, as_of, median_price, days_on_market, price_per_sqft, months_supply, about, drive_times, sources, agent_name, agent_contact, photo_main, agent_photo |
| Market Update Instagram post | area_and_month, stat_1…stat_4, stat_1_label…stat_4_label, source_line |
| Area Comps Review (letter, 2 pages; seller leave-behind) | p1: subject, as_of, headline, reduced_label, reduced_pct, reduced_days, unreduced_label, unreduced_pct, unreduced_days, takeaway, comp1–3_head/_body (actives and pendings), sources, agent_name, agent_contact, agent_photo · p2: sold1–7_head/_body, sold_sources, agent_line. Rules in `kwit-assistant/references/comps.md` (Area Comps Review). Ignore other fields the dataset lists; they are leftovers |
| **Intown Journal Buyer Guide (8 pages; the default buyer piece)** | client_name ("Prepared for"), agent_line and agent_line_close ("Agent Name · (404) 555-0000 · email"). Pages 2–7 are fixed copy; don't edit them |
| **Intown Journal Seller Guide (8 pages; the default seller piece)** | client_name, agent_line, agent_line_close. Pages 2–7 are fixed copy |
| Buyer Presentation (37 pages; long version, only when the agent asks) | cover: client_name, agent_name, agent_contact, agent_photo, photo_cover; inside pages are edited by the agent |
| Listing Presentation (23 pages; long version, only when the agent asks) | cover: client_name, agent_name, agent_email, agent_phone, agent_website, agent_photo, photo_cover; inside pages edited by the agent. Before handing over a copy, flag these pages for the agent to fix or delete: p14 (Austin "Barton Hills" sample text that describes who lives there, a fair housing problem: replace it with the KWIT Neighborhood Brief or delete the page); p15 ("Shoot for the moon" pricing contradicts KWIT's cost-of-starting-high guidance; delete that option); p18 ("10–15 day inspection period" isn't Georgia's due diligence period; say it's set in the contract); p20 (net sheet has no Georgia line items: transfer tax, attorney/closing fees, prorated taxes, HOA); plus any "[Insert…]" placeholders and dated NAR stats |

**Listing photos (photographer delivery):** the agent says where the photos are ("they're in my Downloads," "in my Dropbox," the photographer's link). Then:
1. **On the agent's computer** (Claude desktop app linked): ask once for access to that folder, unzip the delivery in place, and look at the photos.
2. **In the cloud:** a connected Google Drive or Dropbox file is read through the connector; a photographer's public link to individual images is imported straight into Canva. A link that only downloads a zip: "Download it and tell me where it landed and I'll take it from there."
3. **Pick the shots:** front exterior for photo_main, then kitchen, main living space and primary bedroom or best outdoor space for photo_2–4. Skip twilight duplicates, detail shots and anything blurry. Say which files were picked in one line so the agent can swap.
4. **Upload to Canva** (from the agent's computer through a Canva upload link, or by public URL), then autofill with those asset IDs.
Never edit, retouch or virtually stage a listing photo; MLS rules require disclosure of altered photos.

Fill every text field it has data for; for any field without data, put a bracketed placeholder ([PHONE]) rather than leaving the sample text. Photo fields need Canva asset IDs: the agent uploads listing photos to Canva first ("Upload the listing photos to Canva and I'll drop them in"). Sample photos left in a copy get flagged for replacement. If no kit master fits, fall back to a KW brand template (search brand templates) and edit text by element.

**Claude Design** when no template fits (neighborhood spotlight, buyer guide, custom one-off): use the KWIT design system if one is installed; otherwise KW red #B40101 (from the KWIT logo), black and white, clean sans type, and say it's off-template.

## 2. Check the content before designing

- **Facts:** listing facts only from the listing or the agent; neighborhood content from the KWIT Neighborhood Brief (`neighborhood-brief`).
- **Market numbers:** KWIT Monthly Market Intelligence figures (FMLS-based) are publishable with their citation. Public-portal figures are a first pass. On anything public, either use FMLS numbers or put the first-pass line to the agent before designing: "These are first-pass numbers from Redfin. Get me the FMLS export and I'll put real ones on it." Never publish a figure the brief flags as unreliable.
- **Fair housing pass** on every word (`kwit-assistant/references/guardrails.md`): features and data, never people; no "safe," "family-friendly," "desirable" and the rest.
- **Required lines:** Equal Housing Opportunity where the piece carries advertising; the template's office disclaimer stays.
- **Photos:** use the listing's photos or the agent's own. A template's stock photo gets flagged for replacement; never imply a stock photo is the property or the neighborhood.

## 3. Make it

- **From the Core Kit:** autofill the master by design ID; show the new copy's preview and link. **From any other template:** create a design from it, open it, and replace text by element. Remove any element there's no data for (trend arrows, "up from last month") rather than leaving placeholders. Show the preview, fix what's off (contrast, wrapping, sizes), and save only when the agent says so.
- **In Claude Design:** one artboard per format (Instagram 1080×1350, story 1080×1920, flyer letter). Source line and agent footer on every piece; [AGENT NAME]/[PHONE] placeholders if not known.

## 4. Deliver

Link the piece, say in one line what came from where, and list anything the agent must swap (photo, logo, a first-pass number). "Saved in your Canva" or "draft, not saved" exactly as it is.
