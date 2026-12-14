# Lecture 2 scaffolded, Version 2 (A and B)

Source: `drive_scaffolded/Neuroethology_Lecture2_FA2026_V2_SCAFFOLDED.pptx` (60 slides, branch `claude/festive-keller-lewmhk`).

- **Version A**: one text box per content slide; three bullets, each a full-sentence lead with a sub-bullet of supporting sentences.
- **Version B**: the same text as three paragraphs.

Written in the Lecture 1 Version 2 style: every sentence leads into the next; no limitation or caveat wording, no analogies, no metacommentary. Speaker notes are the matching teaching transcript plus the original references. Figures, captions (including the Bukhari et al. captions on slides 52–59), footers, title slide and slide count are unchanged. Slide titles 15, 19, 22, 27, 32 and 36 were reworded to remove limitation wording; Key takeaways rewritten. Bold terms use the deck's title color (#2F4A6D).

Rebuild: `cd build && SRC=<source deck> DATA=l2.json LEC=2 BOLD=2F4A6D CONTENT=content_l2_v2 SUFFIX=_V2 python3 build_ab.py`.

## Version 3 (`Neuroethology_Lecture2_Scaffolded_V3_Version_A/B.pptx`)

Content-first rewrite. Every sentence teaches the biology (the behavior, the animal, the brain, the mechanism); each study appears as a short clause of evidence. No method walkthroughs, no evidence-logic sentences ("this design tests", "measured which features"), no wrap-up/"bringing it together" closers, no limitations. More slide titles reworded to teach content (see TITLES in `content_l2_v3.py`). Build: `cd build && SRC=<source deck> DATA=l2.json LEC=2 BOLD=2F4A6D CONTENT=content_l2_v3 SUFFIX=_V3 python3 build_ab.py`. V2 files are kept for comparison.
