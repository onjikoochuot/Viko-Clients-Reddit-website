# Cover engine: a new cover idea every day

Goal (Elvis, 2026-12-28): thousands of very different covers, each a new idea, fresh every day like bread, and as good as the best thumbnails anywhere. Elvis's rule: no single template or method. A mix looks human; one template looks generic. Only three things stay fixed: the VIKO mark, the red-orange accent (#c4421f) somewhere on every cover, and the safe zone x=190..1250. Type, layout, colour, texture and idea all change from cover to cover.

## How it works every run

1. Run `python3 content-system/cover-pick.py <article-format> 3`. It prints 3 random combinations of the six axes below, skipping anything too close to the last 12 covers in `covers-log.md`.
2. For each combination, write one concept in one line: the article's core tension, shown through that frame and object. Example: frame "warning label", object "receipt", tension "ad spend wasted" gives a receipt with a pharmacy-style warning: "May cause budget loss."
3. Score each concept 1 to 5 on: one-second clarity at 240px, surprise (would a marketer screenshot it?), truth (does it match the article?), craft (can we build it beautifully in HTML/SVG?), freshness (unlike anything in the log). Build the best one if it scores 20 or more out of 25. If none does, pick 3 more.
4. Build it, check it at 480px, in the 4:3 crop and at 240px (PLAYBOOK, Cover craft), then append a line to `covers-log.md`.
5. Once a month, invent one brand-new frame and add it to the list below, so the system keeps growing.

The axes below give 26 x 40 x 10 x 8 x 6 x 5 x 10 = about 25 million combinations before any idea is even written. Even at 2 covers a day, the picker never needs to repeat a close combination.

## Axis 1: frame (the idea format)

1. One big object
2. Scale contrast (tiny cause, huge effect)
3. Fusion (two objects merged)
4. Replacement (familiar scene, one part swapped)
5. Before/after split
6. Annotated mock-up (callouts, sticky notes, red pen)
7. Ignored vs alive (faded items vs one bright item)
8. Data as hero (one huge real number or chart)
9. Typographic (the hook is the image)
10. Odd one out (grid of sameness, one different)
11. Impossible object (a funnel that leaks upward, a ladder with no rungs)
12. Cutaway/x-ray (the inside of a thing)
13. Three-panel sequence (comic-strip beats, no characters: objects only)
14. Map or floor plan (routes, rooms, "you are here")
15. Visual pun (literal reading of a phrase)
16. Tiny world diorama (a small scene on a desk)
17. Receipt or invoice
18. Game UI (progress bar, achievement unlocked, level select)
19. Museum label (an object on a plinth with a placard)
20. Warning label or packaging (ingredients, dosage, "contains")
21. Weather forecast (sunny leads, storm of complaints)
22. Scoreboard or league table
23. Recipe card
24. Fictional newspaper front page or headline
25. Report card or exam paper with red marks
26. Product box or price tag

## Axis 2: object family

phone, browser window, chat bubble, search bar, sticky note, receipt, envelope, calendar page, stopwatch, hourglass, trophy, medal, ladder, bridge, seedling, cactus, key, padlock, map pin, ticket stub, coin stack, piggy bank, bar chart, dice, traffic light, compass, thermometer, battery, tape measure, balance scale, magnet, fishing hook, umbrella, paper plane, lifebuoy, ice cube, matchstick, rubber stamp, megaphone, funnel

Banned as tired cliches: lightbulb, handshake, rocket, chess pieces, puzzle pieces, target with arrow, gears, stock-photo people.

## Axis 3: composition

centred hero, extreme close-up crop, repeating grid, strong diagonal, stack or pile, left/right split, frame within a frame, exploded view, overhead flat lay, tilted collage

## Axis 4: treatment (all built in HTML/CSS/SVG)

flat paper cut (layered shapes with soft shadows), fine line drawing (2px ink strokes), soft 3D (CSS gradients and shadows), taped collage (paper scraps, tape strips), halftone print (dot pattern fills), blueprint lines on paper, ink stamp, frosted glass cards

## Axis 5: colour field

paper (#f6f4ef), accent tint (#fbefe9), full accent field (#c4421f with paper-coloured type, at most 1 in 5 covers), two-tone ink on paper, paper with sticky-note yellow (#ffe9a8), paper with sage (#dfe6d6), paper with sky (#dce7ef)

The accent appears on every cover. A second colour is allowed when the object needs it. Never a dark or black block.

## Axis 6: hook placement

left stack, on the object, the hook is the object, bottom band, inside a speech bubble or label

## Axis 7: type voice

Young Serif (warm, bookish), Fraunces (soft, retro), Gloock (sharp magazine), DM Serif Display (classic headline), Instrument Serif (elegant, use large only), Bricolage Grotesque (cheeky, inky), Unbounded (wide, loud), Syne (odd, artsy), Familjen Grotesk (crisp, direct)

All free (OFL) and on npm as @fontsource/<id>. Pick the voice that suits the idea, not habit. Young Serif is the home voice, but no voice may appear on more than 2 of any 5 covers in a row.

Caveat (handwritten) is for sticky notes and annotations only, never the whole hook.

Pair any of these with one plain label face: Instrument Sans, Hanken Grotesk, Space Grotesk, Gabarito or IBM Plex Mono (for code, files and data). Numbers go in the label face if the display face has old-style numerals (Young Serif does).

## Rules that never change

- Hook of 2 to 5 words that adds to the title (PLAYBOOK, Cover craft). Numbers in Instrument Sans.
- Fictional names only in mock-ups, with a small "Illustration" label. No real people, logos or copyrighted characters.
- "Close to a past cover" means sharing the frame, or sharing 3 of the other 5 axes, with any of the last 12 covers. The picker enforces this; you also judge it by eye.
- Highest rated means tested: the monthly review should compare insight-card clicks per cover where analytics allow, note which frames did best, and use them a little more often without repeating ideas.
