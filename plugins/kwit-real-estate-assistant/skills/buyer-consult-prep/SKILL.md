---
name: buyer-consult-prep
description: Gets a KWIT agent fully ready for a buyer consultation or buyer presentation. It tailors a copy of their buyer deck to the buyer's neighborhoods and market, writes a prep sheet of what's known and what to ask, and checks the appointment. Use when the agent says "I have a buyer consult / buyer appointment / buyer presentation", "meeting new buyers", "help me get ready for my buyers", or "update my buyer presentation for [name]".
---

# Buyer consult prep

Follow the operating rules in the `kwit-assistant` skill. Journey stages, consultation reads and the Five Offer Decisions are in its `references/kwit-playbook.md`.

## Trigger → first reply

Respond with action plus only the missing questions. Example:

> "On it, Jordan. Give me the buyer's name, neighborhoods and price range, and I'll copy your buyer deck with market slides for those areas, write your one-page prep sheet and confirm the appointment's set."

Before asking, check the calendar, email and profile for the buyer's name, time, prior messages, any questionnaire they filled out, and lender info. Don't ask for what's already there.

## Produce

### 1. Buyer packet (a copy, never the original)
- **If the agent has a saved base buyer presentation** ("my base" in their profile or Canva), copy that and tailor it. Otherwise the default is the **buyer consult packet** from the Canva Core Kit: Intown Journal Buyer Guide plus a Neighborhood Spotlight page for each neighborhood they named (see Packets in `marketing-materials`). Use the agent's own buyer deck instead only if their profile says they have one, or the 37-page Buyer Presentation only if they ask for the long version.
- If using the agent's own deck: find it (profile → Drive → ask) and make a copy named "[Buyer last name] - Buyer Consult: [date]." The steps below apply to either format.
- Add or update **market slides for each neighborhood they named**, built from the KWIT Neighborhood Brief (`neighborhood-brief` skill, library first): active inventory in their range, median list and sold price, days on market, list-to-sale ratio, months of supply, and 3–5 recent sales that show what their money buys. Each number gets a source and date. Recent sales come from Zillow by default, labeled with the pull date (MLS attribution only where Zillow shows it), per `kwit-assistant/references/comps.md`; the agent's own FMLS export overrides it. If the buyer named target homes, pull comps on each automatically.
- Add a **"What you told us"** slide if the buyer shared goals in advance.
- Add a **market conditions slide** from KWIT's Monthly Market Intelligence (`kwit-assistant/references/market-intelligence.md`): months of supply and the Buyers note for their property type and price band. Otherwise, if useful: where the market is competitive versus where buyers have room (condos and overpriced listings often differ).
- Keep the KWIT journey structure (Connect → Consult → Prepare → Search → Offer → Protect → Close) and the agent's branding. Don't rewrite their pitch.
- Fair housing pass on all neighborhood content: features, amenities, commute and market data only.

### 1b. Down payment and loan programs (when the buyer is first-time, cash-limited, or in a qualifying profession)
Find current Georgia and Atlanta programs (state down payment assistance, City of Atlanta and Invest Atlanta programs, county programs, lender grants, profession-based programs). For each: name and administrator, who qualifies (income, credit, location, first-time rules), what it gives, and the official link with the date checked. Programs change often: never list one without a current official source. The lender confirms eligibility.

### 1c. Before the meeting (draft, send on approval)
- **Intake form** in the confirmation email: contact info, why they're moving and by when, financing status and lender, must-haves, deal breakers. Their answers shape the deck and the prep sheet.
- Calendar invite with location or video link, and a reminder the day before.

### 2. One-page prep sheet (for the agent only)
- **Discovery questions (LPMAMA):** Location, Price, Motivation, Agent (working with anyone?), Mortgage (approved, with whom), Appointment (next step to set). Fill in what's already known and turn the gaps into questions.
- **What we know:** who's buying, decision-makers, timeline, current housing situation, financing status, what they've said they want.
- **What we still need to learn**, framed as natural questions. Prioritize the consultation reads: the approval vs. comfort gap, co-buyer differences, unseen decision-makers, what happens to their current home or lease, condition tolerance and timing pressure.
- **How each answer affects the offer** (price range, due diligence length, earnest money, closing and possession).
- **Paperwork:** buyer brokerage agreement ready to review and sign before any touring; walk through it section by section and answer questions before asking for a signature (cite the current GAR form). Lender intro if not pre-approved.
- **"Don't do this before closing" slide or handout:** don't change jobs, open or max out credit, make large purchases, move money without a paper trail, or co-sign anything; check with the lender first. Plus the agent's working hours and how fast they reply, so expectations are set on day one.
- **Next steps to offer at the end:** pre-approval, search setup, first tour date.

### 3. Appointment check
- Calendar: confirm the time and location; add a prep reminder if approved.
- Command: if accessible, check that the contact and appointment exist. If missing, ask before creating them. If not accessible, give the details ready to enter.
- Draft a short confirmation text or email to the buyer (time, place, what to bring: pre-approval if they have one, list of must-haves, any questions). Ask before sending.

## Optional offers (make the one that fits)
- A neighborhood comparison one-pager the buyer can keep.
- A lender intro email draft.
- A draft search setup (criteria) to enter in their portal or Command.

## Done

Report: deck copy (link), prep sheet, appointment status (confirmed / needs entry / missing), confirmation message (drafted, not sent), and anything still needed from the agent.
