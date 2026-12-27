# Viko daily publishing playbook

Every day, two articles are published to vikoredditexperts.com:

- **Article A (Reddit):** Reddit marketing, Reddit ads, Reddit and SEO/AI search, subreddit rules, community building, Reddit news.
- **Article B (general marketing):** useful to any marketer, with no Reddit pitch. Examples: email, SEO, AI tools, LinkedIn, TikTok, YouTube, copywriting, pricing pages, analytics, branding, ad platform news, marketing industry news, campaign breakdowns, memes and culture, career advice for marketers, small-business marketing, Africa and Kenya marketing. Mention Reddit at most once, and only if it fits naturally.

## Daily trend scan (do this first, every run)

Every article must come from what is happening now, not from a fixed list. Before picking topics, spend the first part of the run on a fresh scan and save it as `content-system/scans/YYYY-MM-DD.md` (topic, source link, why it is hot):

1. **What's hot on Reddit today.** Use Firecrawl `alexandria_library_read` with provider `scrapecreators`, capability `reddit/subreddit-posts` (sort hot or top, timeframe day or week) and `reddit/search-posts` (timeframe day or week, trim true). Check at least: r/marketing, r/socialmedia, r/digital_marketing, r/SEO, r/PPC, r/RedditAds, r/redditstock, r/ModSupport, r/entrepreneur, r/smallbusiness, plus r/kenya for local angles. Note posts with unusual comment counts, complaints, platform changes and viral campaigns.
2. **Marketing news from the last 72 hours.** Web search for platform updates (Reddit, Google, Meta, TikTok, LinkedIn, YouTube, X, OpenAI), ad industry news, agency moves, viral campaigns and controversies. Use dated sources only.
3. **Search demand.** Check Google "People also ask" and autocomplete for the two strongest candidates.

Then pick Article A and Article B from the scan. Prefer a story from the last 72 hours with clear search interest. Use an evergreen topic only if nothing fresh fits, and even then hook it to something from the scan. Each article must mention at least one item from that day's scan, with its date.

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

- 1,300 to 2,000 words (longer guides up to 3,000). Plain, direct, friendly. Short paragraphs.
- Open with a concrete scene from the reader's world (a real thread, a real date, a moment they recognise), then answer the question within the first two paragraphs and say what the article covers ("This guide...").
- Every article needs one piece of original research that nobody else has: e.g. run 10 buyer searches through Reddit and log the top results, time when seasonal posts appear, check the rules of 25 subreddits, or use a real Viko campaign from src/case-studies/items/. The Firecrawl provider scrapecreators reddit/search-posts works for Reddit searches (Reddit blocks direct fetches). State the method, date and sample size, and add a caveat paragraph.
- Also add something practical that competing articles lack: a worked calculation, a checklist, a test the reader can run, a comparison table, a local (Kenya/Africa) angle, or a fresh synthesis of conflicting data.
- Banned words: delve, crucial, leverage, robust, landscape, valuable, moreover, ensure/ensuring, seamless, game-changer, unlock, elevate, furthermore, in today's fast-paced, navigate (as a metaphor), realm, tapestry, testament, pivotal.
- Don't use the "not just X but Y" construction. No em dashes or en dashes. Straight quotes only (' and ").
- Disclose caveats. Label examples as examples and assumptions as assumptions.
- Author: Elvis Ochuot. First person plural ("we") is fine for Viko's views. Never claim experiences, results or clients that aren't sourced.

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

## Images (3 per article, original only)

Make one cover (1440x810) and two infographics (1600 wide, height fitted to content, no empty space or clipping). No cartoons, stick figures or memes, and never a dark/black block. Match the style of the existing covers and diagrams exactly: light paper background, "VIKO." mark (top left on covers, bottom right on diagrams), an uppercase accent kicker, Newsreader weight 500 (not bold) titles with one italic accent word, thin dark-bordered cards with small radius, and on covers a small interface mock on the right (search bar, ad card, dashboard tiles, thread card) plus a one-line subtitle at the bottom. `content-system/image-example.py` holds the helpers and the approved example: install `@fontsource/newsreader` and `@fontsource/inter` in a temp folder and replace FONT_DIR_HERE with its node_modules/@fontsource path. Look at every PNG before publishing (Read it). Fix any overflow, clipping or empty space.

## Checks before publishing

- Scan for banned words, em/en dashes and curly quotes. The result must be zero.
- Check word count. Every internal link must point to an existing post with draft: false.
- `npm ci && npm run build` must succeed.
- Append both entries to `content-system/topic-log.md`: date | track (A/B) | slug | format | subtopic | main keyword.

## Publish

Commit to `main` with a message like "Daily articles YYYY-MM-DD: <slug A>, <slug B>", then push. GitHub Actions deploys the site. Check the deploy with `gh run list -L 1`, and fetch one live URL.
