---
name: open-house
description: Runs a KWIT agent's open house end to end. Before, it plans the event and drafts promotion; during, it gives a simple way to capture visitors; after, it turns notes into a seller recap, individual follow-ups using the Buyer Brief series, and next steps to log. Use when the agent says "I'm hosting an open house", "help me prep my open house", "I have an open house Sunday", "follow up on my open house", or shares sign-in sheets or open house notes.
---

# Open house

Follow the operating rules in the `kwit-assistant` skill. The "we have an agent" sequence, Buyer Brief stages and follow-up tone rules are in its `references/kwit-playbook.md`. KW's Open House Playbook is the underlying model (plan, promote, prepare and host, follow up). Reference it; don't reproduce it.

Detect the phase from the request: before, during or after.

## Before ("I'm hosting Sunday at 2")

**First reply:** confirm the address and time, then ask only what's missing:
- Is it the agent's listing, or are they hosting for another agent? If hosting for someone else: has the listing agent confirmed the time, and what may the host share (price flexibility, offers, seller timing)?
- Sign-in method: Command, CurbHero or other.

**Schedule options** (suggest when the agent has a new listing to host): Friday evening draws the most serious buyers, Saturday the most buyer leads, Sunday the most future sellers (often neighbors). Best properties: new to market, near a main road, strong photos. Door-knock or note the street a few days before.

**Produce:**
1. **Promotion drafts** (ask before posting anything): a social post, a neighborhood invite (door-knock or mailer text), a sphere email or text, and wording for portal and MLS open house fields. Use real listing facts only, with a fair housing pass.
2. **Prep checklist:** listing agent and seller confirmations, signs and directionals, sign-in set up (Command form or CurbHero), property fact sheet, disclosures available, comparable listings nearby for context, safety plan (who knows where the host is, phone charged, check-in time).
3. **Property fact sheet** for visitors and a **host cheat sheet** (features, recent updates, HOA, taxes, nearby sales, the answers to likely questions, and what not to share).
4. **Visitor conversation card:** the welcome, two curious questions (FORD: family, occupation, recreation, dreams), the "we have an agent" sequence, and one low-key next step to offer.

## During (optional)

If the agent wants a quick capture method, give a 5-field note format for each visitor: name and contact (if given), what they cared about, buying stage (Begin / Budget / Search / Offer), representation (committed / loose / unsure / none), and **what they actually agreed to**. If they only took a card, record that.

## After ("follow up on my open house")

**Same day:** every visitor goes into the database that evening, graded per `kwit-assistant/references/database-grades.md` (usually C; neighbors thinking of selling get B+).

**Inputs:** sign-in export, photos of the sheet, the agent's notes or a voice memo transcript. Ask for whichever is missing. From a photo of a handwritten sheet, list the names and contact details as read, mark any you're unsure of, and have the agent confirm them before drafting anything addressed to a visitor.

**Produce:**
1. **Seller or listing agent recap:** visitor count, feedback themes (price, condition, layout), notable interest, recommended next step. Factual, with no visitor personal details beyond what the listing agent needs.
2. **Individual follow-ups**, one per visitor who gave contact info and isn't committed to another agent:
   - Reflect what they actually said they cared about.
   - Attach or offer the matching Buyer Brief (01 Begin, 02 Budget, 03 Search, 04 Offer) **only if it answers something they raised**.
   - Offer help once, easy to ignore, with no urgency. The visitor is the subject, not the agent.
   - Don't invent commitments. If they didn't agree to a call, don't write as if they did.
   - Represented buyers: a brief thank-you at most, nothing that competes.
3. **Next actions to log**, with dates: contact, stage, next touch and source "Open house [address] [date]." If Command is accessible, prepare the entries and ask before creating them. Otherwise give them ready to enter.
4. **Follow-up cadence** for each non-represented visitor, matched to stage (roughly every two weeks for early stages, sooner for Offer-stage), with the next brief to send.

**Approval:** all messages are drafts until the agent approves sending. Report exactly what's drafted, sent and logged.

## Done
Report: recap (drafted), number of follow-ups drafted and who was skipped and why, Command entries (created / ready to enter), cadence set, and anything the agent still owes the listing agent.
