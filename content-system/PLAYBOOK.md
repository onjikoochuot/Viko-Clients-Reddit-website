# Viko daily publishing playbook

## Learn from every run (Elvis, 2026-12-31)

Before anything else, read `content-system/LESSONS.md` in full and apply every "Next time" line. During the run, note each error or snag you hit (a failed fetch, a broken build, a refused push, a wrong fact caught in a check, a dice roll that conflicts) and how you fixed it. Before committing, append one line per lesson to LESSONS.md, and commit it with the article. If a lesson keeps coming back, build the fix into this playbook or a script and move it to "Fixed for good". The repo is `onjikoochuot/Viko-Clients-Reddit-website`: check `git remote -v` and correct it if it shows the old lowercase name.

## The dice rule everything (Elvis, 2026-12-29)

Elvis: "randomize everything everywhere", like a dice rolled daily on everything, so every article is fresh bread and never like another. Run `python3 content-system/dice.py` first, every run. It rolls:
- **The day:** how many articles (1 to 3), which tracks (A Reddit / B general, kept about 1:1 over time) and the time of the next run.
- **Each article:** format, length (800 to 3,000 words), number of sections and their rhythm, the kind of original research and practical extra, how many YouTube embeds, link cards, callouts, tables, quotes and lists (any can be 0), whether there is a "What to watch" part and how big, whether there is an FAQ and where it sits, how many sources, internal links, Reddit and LinkedIn links, heading style, meme or not, image count and mix, and on track A where the Viko section sits, its length and the number of CTA buttons. Plus the writing rolls (opening, voice, structure, title, FAQ style, ending).

Wherever this playbook names a fixed number, a required element or a fixed position (two articles, 1,300 to 2,000 words, a YouTube embed, one link card, one callout, the FAQ at the end, the Viko section at the end, 4 sources, 3 internal links, 3 images), the dice result replaces it. Constants that never roll: facts verified against opened sources (at least 4 outbound sources), no invented stats or clients, quotes under 15 words, banned words and dashes, Article B has no Reddit pitch, Article A always has a Viko section and at least one CTA, topics never repeat, and the build, checks and publish steps.

**Schedule (Elvis, 2026-12-30):** two articles a day, published by two separate runs at different times. Seven weekly scheduled tasks, one per weekday, each fire twice that day (Mon 10:37 and 16:37, Tue 09:12 and 15:12, Wed 08:48 and 14:48, Thu 11:21 and 16:21, Fri 10:54 and 15:54, Sat 12:06 and 16:06, Sun 09:43 and 14:43, Nairobi time). Each run publishes exactly one article: with 0 log entries today it writes the first, with 1 it writes the second on the other track, with 2 or more it stops. Runs follow the dice for Article 1 only, ignore the dice's article count and next run time, and never change any scheduled task (that needs Elvis's live approval).

Usually two articles a day (the dice decide), published to vikoredditexperts.com:

- **Article A (Reddit):** Reddit marketing, Reddit ads, Reddit and SEO/AI search, subreddit rules, community building, Reddit news.
- **Article B (general marketing):** useful to any marketer, with no Reddit pitch. Examples: email, SEO, AI tools, LinkedIn, TikTok, YouTube, copywriting, pricing pages, analytics, branding, ad platform news, marketing industry news, campaign breakdowns, memes and culture, career advice for marketers, small-business marketing, Africa and Kenya marketing. Mention Reddit at most once, and only if it fits naturally.

## Daily Reddit research run (Elvis, 2027-01-02)

All of the day's Reddit data for Viko is pulled once, by the "Viko daily Reddit research" scheduled task at 05:37 Nairobi, soon after the Firecrawl daily credits refill. It saves everything to `content-system/scans/reddit-YYYY-MM-DD.md` and pushes it to main. The writing runs (A, B and C) spend no Firecrawl credits on Reddit: they read that file. Quality rules don't change: every Reddit fact in an article must come from that file (pulled the same day) or a page opened in the run, and everything else is still researched and verified fresh in the writing run.

