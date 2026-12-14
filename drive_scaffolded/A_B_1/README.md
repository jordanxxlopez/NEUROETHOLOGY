# Lecture 1 scaffolded, Version A and Version B

Source: `drive_scaffolded/Neuroethology_Lecture1_FA2026_V2_SCAFFOLDED.pptx` (60 slides, branch `claude/festive-keller-lewmhk`).

- **Version A**: one text box per content slide; three bullets, each a full-sentence lead with a sub-bullet of supporting sentences (Lecture 6–10 A/B layout).
- **Version B**: the same text as three paragraphs.

Every content slide (2–59) was rewritten: no limitation or caveat wording, no analogies, no metacommentary, every point teaches source content. Speaker notes are the matching teaching transcript plus the original references. Figures, captions, footers, title slide and slide count are unchanged except: slide 4's figure moved into the right column; slide titles 21, 53, 54, 55 and 59 reworded to remove limitation wording; Key takeaways rewritten.

Rebuild: `cd build && python3 build_ab.py` (needs the source deck as `L1S.pptx` and `l1.json` from the extraction step). `check_text.py` scans the text for banned wording.

## Version 2 (`Neuroethology_Lecture1_Scaffolded_V2_Version_A/B.pptx`)

Same facts, titles, figures and layout as Version 1, rewritten so every sentence leads into the next: each supporting sentence picks up the previous one, and each bullet follows from the one before it. Build with `CONTENT=content_l1_v2 SUFFIX=_V2 python3 build_ab.py`.
