---
name: showing-prep
description: Prepares a KWIT agent for a day of showings with a buyer. It researches each home first (sourced listing facts, listing history kept separate from recorded sales, county parcel and tax records), then compares the homes, writes walkthrough questions, builds a bookable route, drafts showing requests and a buyer-ready itinerary, and offers comps. Use when the agent says "my client wants to see these homes", "set up showings", "help me get ready for showings Saturday", "plan a tour", sends addresses or listing links to tour, or asks for a demo of showing prep.
---

# Showing prep

Follow the operating rules in the `kwit-assistant` skill. Before researching, read `references/research-standard.md` (evidence rules and Atlanta sources) and `references/output-template.md` (packet format). Comps use the pricing method in the `kwit-assistant` skill's `references/kwit-playbook.md`.

**Order: research first, logistics second, nothing sent or booked without approval.**

## Trigger → first reply

> "Give me the addresses or listing links and your buyer's window Saturday, Jordan, and I'll research each home (listing facts and history, recorded sales, county tax records), pull comps on each, compare them and write your walkthrough questions. Then I'll plan the route and draft the showing requests for your OK."

Check calendar, email and the agent's profile first for the buyer, the day, links already sent and the buyer's stated must-haves. If browsing is unavailable, deliver an explicitly unresearched shell and say: "Give me the listing links or an FMLS export and I'll fill it in." Start research even if the date or window is missing. Ask only for what blocks a real itinerary. Resolve a relative day ("Saturday") to an explicit date in America/New_York and show it for confirmation.

## 1. Research each home (per the research standard)

- **Identify it exactly:** address, unit, county and parcel. The City of Atlanta crosses counties, so verify jurisdiction.
- **Read actual pages,** not search snippets. Record source URL, source type and time checked for every fact.
- **Listing facts:** price, beds, baths, size with its measurement basis, year built (as claimed), lot, type, parking, HOA dues and what they include, status, portal-reported days on market.
- **Listing history** (price changes, relists, expireds and withdrawals), **kept separate from recorded transfers.** A price cut or relist is not a sale. A nominal or family/entity transfer is not market evidence.
- **County parcel and tax:** tax year, assessed vs. appraised value vs. actual bill. Note that the buyer's future bill may differ (exemptions, reassessment). Don't expose owner names in the packet.
- **Reconcile conflicts** side by side (e.g., listing square footage vs. county record). "Unknown" is a valid finding; never fill gaps with guesses.
- If a link fails, try another public listing for that address, then the county record. Continue with the other homes and mark what's unverified.
- Label sources `official` / `listing` / `portal` / `user`. MLS data only from the agent's export or authorized access, and labeled as such.

## 2. Compare and prepare to walk it

- **Side-by-side comparison** of only these homes: price, size basis, layout, upkeep, ongoing costs, parking, outdoor space, constraints, open questions. No "best" ranking without the buyer's priorities. Not a CMA.
- **Walkthrough questions** for each home, drawn from its specific uncertainties and the buyer's must-haves (roof records, windows, HVAC ages, sewer line, drainage, crawlspace for a professional, additions and permits, condo documents and assessments). These are questions, not diagnosed defects. Separate what can be seen on site from what's for an inspector, lender, association or closing attorney.
- **Questions for each listing agent:** interest or offers so far, seller timing, what the seller values.

## 3. Logistics (draft, then approval)

- Build the route around what can actually be booked: fixed-time homes anchor the route; flag homes needing advance notice. Distinguish **listed as active** from **available to show**.
- Visit length 20–30 minutes per home. Label drive and parking buffers as estimates with their basis, or "travel time not yet verified." Don't claim a fastest route without route evidence.
- **Paperwork check:** the buyer brokerage agreement must be signed before touring. Flag it if it's not on file.
- **Appointment status is always one of:** `not requested` → `requested` → `confirmed`. "Confirmed" only once a matching confirmation is actually seen. Agent approval, sent request and seller confirmation are separate facts.
- ShowingTime (if browser access works): prepare requests, show the agent exactly what will be sent, **submit only after approval.** Otherwise, give the requests ready to enter. If a home won't fit, propose an alternative slot rather than substituting a home.

## 4. Deliver

- **Agent packet** in the format of `references/output-template.md`: at a glance → one brief per home → comparison → tentative itinerary → next actions → evidence ledger.
- Optional formatted report: write `research.json` matching `examples/synthetic-tour.json` (replace all sample data; `mode` = `research`), then run `python3 "<this skill's directory>/scripts/build_packet.py" research.json "<agent's working folder>/showing-prep-<date>.html"`. The builder takes 1–8 homes, uses no network, escapes content, refuses to overwrite and rejects unsourced facts or unproven confirmations. It renders evidence; it doesn't fact-check it. The agent can print the HTML to PDF. Without Python, deliver the same packet in Markdown.
- **Buyer version** (on request or once confirmed): confirmed stops, meeting point, what to bring and a short text ready to send. No access codes, lockbox info, owner details, private remarks or negotiation notes. Ask before sending.

## 5. Follow-through (if asked)

- Check outstanding confirmations where there's access: "Two confirmed, one pending; backup slot ready at 1:30."
- **At the showing:** the agent can snap a photo of a water heater, HVAC or panel label (with the listing agent's permission) and Weatherly estimates its age and efficiency from the serial and model number, in plain English for the buyer.
- After the tour: a feedback capture per home (liked, deal-breakers, rank) and a draft follow-up to the buyer.

## Comps (automatic)

Pull a short comp read for every home on the tour without being asked, following `kwit-assistant/references/comps.md`: Zillow first (MLS attribution only where shown; Zestimate is never evidence), 2–3 nearby closed sales or status signals per home, bracket solds, note pendings, expireds as ceiling, rank against actives, list every comp with date and source, and give a value **range** labeled as an estimate, not an appraisal; if evidence is thin, show the comparison without a confident range. A full CMA goes through `listing-seller-workflow`. The agent's own FMLS export overrides portal data when provided. Never imply access to private MLS fields that weren't provided.

## Demo mode

If the agent asks to see an example or try it safely, use `examples/synthetic-tour.json` with the builder, `mode` = `synthetic`. Label everything SYNTHETIC DEMO, don't research the example's fake URLs, and say it shows the format, not real research. Never mix demo data into a real tour.

## Done

Report: packets delivered, sources that couldn't be reached, conflicts found, appointment status for each home, buyer itinerary (drafted, not sent), paperwork flags, what needs the agent's approval.
