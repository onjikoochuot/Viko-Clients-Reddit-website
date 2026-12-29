# Variety engine: random in everything, predictable in nothing

Elvis's rule (2026-12-28): randomise both across articles and within each article. Never follow a template or AI patterns. Stay unpredictable, in a good way: every choice still has to serve the reader and the facts.

Every run: `python3 content-system/dice.py` rolls a recipe for Article A and Article B, avoiding what the last 6 logged articles used (`variety-log.md`). Follow the recipe, then append one line per article to `variety-log.md`. Covers are rolled separately with `cover-pick.py` (COVER-ENGINE.md).

The house standards in PLAYBOOK.md still apply (facts verified, sources, YouTube embed, link card, callout, FAQ, internal links, Viko section on A). The dice decide how they look and where they sit, not whether they exist.

## What gets rolled

**Opening:** a real thread quoted in its own words | a number that sounds wrong but is true | a dated moment ("At 9:14 on Tuesday...") | a confession from our own work | a question a client actually asked us | a short dialogue | a myth stated as if true, then flipped | the answer first, in one blunt line | a mini story with a twist | a list of 3 quick facts

**Voice register:**
- plain professional (clear, calm, expert)
- founder talking (first person "I", Elvis's view, a bit opinionated)
- Reddit casual (how people actually write on Reddit: "tbh", "ngl", "IMO", "this", "username checks out", short punchy lines, a lowercase aside or two). Use for a whole article about 1 time in 4, or for one section. Keep facts exact and skip slang that would confuse non-Reddit readers.
- story-led (narrative, scenes, a protagonist who is a public brand or a fictional example labelled as such)
- blunt and punchy (short sentences, strong verbs, no hedging beyond the facts)
- teacher (patient, worked examples, "try this now")

**Structure:** classic sections | numbered countdown | Q&A all the way through | timeline | then vs now | myth/fact pairs | a single case told in acts | "if you only read one section" up top, then depth | a decision tree in prose | a letter to the reader | a field guide (spot it, why it happens, what to do)

**Title pattern (no colon in more than 1 of 3 titles):** a plain question | a blunt statement | a number + promise | "Why X..." | "The X nobody talks about" | "We checked/tested X" | "What X means for Y" | a quote from the story | "X vs Y" | a how-to without "How to" | a colon title

**Section rhythm:** mix section lengths on purpose (one 60-word section next to a 400-word one). Mix forms inside the article: a paragraph run, then a table, then a 3-line list, then a quote, then a one-sentence section. Never give every section the same shape.

**Inside-article images:** the number and mix are rolled (1 to 10 in total, made and sourced). Made infographics in one article must each use a different style from this list, and neither may copy the cover's frame: stat cards | timeline | annotated screenshot-style mock-up | comparison split | flowchart | ranked bar chart | quote card | checklist sheet | map or route | before/after | comic-style 3 panels with objects | table as a designed card | a joke graphic. Fonts and colour fields for infographics can rotate too (COVER-ENGINE.md, axes 5 and 7), as long as text stays readable.

**FAQ style:** classic Q then A | questions real people posted (quote the thread) | rapid-fire one-liners | "questions clients asked us this month" (only if real; otherwise skip this style)

**Ending (B, and A before the Viko section):** one-line takeaway | a test to run tomorrow | a prediction with a date | an open question to the reader | a callback to the opening | a "what we'd do" list

**Viko section on A (still 150 to 250 words, still honest):** step-by-step plan | week-one/month-one diary | "who this is for and who it isn't" first | a short checklist we'd run | a mini case from src/case-studies/items/ when one fits

## AI patterns to never use

- Openers: "In today's...", "In the ever-evolving...", "Picture this", "Let's dive in", "Here's the thing", "Imagine a world".
- "It's not X, it's Y" and "not just X but Y" (any form).
- Groups of three adjectives or three parallel clauses, again and again.
- Every section ending with a tidy summary sentence.
- "Whether you're a X or a Y..."
- Headings that are all "How to...", or all questions, or all gerunds.
- Words: delve, crucial, leverage, robust, landscape, valuable, moreover, ensure, seamless, game-changer, unlock, elevate, furthermore, navigate, realm, tapestry, testament, pivotal, harness, empower, foster, streamline, cutting-edge, ever-evolving, in conclusion, ultimately, at the end of the day.
- Balanced "on one hand / on the other hand" when the evidence clearly leans one way. Say which way it leans.
- Fake specificity: invented numbers, invented clients, invented quotes. Unpredictable never means untrue.
- Emojis in headings, rhetorical questions stacked in a row, and the word "journey".

## Check before publishing

Read the first sentence of every section aloud in a row. If two start the same way, or the list sounds like a template, rewrite. Compare with the last 3 articles in `variety-log.md`: if a reader could swap the openings and not notice, change it.
