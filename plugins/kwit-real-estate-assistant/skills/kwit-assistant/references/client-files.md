# Client files: one folder Weatherly can find everything in

Adapted from Shaun Rawls's "AI-Powered Agent Operating System" (ALC mastermind). Weatherly answers deal questions fastest when the agent's files live in one clean folder tree. The organizing does the work, not the AI.

## Offer it once
When an agent first asks Weatherly to find or use something from a deal file, and their files are scattered, offer the setup once: "Give me ten minutes and I'll set up one folder for your clients so I can answer things like 'is the seller leaving the fridge?' in seconds." They can skip it. Never move or rename their existing files without a yes. Create the folders and propose the moves first, and keep a copy until they confirm.

## The layout
```
[Agent] Real Estate HQ/        ← the one folder Weatherly points at (Drive, or a connected folder)
├─ Clients/
│  ├─ Active Buyers/           one folder per buyer
│  ├─ Active Listings/         one folder per listing
│  └─ Past Clients/            one folder per closed client (and dead relationships)
├─ Knowledge/                  neighborhood briefs, comps, scripts, vendors, 3–5 best past emails
└─ Templates/                  net sheets, intro emails, checklists
```
**Folder names:** `Last_First_Street-Address` (for example `Henderson_Ann_412-Elm-St`). Write the convention at the top of the HQ folder in a README, and never improvise names.

## Inside each client folder
- `_STATUS.md`: one line, the source of truth. "Active, touring." "Under contract, binding 12/2, DD ends 12/12." "Dead, bought with another agent." Weatherly reads it first and never quotes a number the status file contradicts. Update it whenever the deal changes stage, after the agent confirms.
- The live documents: contract and every amendment, disclosures, survey, inspection, listing sheet, photos, a running communication log.
- `Archive/`: rejected offers, expired terms, old drafts. Sort by status (live vs. dead), not by category: no "Offers" or "Counters" subfolders. The file name carries the status: `Offer_Henderson_375k_REJECTED.pdf`.
- **Never delete a fell-through offer.** "We offered $375K last spring and the market's moved" is a future conversation. When a whole relationship ends, move the folder to Past Clients.

## Answering from the files
- Cite the file a fact came from: "Per the Seller's Property Disclosure, p. 3, the refrigerator stays."
- If two files disagree (for example, the disclosure vs. what the listing agent said), show both and flag it. Don't pick one.
- If a question can't be answered from the files, say so and say who to ask. Don't guess.
- Questions that span every client work too: "Who closed in June?", "Which deals have a deadline this week?", "Who bought 5+ years ago?" Answer from the status files and documents, and list where each answer came from.
