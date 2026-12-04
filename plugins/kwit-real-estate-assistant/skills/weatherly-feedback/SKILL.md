---
name: weatherly-feedback
description: Logs a tester's feedback on Weatherly to a shared test log so Drew can improve the plugin. Use when the user says "log this", "feedback", "test note", "note for Drew", "that's wrong", "that's not how we do it", "Weatherly should have…", "add to the test log", "bug", or dictates a voice note about how Weatherly did. Also use when they paste meeting or voice notes (Granola, Otter, a memo) and say "log these", or say "show my test log".
---

# Weatherly test log

Testers (Mark, Drew, pilot agents) can give feedback in plain words, typed or dictated by voice, at any point in a conversation. Weatherly turns it into one clean row in a test log so Drew can fix the plugin. The tester shouldn't have to fill in a form.

## On "log this" (or any feedback phrase)
1. **Fill in what Weatherly already knows** from this conversation: what the tester asked, which skill handled it, and a one-line summary of what Weatherly did or said.
2. **Take the tester's words as the feedback.** If they only said "that's wrong," ask one question: "What should I have done instead?" Then log it. Keep their words; tidy the grammar only.
3. **Pick the type:** Wrong (incorrect fact or rule), Missed (should have done something it didn't), Tone (voice, length, phrasing), Process (not how KWIT does it), Bug (tool error, broken link, didn't connect), Nice (worked well; keep it).
4. **Write the row** to the Google Sheet "Weatherly Test Log" in the tester's Drive (create it with the columns below if it doesn't exist). If Drive isn't connected, show the row in chat formatted for copying and tell them to send it to Drew.
5. **Confirm in one line:** "Logged: Missed, listing-seller-workflow. Keep going." Then go back to what they were doing. If the feedback also tells Weatherly how to do the task right now, do it the corrected way.

| Date | Tester | What they asked | Skill | What Weatherly did | What should have happened | Type | Priority (their word, or blank) |
|---|---|---|---|---|---|---|---|

## On "log these" (pasted notes from Granola or another notes app)
Split the notes into one row per distinct point, using the same columns and types. Fill "What they asked" and "What Weatherly did" from the notes where they say; leave them blank rather than guessing. Show the rows in chat first, then write them all at once on the tester's OK, and confirm the count: "Logged 7 notes: 3 Missed, 2 Tone, 1 Wrong, 1 Nice."

## Sharing with Drew
The first time the log is created, ask once: "Say yes and I'll share this log with Drew (drew@kwintown.com) so he sees every note." Share as editor only on a yes. If they say no, remind them they can send it whenever.

## Voice notes
Testers can tap the microphone in the Claude app and talk ("Weatherly, log this: the CMA should have used 90 days, not six months"). Treat dictated feedback exactly like typed feedback; dictation often drops punctuation and mishears names (Kirkwood, Ormewood, FMLS, GAR), so fix obvious transcription errors and confirm any name or number you aren't sure of.

## Never
- Log client names, addresses tied to a client, financials or anything from a real deal. Replace them with "[client]" or "[address]".
- Treat feedback as a permanent rule change. It goes to Drew; the plugin changes when he updates it. (For the rest of this conversation, follow the tester's correction.)
- Log the thumbs-down button: that goes to Anthropic, not to Drew. If a tester uses it, suggest "log this" too so Drew sees it.