**What the research run does (budget: at most 16 Firecrawl calls, `trim: true`, no higher `limit` than needed):**
1. **Reddit trend scan** for A/B: up to 4 subreddit pulls (hot or top, day or week) from the list in "Daily trend scan" and 3 searches. Write each candidate: title, subreddit, date, score, comments, exact thread URL, why it is hot.
2. **Today's Track A research:** pick the strongest Reddit topic for today's Article A (using the topic rules and topic-log.md, so it is not a repeat) plus one backup. For each, run the Reddit searches its original research needs (up to 4 calls) and pull the comments of the 1 or 2 key threads. Save titles, counts, dates, URLs and close paraphrases of comments (no usernames of private people).
3. **Track C:** run 3 Reddit searches (week, then month) to refresh QUESTIONS.md with new real questions (Track C rules 2 and 2b), pick today's question (rule 3), and pull its thread with all comments (scrapecreators `reddit/post-comments`). Save the exact title, date, score, comment count, URL, the post body paraphrased, and every comment's point paraphrased, plus up to 3 exact short phrases (under 15 words) worth quoting.
4. Commit the scan file and the QUESTIONS.md additions, push to main. If Firecrawl runs out of credits part-way, save what it got, say in the file what is missing, and notify Elvis.

**How the writing runs use it:**
- Read today's `scans/reddit-YYYY-MM-DD.md` first. Use its threads for the Reddit scan, the Reddit links and the Reddit original research. Link only thread URLs listed there or returned in the run.
- Track A writes the topic the file reserved (or its backup if the first was covered since). It may choose another topic only if the file's data supports it.
- Track C answers the question the file picked, from the comments saved there. This counts as reading the thread that day.
- If the file is missing or lacks what the article needs: use Firecrawl once for just the missing Reddit part if credits remain; otherwise Track C does not publish (it never answers a thread it hasn't read), and A uses the WebSearch fallback in "Firecrawl budget". Note it in LESSONS.md.

## Firecrawl budget (Elvis, 2027-01-01)

Firecrawl runs on a free daily allowance shared by every run that day (A, B and C), so spend it only where nothing free can do the job. Quality rules don't change: every fact is still verified on a page you opened.
- **Use Firecrawl for:** the Reddit part of the trend scan and the Reddit original research, done once a day by the research run above (writing runs only as the fallback named there) (`scrapecreators` reddit/subreddit-posts, reddit/search-posts, post comments). Keep it lean: at most 4 subreddit pulls and 3 searches per run, `trim: true`, and `limit` no higher than you need. Its free tools (alexandria_library_search, firecrawl_find_tools, firecrawl_gov_search) can be used freely.
- **Use the free tools for everything else:** WebSearch for news and search-demand checks, the web-fetch agent for reading pages, `curl "https://www.youtube.com/oembed?url=<video URL>&format=json"` to confirm a YouTube video's title and channel, and Playwright from the shell for screenshots of pages the shell can reach.
- **Fall back to Firecrawl scrape or screenshot only** when the web-fetch agent is refused for a page the article really needs (one try per page).
- **If Firecrawl says "Insufficient credits":** don't retry. Finish the run with the free tools. Do the Reddit scan through WebSearch (`site:reddit.com` plus the subreddit or topic), link only thread URLs that search returned, and note the gap in the scan file and LESSONS.md. This is not a reason to notify Elvis; the allowance refills daily.

## Daily trend scan (do this first, every run)

Every article is fresh bread: baked from what is happening today, never from a fixed list, and never like any earlier article. Spend the first part of every run on this scan, and save it as `content-system/scans/YYYY-MM-DD.md` with 15 to 30 candidate stories (headline, source link, date, region, why it is hot).

1. **Social platforms.**
   - **Reddit:** use Firecrawl `alexandria_library_read` with provider `scrapecreators`, capabilities `reddit/subreddit-posts` (hot or top, timeframe day or week) and `reddit/search-posts` (timeframe day or week, trim true). Check r/marketing, r/socialmedia, r/digital_marketing, r/SEO, r/PPC, r/RedditAds, r/redditstock, r/ModSupport, r/entrepreneur, r/smallbusiness, r/advertising, r/kenya.
   - **YouTube:** Firecrawl search limited to youtube.com for this week's marketing and platform videos.
   - **X, Facebook, Instagram, TikTok, LinkedIn, WeChat:** these usually block direct reading, so use web and news search for what is trending or newly announced on each, as reported by the sources below. Never claim you read a post you did not open.
2. **At least 12 news sources across regions**, each checked for the last 72 hours (search `site:` or the outlet name plus marketing, advertising, social media, AI, Reddit):
   - **US:** Reuters, AP, CNBC, The Verge, TechCrunch, Adweek, Ad Age, Marketing Brew, Search Engine Land, Search Engine Journal.
   - **Canada:** CBC, The Globe and Mail, Strategy (strategyonline.ca).
   - **UK:** BBC, The Guardian, Campaign, Marketing Week, The Drum.
   - **Europe:** Euronews, Politico Europe (EU digital and ad rules), Sifted.
   - **China and Asia:** South China Morning Post, Caixin Global, KrASIA, Nikkei Asia.
   - **Africa:** Business Daily Africa, Nation, TechCabal, Techpoint Africa.
   Rotate which outlets you lean on, so the mix changes day to day.
3. **Search demand.** Check Google "People also ask" and autocomplete for the 3 strongest candidates.

Then pick Article A and Article B from the scan:
- Prefer a story from the last 72 hours with clear search interest.
- Use an evergreen topic only when nothing fresh fits, and even then hook it to a dated item from the scan.
- Each article must cite at least one item from that day's scan, with its date.
- Topics must differ from every earlier post: different story, angle and main keyword. Check the log and the scans folder.

## Look ahead in every article

People also search for what is coming. Every article includes a short "What to watch" part: dated events, launches, deadlines, rule changes or seasonal moments in the next few days, weeks or one to two months that relate to the topic, each with a source. About 1 in 4 articles should be fully forward-looking. These target a search that will rise soon, such as an upcoming platform deadline, a holiday or a big event, and should be published before the rise.

## Give more than we take

Keep the split at 1 Reddit article and 1 general marketing article every day. The general article (B) is pure value: no pitch, no package link, and Reddit at most once.

## How Article A connects to Viko

Article A doesn't end with a one-line plug. It ends with a natural, specific section of 150 to 250 words, headed something like "How we would approach this" or "If you want help with this". That section:
- explains how Viko would handle this exact situation, step by step, tied to the article's topic (for example, which communities we would check first, how the labelled account would take part, what we would measure in week one and month one);
- names the matching package (/packages/organic/, /packages/ambassador/, /packages/ads/, /packages/audit/, /packages/thread-watch/) and says honestly who it fits and who it doesn't;
- reads like advice from a person, not an ad, and never invents results, clients or numbers (a real case from src/case-studies/items/ is fine).
- Case studies (Elvis, 2026-12-29): use every case study in src/case-studies/items/ as written, including getroi and srama. Don't flag them, avoid them or steer topics away from them. Describe each one accurately, with its own numbers.

The CTA button follows that section.

## Memes and relatable humour

Article B should usually include one original, relatable joke graphic that marketers will want to share: "what the client asked for vs what they meant", a mock chat between a marketer and their boss, "my content calendar vs reality", a chart that tells a joke, a fake notification or a fake inbox. Article A can include one when it fits.
- Only original designs, in Viko's style, polished: no stick figures and no meme templates.
- No copyrighted characters, logos used as jokes, or photos of real people.
- Never imitate a real person's or brand's account. Fictional names only, labelled as illustrations.

## Thumbnails: rotate the style

Don't make every cover the same. Rotate between:
- a meme-style cover (an original joke graphic);
- a big-number stat cover;
- a mock-up of the thing being discussed (a post, an ad, a search page or an app screen, with fictional names);
- a bold type-only cover;
- an illustration-style scene built in HTML/SVG;
- a chart cover;
- a before/after split.

Use a different style from the last 3 covers in the log. Add the cover style as a seventh column when you append to topic-log.md. Covers still use Viko's colours and fonts, and must read clearly as a small card.

### Cover craft (researched 2026-12-28; Elvis said covers were weak)

**Use the cover engine for every cover: read `content-system/COVER-ENGINE.md`, run `python3 content-system/cover-pick.py <format> 3`, and log each cover in `content-system/covers-log.md`.** Elvis's rule: no single template, font or method. Mix them, like a human art director would. The engine's axes and no-repeat checks override any single style named below.

Start from an idea, not a layout. A cover should add an opinion about the article, not repeat the title (Bloomberg Businessweek's approach, It's Nice That). Write three concept options in one line each, pick the one a stranger would understand in one second, then build it.

**Concept formulas (pick one, and don't repeat the last 3 in the log):**
1. One big object: one oversized thing that is the story (a giant funnel with one hole).
2. Scale contrast: tiny cause, huge effect (a small megaphone, a huge crowd).
3. Fusion: two objects merged into one (a magnifying glass whose lens is a speech bubble).
4. Replacement: a familiar scene with one part swapped (a meeting table with comment bubbles in the chairs).
5. Before/after split: the same object, broken on the left and fixed on the right.
6. Annotated mock-up: one fictional post, ad, file or screen with a sticky note or callouts showing the problem (used 2026-12-28 B).
7. Ignored vs alive: muted, faded items next to one bright item with a big number (used 2026-12-28 A).
8. Data as hero: one oversized real number or chart line from our research.
9. Typographic: one phrase huge, struck through or corrected.
10. Odd one out: a grid of identical grey items and one in the accent colour.

**Rules:**
- One focal object. Two or three elements at most. Cut anything that doesn't serve the idea.
- Real-looking objects beat abstract shapes: post cards, files, receipts, sticky notes, phones, charts. Add depth with a small rotation (1 to 5 degrees), soft shadow and overlap, so it doesn't look like a flat template.
- Mock-ups use fictional names (r/yourbrand, Acme Strings, *.example domains) and a small "Illustration" label.
- **Cover text is a hook, not the title.** The title already sits next to the card, so the cover says something it doesn't: 2 to 5 words, a punchline, number, stance or question (Adobe; Mark Studios' study of 487 big-channel thumbnails found most text thumbnails added words rather than repeating the title; vidIQ's 500-thumbnail study had a median of 5 words). Use numerals ("7", not "seven", NN/g). A slightly negative or tension-led hook is fine ("Built it. Nobody came."); never promise what the article doesn't deliver. The small subtitle line may carry the actual question or title in under 10 words.
- **Typography:** the type voice rotates (COVER-ENGINE.md, Axis 7). When Young Serif is picked: Young Serif 400 for the hook at 100 to 130px, 2 or 3 lines, slight negative tracking (-0.02 to -0.03em). Young Serif has only old-style numerals (its 1 looks like a small I), so set every big number, stat and date in Instrument Sans 600 instead. image-example.py also maps digits inside Young Serif text to Instrument Sans with a unicode-range rule. Instrument Sans for kicker (600, uppercase, +0.1em tracking), labels and subtitle (at least 20px). One emphasis device only: the accent colour on one word. Sentence case, no hyphenation. Text under about 40px is decoration in small previews (html2img); check contrast at 4.5:1 for small text and 3:1 for large text (WCAG).
- **Uniqueness comes from the mix:** only the VIKO mark, the accent colour and the safe zone are constant. Hook position, type voice, colour field, texture and frame all rotate.
- Faces aren't needed; in business niches they don't reliably help (Search Engine Journal on YouTube data), and we never use photos of real people.
- No single trick wins: in 10,280 YouTube thumbnails, faces, arrows and colours barely separated hits from normal videos (1of10). The concept and clarity do the work.

**Match the cover to the article format:**

| Format | Cover approach | Example hook |
|---|---|---|
| How-to guide | numbered path to an outcome | Brief to live in 5 steps |
| Data/benchmarks | one huge number or a simple chart from our research | 61 of 100 were fresh |
| News explainer | date label plus the consequence | What changes on Jan 15 |
| Comparison | split halves | Retainer or project? |
| Checklist/template | a ticked sheet fragment | 12 checks first |
| Myth-busting | the claim struck through | Post daily (struck) |
| Case breakdown | annotated mock-up or before/after | Not the customer talking |
| Calendar/dates | big date blocks | Plan Q1 now |
| Glossary | dictionary-entry layout | CAC, defined |
| Opinion | big stance line | Built it. Nobody came. |
| Tool roundup | grid of fictional tool tiles | 9 tools, ranked |
| FAQ | one real question in a search bar | What should SEO cost? |
| Mistakes list | a numeral with crossed items | 5 budget leaks |

**Safe zone (from our own CSS, checked 2026-12-28):** insight cards crop to 16:9 from the top, and related cards on mobile crop to 4:3, which removes about 180px from each side of a 1440x810 cover. Keep the VIKO mark, kicker, title and focal object between x=190 and x=1250. Social previews (1.91:1) show the full width, and X can overlay the bottom left, so keep the subtitle short.

**Check before publishing:** make one preview image with the cover at 480px wide, its 4:3 centre crop (x 180 to 1260), and 240px wide. Read it. If the title is cut, or the idea isn't clear at 240px in about a second, redo it. Also compare it with the last 3 covers: neighbouring cards should not share a formula.

## Pick topics that rank and never repeat

1. Read `content-system/topic-log.md` and list every file in `src/insights/posts/`. Never write a topic, angle or main keyword that is already covered or very close to one. Similar titles count as repeats.
2. Rotate formats. Don't use the same format as either of the last 3 entries in the log: how-to guide, data/benchmarks, news explainer, comparison/"X vs Y", checklist/template, myth-busting, case breakdown (public brands only), calendar/dates, glossary/definition, opinion with evidence, "what changed this week", tool roundup, FAQ answer, mistakes list.
3. Rotate subtopics too. Don't use the same subtopic as any of the last 7 entries for that track.
   - **Organic first for Article A.** At least 2 of every 3 Article A entries must be organic or community topics: posting and commenting, AMAs, starting or running a brand subreddit, working with moderators, brand voice, karma and authority, organic lead generation, community-led content. Paid topics (Reddit ads, ad formats, ad costs) only fill the third slot, and only when there is real news or a clear search demand. Check the last 2 Article A log lines: if either was paid, today's Article A must be organic.
4. Choose topics people actively search for now. Look for: news from the last 14 days, questions marketers ask (Google "People also ask", forum threads, LinkedIn posts), upcoming dates, 2027 planning terms, platform changes, and new tool launches. Prefer specific long-tail questions ("how much does X cost in 2027") over broad ones ("marketing tips").
5. "Gossip" means industry news and drama that is publicly reported, such as platform fights, agency moves, viral campaigns and ad controversies. Use reported facts only, cite the source, and never repeat rumours or personal claims about private people.

## Research

- Use web search and fetch. Verify every number, date and quote against a source you opened. Never invent stats, experiences, clients or results.
- Each article needs at least: 4 outbound source links, 1 YouTube video link (a real URL you found), 1 Reddit link (a subreddit or a real thread URL you found), 1 LinkedIn link where you can find a real one, and 2 or more internal links to other `/insights/<slug>/` posts that exist.
- Reddit pages may be blocked to plain fetch. You can link subreddits (https://www.reddit.com/r/NAME/) for communities that you know exist. Only link a specific thread if you found its URL in search results.
- Take only one quote per source, and keep every quote under 15 words. Paraphrase everything else.

## Writing rules (from Elvis's writing guides)

**Randomise everything (Elvis, 2026-12-28).** Before writing, run `python3 content-system/dice.py` and follow the recipe it rolls for each article: opening, voice register (including Reddit-casual about 1 in 4), structure, title pattern, FAQ style, ending, Viko-section style, and the image count, mix and infographic styles. Read `content-system/VARIETY.md` for the options and the list of AI patterns to never use, and log both articles in `content-system/variety-log.md`. Where a rule below names one way of doing something (an opening, a voice), treat it as one option, not the default.

- 1,300 to 2,000 words (longer guides up to 3,000). Plain, direct, friendly. Short paragraphs.
- Open the way the dice say (VARIETY.md), then answer the question within the first two paragraphs. Saying what the article covers is optional; vary how you do it, and never start it with "This guide" twice in a row.
- Every article needs one piece of original research that nobody else has: e.g. run 10 buyer searches through Reddit and log the top results, time when seasonal posts appear, check the rules of 25 subreddits, or use a real Viko campaign from src/case-studies/items/. The Firecrawl provider scrapecreators reddit/search-posts works for Reddit searches (Reddit blocks direct fetches). State the method, date and sample size, and add a caveat paragraph.
- Also add something practical that competing articles lack: a worked calculation, a checklist, a test the reader can run, a comparison table, a local (Kenya/Africa) angle, or a fresh synthesis of conflicting data.
- Banned words: delve, crucial, leverage, robust, landscape, valuable, moreover, ensure/ensuring, seamless, game-changer, unlock, elevate, furthermore, in today's fast-paced, navigate (as a metaphor), realm, tapestry, testament, pivotal.
- Don't use the "not just X but Y" construction. No em dashes or en dashes. Straight quotes only (' and ").
- Disclose caveats. Label examples as examples and assumptions as assumptions.
- Author: Elvis Ochuot. "We" for Viko's views, or "I" when the dice roll the founder voice. Never claim experiences, results or clients that aren't sourced.

## House standard (study these before writing)

Read build-reddit-authority-without-direct-promotion.md, how-to-market-on-reddit-without-getting-banned-the-2026-guide.md and reddit-search-ads-what-we-know-about-the-test-and-how-to-prepare.md in full first. Elvis rejected six articles on 2026-12-25 that ignored this standard (short, news-summary style, black-panel covers, stick-figure memes). Every article must have:

- Named, specific examples (real brands, real threads with URLs, executive quotes with the speaker).
- A YouTube embed, not a plain link: `<div data-youtube-video=""><iframe allowfullscreen="" src="https://www.youtube-nocookie.com/embed/VIDEO_ID?modestbranding=1&amp;rel=1" title="..."></iframe></div>` followed by `<p>Above: ...</p>`.
- At least one link card: `<div class="link-card" data-url="https://vikoredditexperts.com/insights/<slug>/" data-title="..." data-description="..."><a href="...">...</a></div>`, and one callout: `<div class="callout callout--info"><p>...</p></div>`.
- Internal links as full URLs (https://vikoredditexperts.com/insights/<slug>/), 3 or more, to live posts only.
- A "Frequently asked questions" h2 with 3 or 4 h3 questions at the end.
- Article A ends with a natural link to the matching package (/packages/organic/, /packages/ambassador/, /packages/ads/, /packages/audit/, /packages/thread-watch/) and `<div class="article-cta"><a class="btn btn-primary btn-lg" href="/packages/...">...</a></div>`. Article B has no Reddit pitch and no CTA button.
- Before publishing, build the site, serve _site locally, take a full-page Playwright screenshot of the article and look at it. If it doesn't look as good as the three posts above, fix it before publishing.

## File format

`src/insights/posts/<slug>.md`. The slug is the title in lowercase, with non-alphanumerics turned into `-`, cut to 70 characters, and any trailing `-` removed.

```
---
title: '<title, no apostrophes>'
description: <150-160 chars, contains the main keyword>
date: '<today YYYY-MM-DD, Africa/Nairobi>'
category: <one of: Authority, Organic growth, Lead generation, AI search, Community, Reputation, Reddit ads, Strategy, Marketing tips, Marketing news>
author: Elvis Ochuot
thumbnail: /media/uploads/<slug>/<name>-cover.webp
thumbnail_alt: 'Cover graphic: <title>'
draft: false
---
<HTML body: <p>, <h2>, <h3>, <ul>/<ol> with <li><p>..</p></li>, <table><tbody><tr><th><p><strong>..</strong></p></th>..</tr>..</tbody></table>,
<figure><img src="/media/uploads/<slug>/<file>.webp" alt="..."><figcaption>..</figcaption></figure>, <a href>>
```

Article B uses the category "Marketing tips" or "Marketing news". Article A uses one of the other categories.

## Images (up to 10 per article)

Image count and mix are random every article (Elvis, 2026-12-29): `dice.py` rolls a total from 1 to 10, including the cover, and a random split between images we make and real images from sources. One article might have only its cover, another a cover plus 6 screenshots, another 4 made graphics and 5 imported images. Follow the roll. If the sources don't offer enough usable real images, swap the missing ones for made images, or the other way round, and log what you actually used. The total is fully random; the only rule is that it never matches the previous article's total. The exact mix (total, made vs sourced split, cover type and graphic styles) never repeats any of the last 10 articles. The cover is usually made with the cover engine, but about 2 in 5 rolls make it a real sourced image (a screenshot or an imported image). A sourced cover is still cropped to 1440x810 with the focal part inside x=190..1250, gets the VIKO mark and a 2 to 5 word hook added in the house style, is logged in covers-log.md, and never shows a photo of a real person. Sourced images can be:
- **Screenshots of sources:** the Reddit thread, help page, announcement, ad library entry or search result the article is citing. Take them with Firecrawl (`firecrawl_scrape` with formats ["screenshot"], or `screenshotOptions` for a viewport) or with Playwright where the host loads. Crop to the part that matters and blur the usernames of private people (brand and staff accounts can stay).
- **Images imported from sources:** brand and platform newsroom or press-kit images, product shots from official pages, official charts, Creative Commons or public-domain images (Wikimedia Commons), and screenshots that platforms publish in their own docs. Fetch them with `firecrawl_scrape` (formats ["file"] or the page's image URL), convert them to .webp, and save them in `src/media/uploads/<slug>/`.
- **Never:** photos of real people (public figures included), paparazzi or news photos of people, or anything that imitates a brand's own post or account.
- **Every sourced image** gets a figcaption with the source name, a link and the date (for example "Screenshot: r/Wealthsimple, November 30, 2026"), plus alt text that describes what it shows.
- Spread the images through the article next to the paragraph they support, not in one block.

### Made images

Make one cover (1440x810) and as many infographics as the dice roll (1600 wide, height fitted to content, no empty space or clipping). For the original images: no stick figures, crude cartoons or meme templates, and never a dark/black block. Polished original joke graphics are welcome as described in "Memes and relatable humour", and cover styles rotate as described in "Thumbnails: rotate the style". Whatever the style, keep the house look on diagrams: light paper background, "VIKO." mark (top left on covers, bottom right on diagrams), an uppercase accent kicker, Young Serif titles with one accent word in the accent colour (Young Serif has no italic, so never fake one), Instrument Sans for labels and body text, thin dark-bordered cards with small radius, and, for mock-up covers, a small interface mock on the right (search bar, ad card, dashboard tiles, thread card) plus a one-line subtitle at the bottom. `content-system/image-example.py` holds the helpers and the approved example: install `@fontsource/young-serif` and `@fontsource/instrument-sans` in a temp folder and replace FONT_DIR_HERE with its node_modules/@fontsource path. Look at every PNG before publishing (Read it). Fix any overflow, clipping or empty space.

## Checks before publishing

- Run `python3 content-system/check-writing.py src/insights/posts/<slug>.md` on every article (A, B and C). Any FAIL blocks publishing. Fix every WARN unless it comes from a list or table where the pattern is natural, and say so in LESSONS.md.
- Human-voice pass (Elvis, 2027-01-01: every article must read as written by a person). Reread the whole draft once as a reader, not a writer, and rewrite anything that sounds generated: stock openers and closers, even sentence rhythm, every section ending on a tidy summary, hedging filler, vague praise, lists of three everywhere, and claims without a concrete detail (a name, a number, a date, a thread). Each section should contain something only this article has: our own research, a real example or a specific opinion. Never invent experiences to sound human.
- Quality bar: the article must meet the house standard (PLAYBOOK, "House standard") and the full-page screenshot must look as good as the three reference posts. Track C is held to exactly the same bar as A and B.
- Check word count. Every internal link must point to an existing post with draft: false.
- `npm ci && npm run build` must succeed.
- Append both entries to `content-system/topic-log.md`: date | track (A/B) | slug | format | subtopic | main keyword.

## Publish

Append this run's lessons to `content-system/LESSONS.md` first. Commit to `main` with a message like "Daily articles YYYY-MM-DD: <slug A>, <slug B>", then push. GitHub Actions deploys the site. Check the deploy with `gh run list -L 1`, and fetch one live URL.

## Track C: one real Reddit question, answered (Elvis, 2027-01-01)

Elvis asked for a third article every day that fully answers one real question people asked on Reddit, using the exact question as the title, reading the thread's comments for concerns and building the answer from them, with the dice deciding everything else. It is published by its own daily scheduled task in the evening (Nairobi), after both A/B runs.

1. **Once a day.** If `content-system/questions-log.md` already has a line dated today (Africa/Nairobi), stop. Track C logs only to questions-log.md, variety-log.md and covers-log.md, never to topic-log.md, because the A/B runs count today's lines in topic-log.md.
2. **Refresh the bank first.** Run 3 or 4 Reddit searches (Firecrawl `scrapecreators` `reddit/search-posts`, timeframe week or month) on Reddit marketing questions: promotion without bans, brand accounts, subreddits, Reddit ads, leads, AI search, reputation, agencies. Append every new real question (a title that is a question, about marketing on Reddit, not already in the bank) to `content-system/QUESTIONS.md` as `open`, with subreddit, date, comments, thread URL and a blog angle.
2b. **Stay inside Viko's services.** Only questions that map to something Viko offers qualify: organic Reddit marketing and brand accounts (/packages/organic/), ambassador and community programmes (/packages/ambassador/), Reddit ads (/packages/ads/), Reddit audits and account problems (/packages/audit/), thread monitoring and reputation (/packages/thread-watch/), plus Reddit's role in SEO and AI search. Write the matching package next to each new bank entry. Skip anything outside these (general job, tech or non-Reddit questions), even if it is in the bank.
2c. **Fresh bread.** Search the last week first, then the last month. Each article must cite at least one source or thread from the last 30 days, and its research is done fresh that day: the thread and comments come from that morning's research file (Daily Reddit research run), re-check every fact, figure and Reddit rule against sources opened in this run, never from earlier articles.
3. **Pick the question.** Choose the `open` question with the most comments whose theme differs from the last 2 Track C lines and that no existing post already answers (check `src/insights/posts/` and topic-log.md). A question from the last 14 days with more comments beats an older one.
4. **Read the thread and every comment** (scrapecreators Reddit post comments capability; find it with `alexandria_library_search` if unsure). List every concern, objection, doubt, wrong assumption and good suggestion the commenters raise. The article answers the question directly in the first two paragraphs, then addresses each listed concern by name, paraphrased, with at most one short quote (under 15 words) and no usernames of private people. Say what the thread got right and where it was wrong, with sources.
5. **Title = the exact question**, word for word as posted (keep its capitalisation and punctuation; in the YAML title, write an apostrophe as two single quotes). The slug follows the normal slug rule. The source thread is always one of the Reddit links.
6. **Dice.** Run `python3 content-system/dice.py` and follow Article 1's rolls, except: the format is always "one real question, answered" and the title pattern roll is ignored. Everything else rolls as usual (opening, voice, structure, length, sections, elements, links, images, FAQ, memes). Track C is a Reddit topic, so it ends with an honest Viko section and CTA as the dice place them.
7. **Everything that never rolls still applies:** verified facts, at least 4 outbound sources, banned words, image craft, checks, build, commit, push, deploy check and lessons.
8. **Log:** mark the question `used YYYY-MM-DD <slug>` in QUESTIONS.md, append a line to questions-log.md (date | slug | exact question | thread | concerns answered | cover), and add the variety-log and covers-log lines.
