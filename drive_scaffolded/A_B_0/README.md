# Lecture 0 scaffolded, Version 4 (A and B): introductory survey

Source: the instructor's uploaded `Neuroethology_Lecture0_Scaffolded_Version_A/B_Embedded.pptx` (60 slides, 20 embedded article videos).

I replaced only the teaching text, as requested; every image, video, credit, slide title and slide position is unchanged. Lecture 0 is written as an **introductory overview**: simpler sentences, terms defined as they come up, and no deep dives into individual experiments. It follows four parts:

1. **Part I, slides 2–15:** the diversity of animal behavior and what distinguishes neuroethology from neuroscience, ethology, behavioral ecology, comparative psychology and animal cognition. Behaviors covered: camouflage, vocal learning, echolocation, communication, electroreception and navigation.
2. **Part II, slides 16–34:** history. Darwin (1859–1872), von Uexküll's Umwelt, Pavlov, von Frisch, Lorenz, Tinbergen and the four questions, Hodgkin and Huxley, Bullock, the 1973 Nobel Prize, and the founding of the International Society for Neuroethology in 1981.
3. **Part III, slides 35–46:** how neuroscience and ethology came together. Topics: natural environments, many species and convergence, model systems, lab versus field, what behavior reveals about the brain, and what animals teach us about humans.
4. **Part IV, slides 47–59:** a preview of modern methods: neural recordings, computational neuroethology, neural manipulation and field neuroethology.

Several slides point ahead to later lectures: zebra finch song, bats and moths, wasp navigation, sticklebacks, goose egg rolling and Hodgkin–Huxley.

**Format:**
- **Version A:** 3 main bullets per slide, each with sub-bullets.
- **Version B:** the same text as paragraphs.
- **Fonts:** fixed (A 14/13.5 pt, B 15.5 pt).
- **Fill:** rendered fill is A 0.90–1.00 and B 0.92–1.01.
- **Bold color:** the deck's #334452.
- **Checks:** 0 style issues and 0 near-duplicate sentences across 849 sentences.

The earlier, more detailed draft of this lecture is kept in `build/detailed_draft/` for reference.

**Build:** run `build/rbuild.sh`. It uses `trim.py` with the per-slide counts in `drops.json`, which came from render-based fill iteration.

The two decks (about 124 MB each) are not in the repo: GitHub refused them because the repository has used up its Git LFS storage quota. They were delivered directly in the session. Rebuild them from the uploaded source decks with `build/rbuild.sh`.

## Lecture 0 Overview, Version 4 (35 slides)

Source: the instructor's uploaded `Neuroethology_Lecture0_Overview_Version_A/B.pptx` (title, 33 content slides and Key takeaways, with 20 embedded media files).

I rewrote only the teaching text and the six takeaways; images, videos, credits and titles are unchanged. The text follows the same introductory rules as the 60-slide version, and the V4 format:
- 3 main bullets per slide, each with sub-bullets.
- Fixed fonts (A 14/13.5 pt, B 15.5 pt), replacing the source deck's 19.5/18 pt.
- Rendered fill: A 0.91–1.00 and B 0.92–1.01.
- 0 style issues and 0 near-duplicate sentences across 497 sentences.

The decks were delivered directly in the session; they are not in the repo because of the Git LFS quota. Rebuild them with `overview_build/rbuild.sh` from the uploaded source decks. The build script now updates the takeaways on the deck's last slide, whatever the slide count.

## Lecture 000, 55-slide version, Version 4

Source: the instructor's uploaded `Neuroethology_Lecture000_FA2026_Scaffolded_55_Version_A/B.pptx` (title, 53 content slides and 5 Key takeaways, with 20 embedded media files).

Only the teaching text and the takeaways were rewritten; images, videos, credits, titles and the takeaway subtitle are unchanged. The text uses the same introductory V4 rules: 3 teaching main bullets with sub-bullets in A, the same text as paragraphs in B, fixed fonts (A 14/13.5 pt, B 15.5 pt), and rendered fill of A 0.90–1.00 and B 0.92–1.01. The check found 0 style issues and 0 near-duplicate sentences across 745 sentences.

Corrections to the source text:
- The 1963 coiners of "neuroethology" are **Jerram L. Brown** and Richard W. Hunsperger; the source had "S. L. Brown".
- After the Second World War, Tinbergen worked in **Leiden** first and moved to Oxford in 1949; the source gave the reverse order.
- The supernormal example now uses Tinbergen's documented **red rod with white bands**.
- Unverified details were left out: a specific claim about Mayr later renaming "ultimate", the bilirubin example, and the "nine levels" scheme.

The decks were delivered in the session; they are not committed because of the Git LFS quota. Rebuild them with `lecture000_55_build/rbuild.sh`.
