# Lecture 3 scaffolded, Version 4 (A and B)

Source: `drive_scaffolded/Neuroethology_Lecture3_FA2026_V2_SCAFFOLDED.pptx` (60 slides, branch `claude/festive-keller-lewmhk`).

Lecture 3 goes straight to the approved V4 structure used for Lectures 1 and 2:

- **Version A:** every content slide has **3 main bullets**. Each main bullet teaches in at least two full sentences and has one or more teaching sub-bullets.
- **Version B:** the same text as paragraphs.
- **Fonts and fill:** fonts are fixed (A main 14 pt, sub 13.5 pt; B 15.5 pt). Boxes are filled with text, not font changes.
- **Text box width:** in this deck the figures start at 6.71 in, so the text box is narrower (`BOXW=5532120` EMU) to keep text clear of every figure.
- **Rendered fill:** A 0.90–1.01, B 0.92–1.01.
- **Writing:** no limitation wording, analogies, metacommentary, method narration or summary closers. Bold terms use the deck's title color (#A3162E).
- **Check:** `check_v4.py` found 0 style issues and 0 near-duplicate sentences across 785 sentences.
- **Unchanged:** figures, captions, footers, the title slide and the slide count. Slides 54, 57 and 58 were retitled.
- **Build fix:** the caption pattern in `build_ab.py` now accepts years with a letter, such as "(2000b)". Without it, the Levi & Camhi captions would have been deleted.

Fact-checked against the papers as the slides were written; see `FACTCHECK_V4.md`. Build with `build/rbuild.sh` (set `BOLDC=A3162E`).
