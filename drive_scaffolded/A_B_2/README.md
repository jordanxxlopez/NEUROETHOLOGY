# Lecture 2 scaffolded, Version 2 (A and B)

Source: `drive_scaffolded/Neuroethology_Lecture2_FA2026_V2_SCAFFOLDED.pptx` (60 slides, branch `claude/festive-keller-lewmhk`).

- **Version A**: one text box per content slide; three bullets, each a full-sentence lead with a sub-bullet of supporting sentences.
- **Version B**: the same text as three paragraphs.

Written in the Lecture 1 Version 2 style: every sentence leads into the next; no limitation or caveat wording, no analogies, no metacommentary. Speaker notes are the matching teaching transcript plus the original references. Figures, captions (including the Bukhari et al. captions on slides 52–59), footers, title slide and slide count are unchanged. Slide titles 15, 19, 22, 27, 32 and 36 were reworded to remove limitation wording; Key takeaways rewritten. Bold terms use the deck's title color (#2F4A6D).

Rebuild: `cd build && SRC=<source deck> DATA=l2.json LEC=2 BOLD=2F4A6D CONTENT=content_l2_v2 SUFFIX=_V2 python3 build_ab.py`.

## Version 3 (`Neuroethology_Lecture2_Scaffolded_V3_Version_A/B.pptx`)

Content-first rewrite. Every sentence teaches the biology (the behavior, the animal, the brain, the mechanism); each study appears as a short clause of evidence. No method walkthroughs, no evidence-logic sentences ("this design tests", "measured which features"), no wrap-up/"bringing it together" closers, no limitations. More slide titles reworded to teach content (see TITLES in `content_l2_v3.py`). Build: `cd build && SRC=<source deck> DATA=l2.json LEC=2 BOLD=2F4A6D CONTENT=content_l2_v3 SUFFIX=_V3 python3 build_ab.py`. V2 files are kept for comparison.

### Version 3 update: full-length paragraphs
Each paragraph is back to the 5-7 line rule (average about 72 words, roughly 6 lines at 14-15 pt) so the text box is full, using added teaching content (mechanisms, biology of the animal, related classic findings), not filler. `content_l2_v3full.py` holds the additions; `content_l2_v3final.py` is the final text after trimming any slide that would drop below 14 pt. Build with `HFRAC=0.975 ... CONTENT=content_l2_v3final SUFFIX=_V3`.

## Version 4 (`Neuroethology_Lecture2_Scaffolded_V4_Version_A/B.pptx`)

Same structure as Lecture 1 V4. Each content slide has **3 main bullets**. Every main bullet teaches in at least two full sentences and has one or more teaching sub-bullets. Version B is the same text as paragraphs. Fonts are fixed: A main 14 pt, sub 13.5 pt; B 15.5 pt. Boxes are filled with text, not font changes. Rendered fill is A 0.90–1.00 and B 0.92–1.01 of the box, with no footer overlap. The deck has more bolding than V3.

There is no limitation wording, analogy, metacommentary, method narration or summary closer. `check_v4.py` checks style (`tools/style_rules.py`), structure and repeated sentences: 0 issues and 0 near-duplicate sentences across 768 sentences.

Fact-checked against James & Bell (2021) and Bukhari et al. (2017) as the slides were written; see `FACTCHECK_V4.md`. Slide 53 was retitled. All other titles are unchanged from V3.

Build: `build/rbuild.sh`. It freezes `c4_tune.py` (chunks `c4_1`–`c4_4` plus fact-check and fill edits) into `content_l2_v4final.py`, builds both versions, renders them and reports the fill.
