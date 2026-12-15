# Lecture 1 scaffolded, Version A and Version B

Source: `drive_scaffolded/Neuroethology_Lecture1_FA2026_V2_SCAFFOLDED.pptx` (60 slides, branch `claude/festive-keller-lewmhk`).

- **Version A**: one text box per content slide; three bullets, each a full-sentence lead with a sub-bullet of supporting sentences (Lecture 6–10 A/B layout).
- **Version B**: the same text as three paragraphs.

Every content slide (2–59) was rewritten: no limitation or caveat wording, no analogies, no metacommentary, every point teaches source content. Speaker notes are the matching teaching transcript plus the original references. Figures, captions, footers, title slide and slide count are unchanged except: slide 4's figure moved into the right column; slide titles 21, 53, 54, 55 and 59 reworded to remove limitation wording; Key takeaways rewritten.

Rebuild: `cd build && python3 build_ab.py` (needs the source deck as `L1S.pptx` and `l1.json` from the extraction step). `check_text.py` scans the text for banned wording.

## Version 2 (`Neuroethology_Lecture1_Scaffolded_V2_Version_A/B.pptx`)

Same facts, titles, figures and layout as Version 1, rewritten so every sentence leads into the next: each supporting sentence picks up the previous one, and each bullet follows from the one before it. Build with `CONTENT=content_l1_v2 SUFFIX=_V2 python3 build_ab.py`.

## Version 3 (`Neuroethology_Lecture1_Scaffolded_V3_Version_A/B.pptx`)

Content-first rewrite at full paragraph length (about 5-7 lines, average ~70 words), matching Lecture 2 Version 3. Every sentence teaches the biology (behavior, animal, brain, mechanism); each study is cited in a short clause. No method walkthroughs, no evidence-logic or wrap-up sentences, no limitations. Slide titles 21, 23, 24, 42, 53, 54, 55 and 59 reworded to teach content. The teaching text lives in `content_l1_v3a.py` (slides 2-30) and `content_l1_v3b.py` (31-59); `content_l1_v3full.py` adds a sentence per paragraph to reach full length; `content_l1_v3final.py` is the result after trimming to fit 14-15 pt. Build: `cd build && HFRAC=0.975 SRC=<source deck> DATA=l1.json LEC=1 BOLD=16181D CONTENT=content_l1_v3final SUFFIX=_V3 python3 build_ab.py`. V1/V2 files kept for comparison.
