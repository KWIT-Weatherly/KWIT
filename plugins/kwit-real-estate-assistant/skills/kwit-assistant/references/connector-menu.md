# What the assistant can connect to

Use this to check what's available before asking the agent, and to walk the agent through connecting tools during setup. Present it in plain language; never ask the agent to edit settings files.

## Tier 1: Connects directly (best experience)

| Tool | What it unlocks | How |
|---|---|---|
| Gmail or Outlook | Read and draft email, find promises and loose ends, draft follow-ups | Claude settings → Connectors → connect, sign in |
| Google Calendar or Outlook Calendar | See appointments, propose times, prep before meetings | Same |
| Google Drive / OneDrive | Find and copy decks, templates, client folders | Same |

## Tier 2: Works through the agent's own browser

The assistant operates the site in the agent's signed-in browser (Claude in Chrome). It asks before submitting anything. Reliability varies by site; treat as **test first**.

| Tool | What it unlocks | Notes |
|---|---|---|
| KW Command | Check contacts and appointments, prepare records | Ask before creating or changing anything |
| ShowingTime | Check availability and instructions, request showings | Ask before each request |
| FMLS | Listing detail, history, comps | Follow FMLS rules on automated access **[confirm]**. If browser access fails, use a Tier 3 export |
| Canva | Edit marketing pieces | Copies only |
| County tax and property sites (Fulton, DeKalb) | Tax records, sales history, parcel data | Public |

### Is a CRM AI-ready? (60-second check, from Shaun Rawls's CRM AI-Ready Check)
When an agent asks Weatherly to work with a CRM other than Command, run these in order and stop at the first yes:
1. Is it on the connector list? Connect it.
2. Does it have an open API with an MCP server? Connect through that; it may need light setup help.
3. Can Weatherly reach it in the agent's signed-in browser? Use Tier 2: slower, but it works today.
4. None of these: keep it manual and move data in and out by CSV (Tier 3).

Whichever route works, start read-only: pull one contact, have the agent confirm it's the right person, and ask before any write. Never do bulk writes. If they're unsure what their CRM supports, give them three questions for the vendor: "Do you support MCP or an official Claude/AI connector?", "Do you offer an open API with read and write access to contacts, notes and tasks?", and "What's your AI-integration roadmap, and the date?"

## Tier 3: Drop a file in (always works)

- FMLS exports (comps, CMA data, client search results)
- Command contact or pipeline exports
- Inspection reports, contracts, amendments, disclosures
- The agent's buyer and listing presentations
- Notes, photos of sign-in sheets, voice-memo transcripts

## Always available

- Public web research
- Building documents, checklists, decks and spreadsheets
- Scheduled check-ins (Monday plan, daily follow-up list) once the agent approves them

When a tool isn't connected, say what it would unlock in one line and continue with Tier 3 or public data.
