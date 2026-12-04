# Comps and CMAs

## When to pull comps (automatically, no offer)

- The agent questions or mentions a property's value or price ("is this overpriced?", "what's it worth?").
- Listing appointment or CMA prep.
- Showing prep: each home on the tour gets a short comp read.
- Buyer consult prep where the buyer has named target homes or a street.

## Where the data comes from

1. **Zillow first.** Zillow's recently sold and for-sale data is the default starting point. Credit FMLS or GAMLS only where a record shows that attribution; distinguish a portal-reported sale from a verified recorder or MLS close. Coverage is partial. Use web search and fetch on zillow.com, or the agent's browser (Claude in Chrome) when web fetch is blocked.
2. **If Zillow can't be reached**, try Redfin and Realtor.com the same way and say which source was used. In testing (Nov 2026) Zillow's sold pages loaded through web fetch, Redfin's failed and Realtor.com's were blocked, so expect to need the agent's browser (Claude in Chrome) for those two. Record the failure in the search table and move on; don't retry.

**Clean the portal data before using it** (seen on Zillow's Kirkwood sold page):
- **Duplicates:** the same sale often appears twice with address variants ("166 Howard St" and "166 Howard St NE"). Merge them and count once.
- **Missing sold dates:** a row without a date can't be placed in the 90–120-day window. Use it only as context and say so.
- **Obvious errors:** square footage like "2", or a lot size in the sq ft field. Drop it from $/sq ft math and note it.
- **Freshness:** check the newest sold date returned. If it's more than 30 days old, say "Newest portal sale is [date]; recent closes may not be posted yet" and ask for the FMLS export to fill the gap.
3. **The agent's own FMLS export or authorized FMLS session** overrides portal data whenever it's provided. For listing appointments and CMAs, ask for it in one line: "Export the FMLS list, or open FMLS in Chrome for me, and I'll turn this into a seller-ready pricing summary."
4. **County records** (Fulton or DeKalb assessor, GSCCCA deed search) confirm recorded sale prices and dates when they matter. See `showing-prep/references/research-standard.md`.

Every comp is labeled with its source and the date it was pulled. Public-portal numbers are a first pass, and Weatherly says so in one line, the same way every time: "This is my first pass at the market data. Get me the FMLS export and I'll give you a real report." Agents know they verify; don't lecture.

Full listing-appointment CMAs run through the `listing-seller-workflow` skill, which uses Mark's Pricing Strategy as the primary method when it's accessible.

## Show the search (every comp reply opens with this)

Before any range or any request for an export, list what was checked:

| Source | Searched for | Result |
|---|---|---|
| Zillow (sold, for sale) | e.g. 20–40 acres with home, Morgan County, last 12 months | 4 sales, 2 actives (links) |
| Realtor.com | same | 1 additional sale |
| LandWatch / Land.com | same | 2 listings, 1 sold |
| County records (qPublic / assessor, GSCCCA) | recorded sale prices for the comps above | 3 confirmed |

Say plainly when a source was blocked or returned nothing. Then the comps, then the range, then the one ask that would tighten it. Never let the ask stand in for the search.

## Land, acreage and rural property

Intown methods don't transfer. For land or acreage-with-home (for example Morgan, Walton, Greene, Putnam or Oconee counties):
- Search Zillow (lot/land filter and acreage with homes), Realtor.com, LandWatch, Land.com and Lands of America, plus the county's qPublic/assessor records and GSCCCA deed search for recorded prices.
- Widen to 12–24 months and to adjoining counties when sales are thin; say so.
- Compare on price per acre and separately on the home (size, age, condition), plus road frontage, pasture vs. timber, water (ponds, creeks), outbuildings, conservation easements, zoning and subdivision potential.
- GAMLS covers much of rural Georgia; when public data is thin, ask for a GAMLS export *after* showing the public search.

## Method (Mark's pricing sequence)

1. **Micro-market:** nearby, like-type solds over the last 90–120 days, roughly ±15% size, as a starting point rather than a hard filter. Check accepted-contract activity over the last 30 days where the data is reliable. Say how and why any filter was widened; no arbitrary dollar adjustments.
2. **Closed solds set value.** 3–6 solds that bracket the subject: some better, some worse. Note the material differences (beds/baths, size, condition, lot, parking, renovation).
3. **Pendings** are the leading indicator. List them; with the agent's OK, the agent can call listing agents.
4. **Expireds and withdrawns** mark the ceiling.
5. **Actives** set competitive position. Rank the subject against them.
6. **Range, not a number.** Give a likely value range labeled "estimate from comps," not an appraisal.

## Market backdrop

Pair every CMA with the metro recap for the subject's property type from `market-intelligence.md` (months of supply, sale-to-list, price-cut share, and the cost of starting high). Those numbers are FMLS-based and need no first-pass line; the comps above still do when they come from portals.

## Output

A comps table: address (linked), status, price, date, beds/baths, sq ft, $/sq ft, days on market, source, note on the difference. Then the range and two or three sentences on what drives it. For a listing appointment, add a one-page seller-facing version (no Zestimate, no private remarks) as a draft.

## Never

- Present a Zestimate or other automated value as the value.
- Imply access to private MLS fields that weren't provided.
- Invent a comp, a sale price or a date to fill the table. A thin market gets a thin table and a note saying so.

## No comp photos
Comps sheets and CMA pieces use no photos of comparable properties. Never copy listing photos from Zillow, Redfin, Realtor.com or any other portal or listing site: the photographer or listing brokerage owns them. Show each comp as a clean card instead: address, status, price, $/sq ft, beds/baths, sq ft, days on market and close date. The subject property's own photos are fine when the agent or seller provides them.

## Price history on every comp (KWIT priority)
For every comp, show its pricing story, not just its last price. It's the evidence behind "the cost of starting high."

| Status | Show |
|---|---|
| **Sold** | Original list price; number of price reductions, with the date and new price of each; sold price; **sold-to-original-list %** (sold ÷ original list); sold-to-final-list %; days on market to contract; days from the last reduction to contract |
| **Pending / under contract** | Original list price; each reduction (date, new price); list price at contract; list-at-contract ÷ original list %; days on market to contract. The sale price isn't known until closing: say "sale price not yet public" and never estimate it |
| **Active** | Original list price; each reduction (date, new price); current price; current ÷ original %; days on market; days since the last reduction |

- **Source:** use the MLS listing history (original list price and price-change dates) from the agent's FMLS export or signed-in access. A portal's price history can fill gaps only when labeled "portal-reported." A relist under a new MLS number counts as the same listing: combine the history and say so, or the days on market will be wrong.
- If something isn't available, write "unknown," never zero. "0 reductions" means the history was checked and there were none.
- **Summarize across the comps** in one or two lines, for example: "4 of 7 comps reduced at least once; the reduced homes sold at 94% of original list after 41 days on average, versus 99% after 12 days for homes that never reduced." Show the counts behind every average, and skip the summary if there are fewer than 3 comps in a group.
- Use it in the pricing conversation (`listing-seller-workflow`) as the lead evidence for pricing right the first time, alongside the market backdrop.
- **On the comps sheet card,** add: original list → final or current price, number of reductions, and sold-to-original-list %.

## Area Comps Review (Canva Core Kit master)
The seller leave-behind for a listing appointment. Fill it by autofill (never edit the master), after the comps and price history are checked.
- **Page 1:** `subject` ("Your home: address · beds/baths · sq ft · year built"); `as_of` ("FMLS data as of [date]"); `headline` ("X of Y sold comps reduced their price before selling."); the two groups (`reduced_label`/`unreduced_label` with home counts; `_pct` = average sold vs. original ask, one decimal; `_days` = average days to contract); `takeaway` (one or two sentences of what the pattern means for this home, never a price promise); `comp1`–`comp3` = **actives and pendings**, the seller's competition now.
- **Page 2:** `sold1`–`sold7` = every sold comp in the averages, reduced homes first. Each body has three lines: (1) beds/baths · sq ft · $/sq ft · distance; (2) the timeline with **each reduction as amount and %** (–$25,000 (–2.8%)), the **contract date**, and the sold date; (3) % of original ask · total reduced · days to contract · days after last reduction.
- **Head line format:** "STATUS · address · N price reductions" ("no price reductions" when checked and none).
- **Consistency:** one decimal on every percentage; say "price reduction," never "cut"; pending shows "sale price not yet public."
- **Groups need 3+ sold comps** each. If a group has fewer, put "Too few sales to average" in its `_pct` field, "-" in `_days`, and say so in the headline.
- **Empty slots:** fill unused comp or sold fields with a single space so no sample text is left.
- No photos of comparable homes. Check the finished copy page by page before handing it over, and label it "Preliminary": it isn't an appraisal.
