# Viko daily publishing playbook

Every day, two articles are published to vikoredditexperts.com:

- **Article A (Reddit):** Reddit marketing, Reddit ads, Reddit and SEO/AI search, subreddit rules, community building, Reddit news.
- **Article B (general marketing):** useful to any marketer, with no Reddit pitch. Examples: email, SEO, AI tools, LinkedIn, TikTok, YouTube, copywriting, pricing pages, analytics, branding, ad platform news, marketing industry news, campaign breakdowns, memes and culture, career advice for marketers, small-business marketing, Africa and Kenya marketing. Mention Reddit at most once, and only if it fits naturally.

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

- 750 to 1,100 words. Plain, direct, friendly. Short paragraphs. Answer the search question in the first two sentences.
- Every article must add something new that competing articles lack: a worked calculation, a checklist, a test the reader can run, a comparison table, a local (Kenya/Africa) angle, or a fresh synthesis of conflicting data.
- Banned words: delve, crucial, leverage, robust, landscape, valuable, moreover, ensure/ensuring, seamless, game-changer, unlock, elevate, furthermore, in today's fast-paced, navigate (as a metaphor), realm, tapestry, testament, pivotal.
- Don't use the "not just X but Y" construction. No em dashes or en dashes. Straight quotes only (' and ").
- Disclose caveats. Label examples as examples and assumptions as assumptions.
- Author: Elvis Ochuot. First person plural ("we") is fine for Viko's views. Never claim experiences, results or clients that aren't sourced.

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

Make a cover, one chart or diagram, and one original cartoon or meme. Never use copyrighted meme templates, characters, logos or photos of real people. Render HTML/SVG with headless google-chrome at 1600x900 and save as .webp in `src/media/uploads/<slug>/`. `content-system/image-example.py` is a working example to adapt. Fonts come from npm `@fontsource/newsreader` and `@fontsource/inter`, installed in a temp folder, with FONT_DIR_HERE replaced by the path. Brand colours: paper #f6f4ef, ink #1d1b17, accent #d94d2b, muted #5a5448, line #d9d4ca, card #fffefa, red #b93b20, green #2f6b4f. Look at each image before publishing (Read the PNG). Fix any text that overflows or is clipped.

## Checks before publishing

- Scan for banned words, em/en dashes and curly quotes. The result must be zero.
- Check word count. Every internal link must point to an existing post.
- `npm ci && npm run build` must succeed.
- Append both entries to `content-system/topic-log.md`: date | track (A/B) | slug | format | subtopic | main keyword.

## Publish

Commit to `main` with a message like "Daily articles YYYY-MM-DD: <slug A>, <slug B>", then push. GitHub Actions deploys the site. Check the deploy with `gh run list -L 1`, and fetch one live URL.
