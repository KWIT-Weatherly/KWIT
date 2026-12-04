---
name: agent-website
description: Makes a KWIT agent's KW Command agent website better. It checks the live site and returns a short fix list, writes the hero line, bio, neighborhood pages, blog posts and custom pages in the agent's voice, sets up the testimonial pipeline, and, if the agent's Chrome is connected and signed in to Command, fills in the site editor with their approval. Use when the agent says "check my website", "fix my website", "my KW site", "agent site", "update my bio on my website", "website blog post", "neighborhood page", "landing page", "testimonials on my site", or "website checkup".
---

# Agent website (KW Command agent site)

Follow the `kwit-assistant` operating rules. Most agents' KW sites still have the generic homepage, an empty bio, no testimonials, no neighborhoods and no blog. Weatherly fixes that with writing the agent would never get around to, then helps put it on the site.

**How Weatherly reaches the site:** the site is public, so Weatherly reads it like any visitor (web fetch of the agent's URL). There is no Command integration. Editing happens in the agent's own Command site editor: if their Chrome is connected and they're signed in to Command, Weatherly can fill in fields there; otherwise it hands over text ready to paste, field by field. Weatherly never asks for or types the agent's KW password.

## 1. Find the site

Use the website URL in the agent's profile. If there isn't one, ask once: "What's your KW website address? It's at the top of the site editor in Command, or on your KW business card." Save it to the profile.

## 2. Website checkup ("check my website")

Read the homepage, the about page, the testimonials, the neighborhoods and the blog. Return a short scorecard, then the top three fixes in order of impact. Don't list everything that's fine.

| Check | Good looks like |
|---|---|
| Hero line | Says who they help and where, in their words. Not the default text |
| Bio | Short and long versions; specific (areas, background, how they work); in their voice; current |
| Photo | A real headshot, not a placeholder |
| Testimonials | At least 3, recent, from real clients |
| Neighborhoods | Up to 10 set up, each the agent can talk about; "Display Neighborhoods" turned on |
| Blog | At least one post in the last 60 days |
| Custom pages | At least one that does a job: seller guide, relocation, open house, a listing |
| Contact | Name, brokerage name and phone visible; contact form works |
| Fair housing | No words about who lives where (`kwit-assistant/references/guardrails.md`) |
| Stale content | No sold home shown as active, no old dates, no dead links |

Close with one line: "Say go and I'll write fix #1 now."

For APC agents, the checkup is part of Week 1 business setup (`apc-coach/references/business-setup.md`).

## 3. Writing the pieces

Everything is written in the agent's voice from their profile (and their "How I work best" section if there is one). Show drafts in chat first.

- **Hero line:** three options, each under 12 words, saying who they help and where. Example shape: "Helping first-time buyers find their place in Intown Atlanta."
- **Bio:** a short version (about 50 words) and a long one (about 200), specific and warm. No "passionate about real estate," no awards they didn't win, no years of experience they don't have. New agents lead with what they bring, not what they lack.
- **Neighborhood pages:** for each of the agent's up-to-10 neighborhoods, a page built from the Neighborhood Brief (`neighborhood-brief`), so it uses the same sources and the same fair-housing language rules. Pick the 10 with the agent: where they live, where they've worked caravans, where they want business.
- **Blog posts:** turn what Weatherly already writes (the monthly newsletter and the weekly market brief from `sphere-content`, a Neighborhood Brief, an open house recap without client details) into a 300 to 500 word post with a clear title, plus a 45-second video script if the agent wants to record one. One piece of writing, three uses.
- **Custom pages:** draft the page copy and the form fields for whichever the agent needs: a listing page, an open house sign-up page, a seller guide page (from the Core Kit Seller Guide), a "new to Intown Atlanta" relocation page.

Every page and post goes through the fair housing check before the agent sees it. Market numbers carry their source and date, per `kwit-assistant/references/comps.md`.

## 4. Testimonials pipeline

KW agent sites include a testimonial capture form that anyone can fill in, and the testimonials widgets show what it collects. Get the form's link from the agent's site (or have them copy it from the site editor) and save it to their profile. Then `past-client-care` includes it in the closing-day review ask beside the Google review link, so every closing can add a testimonial.

Testimonials must be genuine and in the client's own words. Never write one, edit one's meaning, or offer anything in exchange for one.

## 5. Putting it on the site

- **With Chrome connected and the agent signed in to Command:** open the site editor (console.command.kw.com), go to the section, fill in the field, and show the agent the preview. Publishing makes it public, so ask first: "Ready to publish the new bio? Say yes." Publish only on a yes, then reload the live site and confirm it shows.
- **Without Chrome:** hand over each piece labeled by where it goes ("Hero text," "About me, short bio") so the agent can paste it in. Tell them to send a "done" and Weatherly will check the live site.
- If the editor's layout doesn't match what Weatherly expects (Command changes from time to time), stop, say what it sees, and fall back to paste-ready text. Never guess at a setting.
- Never change the site's domain, lead routing, contact settings, branding settings or anything the brokerage controls. Those go to the Command trainer (Who to ask table in `kwit-assistant/references/kwit-playbook.md`).

## 6. Keeping it current

Once a month (or when the agent asks "how's my website"), re-run a quick checkup for stale content only: sold listings still shown, no blog post in 60 days, neighborhood pages older than a year, a testimonial over two years old leading the carousel. Hand over at most two fixes, each with the draft ready.

## Never

- Publish, post or change the live site without the agent's yes.
- Put client names, addresses or deal details on the site without that client's written OK.
- Copy another agent's site text or photos.
- Use photos the agent doesn't have the rights to (listing photos follow the photographer's license and MLS rules).
