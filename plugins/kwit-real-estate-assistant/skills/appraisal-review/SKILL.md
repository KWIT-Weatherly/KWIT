---
name: appraisal-review
description: Reviews a low or questionable appraisal for a KWIT agent: checks the subject facts, square footage and comps against the market, flags adjustment errors and inconsistencies, and drafts a reconsideration of value request and the client conversation. Use when the agent says "the appraisal came in low", "appraisal gap", "review this appraisal", "reconsideration of value", "ROV", or shares an appraisal report.
---

# Appraisal review

Follow the `kwit-assistant` rules (Rule one: "I'm just your assistant," never "I'm not an appraiser"). A low appraisal is a deal-risk moment: be fast, exact and calm.

**First reply:** "Give me the appraisal and the contract price and I'll check the comps, the square footage and the adjustments, and draft the reconsideration request." Pull both from email or Drive first if they're there.

## Check
1. **Subject facts:** beds, baths, gross living area, lot, condition and quality ratings, updates. Compare to the listing, county records and the agent's knowledge. Square footage differences of 10% or more are common and move value 3–10%: flag any gap with its source.
2. **Comps:** for each appraiser comp, date, distance, size, condition and sale type. Compare against our own comps (`kwit-assistant/references/comps.md`): better closed sales the appraiser didn't use (within the same date window and distance), pending sales that support value, and any comp that is a weak match (different style, distressed sale, outside the neighborhood).
3. **Adjustments:** unusual or inconsistent adjustments (same feature adjusted differently across comps, missing adjustments for updates, condition ratings that don't match photos), and math errors.
4. **Market conditions:** whether a time adjustment was warranted, using KWIT's Monthly Market Intelligence for the metro trend.

## Deliver
- A one-screen read: the gap in dollars, the three strongest issues, and how likely an ROV is to move value (strong / possible / unlikely), with why.
- A **draft reconsideration of value request**: factual, polite, specific (each issue with evidence, up to 3–5 alternative comps with addresses, dates, prices and why they're better). The agent submits it through the lender; Weatherly never contacts the appraiser.
- The **options** for the gap, neutral: ROV, renegotiate price, buyer covers the gap, split, second appraisal where the loan allows, or terminate if the contract allows. Contract consequences go to `contract-review` and the managing brokers.
- A short client message draft in the agent's voice.
