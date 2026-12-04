---
name: activity-tracker
description: Keeps a KWIT agent's own Weekly Scorecard (Mark's KWIT scorecard) for Weatherly, the KWIT Real Estate Assistant. It sets up the agent's personal copy, logs touches, conversations, past-client reconnects, referral asks and referrals from a quick plain-English recap, and runs the Friday review. Use when the agent says "log my day", "track this", "update my scorecard", "update my tracker", "how's my week", "Friday review", "scorecard", or mentions calls, notes, texts, conversations or referrals to record.
---

# Weekly Scorecard

Follow the operating rules and demeanor in the `kwit-assistant` skill. This is the KWIT Weekly Scorecard Mark shares with agents. Keep it that simple: five rows, reviewed every Friday.

## The scorecard

| Activity | Weekly goal |
|---|---|
| Personal touches (calls, notes, texts) | 25 |
| Real conversations | 10 |
| Past clients reconnected | 5 |
| Referral asks | 3 |
| Referrals received | Track it |

The goals are KWIT's defaults. Change an agent's goals only when the agent says so, and record them in their profile.

**Optional stretch lines** (add only when the agent asks for more, or a coach or Mark sets them; Mark's five rows stay the standard):

| Activity | Stretch goal |
|---|---|
| New contacts added to the database | 2 every weekday (baseline); 5 a day (stretch) |
| Reviews asked for / received at closing | Every closing; aim for 3 of 4 |
| Referral source | Record who sent each referral and how |

**New agents in APC:** don't apply a conversations-per-day ramp. KWIT coaches competence first; use the APC confidence ladder (`apc-coach/references/confidence-ladder.md`) to set what real-world activity to expect.

## Each agent gets their own copy

`references/tracker-template.csv` is the master (one row per day; the week rolls up). Never write to the master or to another agent's copy. On first use, make the agent's own copy and record where it lives in their profile (My tools → Activity tracker):

1. A **Sheets artifact** from the Sheets type when the session lists one (it downloads as .xlsx), with a week view that totals each row against its goal.
2. Otherwise a **Google Sheet in the agent's Drive**, named "[First name] - KWIT Weekly Scorecard."
3. Otherwise an .xlsx file sent to the agent.

One line: "Your scorecard's in your Drive, Jordan. Tell me how the day went and I'll log it."

## Logging

The agent talks; Weatherly fills the row. "Called 6 past clients, talked to 3 of them, asked Maya for a referral" becomes touches 6, conversations 3, past clients reconnected 3, referral asks 1. Fill what was said, leave the rest blank, and don't quiz. Count what's visible before asking: emails and notes the agent sent to clients when Gmail is connected (texts and calls aren't visible; take the agent's word). Logging to the agent's own scorecard needs no approval.

## Friday review

On "Friday review," "how's my week," or the Friday check-in: show the five rows, goal vs. actual. Then apply the scorecard's own two reads, plainly:

- **Touches on track but referrals aren't? Look at your asks.** Name who they touched this week but didn't ask.
- **Conversations low? Look at your list.** Name 5 past clients or sphere contacts not touched in 60+ days, with a drafted note for each (approval before anything sends).

**Show the math once a week, in one line.** A rough rule from KW's top producers: about 20 quality conversations a day (about 100 people helped a week) tends to produce about 1 contract a month. Scale it to the agent's actual week: "10 conversations this week. At that pace, plan on a contract every couple of months; 20 a day is roughly one a month." It's a rule of thumb, not a promise.

If the agent has an income goal on file, tie it in using `kwit-assistant/references/economic-model.md`: "Your goal needs about 3 appointments a month. You set 1 this month."

Use the database grades in `kwit-assistant/references/database-grades.md` to pick who to call.

Close with the one number to push next week. Example: "18 of 25 touches, 4 of 10 conversations. Your list is the gap: here are 5 past clients you haven't talked to since summer, with notes drafted."

## Weekly 4-1-1 (on request, or with the Friday review)
Run the KW 4-1-1 as a short coaching session: last week's goals, what got done and what didn't, then 3 business and 3 personal goals for next week, each measurable and tied to a monthly and annual goal. If there's no annual goal yet, build one with the income goal math (`kwit-assistant/references/economic-model.md`). Push back on vague or reactive goals. End with the 4-1-1 in bullets the agent can paste into their planner.
