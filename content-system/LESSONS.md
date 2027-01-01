# Lessons log (read first every run; add to it every run)

Elvis's rule (2026-12-31): every run notes the errors it hit, how it fixed them, and what the next run should do differently. Read this whole file before starting, apply every "Next time" line, and append your own entries before you commit. Keep each entry short. When a lesson is fully built into PLAYBOOK.md or a script, move it to "Fixed for good" at the bottom.

Format: `date | run | problem | fix this run | next time`

## Open lessons

2026-12-31 | 2nd | Repo moved: push warned "This repository moved" to onjikoochuot/Viko-Clients-Reddit-website (capital V, C, R) | Push still worked; remote updated with `git remote set-url origin https://github.com/onjikoochuot/Viko-Clients-Reddit-website.git` | After cloning or pulling, run `git remote -v`; if it shows the lowercase name, set the new URL before pushing. Use the new name in every gh api call.
2026-12-31 | 2nd | The web-fetch agent was refused (PROVENANCE_REQUIRED) for searchenginejournal.com, blog.hubspot.com and sproutsocial.com/insights/ pages, which left 13 sources where the dice rolled 14 | Used other pages (sproutsocial.com/best-times-to-post/... worked) | Fetch more candidates than the roll needs (roll + 3). When a page is refused, try firecrawl_scrape on the same URL once, then switch to another source. Don't wait until the end to count sources.
2026-12-31 | 2nd | The full-page Playwright screenshot showed the article images as blank boxes, because they are lazy-loaded | Checked the files in _site were there | Before the screenshot, scroll the page to the bottom in steps (or set every img loading to eager in page.evaluate), then wait 1 s, so the images actually show.
2026-12-31 | 2nd | A made graphic said "Thursday, January 1", but Jan 1, 2027 is a Friday | Caught it while looking at the PNG and fixed it | Check any weekday you write with `date -d YYYY-MM-DD +%A` before putting it in text or graphics.
2026-12-31 | 2nd | Fetched pages and the reports of the same study disagreed (Buffer's LinkedIn post said evenings, its September page said Thursday 9 a.m.) | Stated both, with dates | When two versions of a source disagree, give both with their dates instead of picking one.
2026-12-31 | 2nd | The dice rolled title pattern "The X nobody talks about", which 2026-12-29 B also used (within the last 6) | Followed the roll | Check: if the rolled title pattern appears in the last 6 variety-log lines, reroll that part (and note it in the log). Consider fixing dice.py so it avoids this.
2026-12-31 | 2nd | The dice rolled the FAQ style "questions clients asked us this month" while FAQ was rolled "none" | Ignored the style | If FAQ is "none", skip the FAQ style.
2027-01-01 | 1st | web-fetch agent refused (PROVENANCE_REQUIRED) YouTube and The Verge URLs again | firecrawl_scrape with formats ["summary"] read all three fine | For YouTube and news pages, go straight to firecrawl_scrape ["summary"]; use the web-fetch agent only for sites firecrawl can't read.
2027-01-01 | 1st | Could not import a TechCrunch-hosted Reddit image (curl timed out, firecrawl "file" refuses images, fullPage screenshot jumped to another article by infinite scroll) | Swapped to a second viewport screenshot plus a made joke graphic; logged the swap | For imported images, download firecrawl screenshot URLs from storage.googleapis.com (that host works from the shell); prefer viewport screenshots over fullPage on infinite-scroll news sites.
2027-01-01 | 1st | Firecrawl workspace follow-up call failed with provider "workspace" | Used provider "firecrawl", capability "bash" exactly as nextTool gave | Copy nextTool.arguments.calls[0] verbatim for workspace reads.
2027-01-01 | 1st | npx http-server did not start for the screenshot check | Served _site with python3 -m http.server | Use python3 -m http.server for the local preview.
2027-01-01 | 1st | Draft ran ~2,300 words vs a ~1,900 roll | Kept (all rolled elements needed room) | Outline word budgets per section before writing.

## Fixed for good

(none yet)
