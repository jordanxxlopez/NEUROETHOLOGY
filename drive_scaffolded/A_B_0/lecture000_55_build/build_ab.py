"""Build Lecture 1 scaffolded Version A (bullets + sub-bullets) and Version B (paragraphs)
from the 60-slide V2 scaffolded deck and content_l1.py."""
import copy, json, os, re, sys
from lxml import etree
from pptx import Presentation
from pptx.util import Pt, Emu
from PIL import ImageFont
import os, importlib
_c = importlib.import_module(os.environ.get('CONTENT', 'content_l1'))
S, TITLES, TAKEAWAYS = _c.S, _c.TITLES, _c.TAKEAWAYS
SUFFIX = os.environ.get('SUFFIX', '')

SRC = os.environ.get("SRC", "L1S.pptx")
LEC = os.environ.get("LEC", "1")
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
BODY_COLOR, BOLD_COLOR = "000000", os.environ.get("BOLD", "16181D")
BOX = (457200, 1055340, int(os.environ.get("BOXW", "5829300")), 5162580)          # left, top, width, height (EMU)
FONT = {False: "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        True: "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"}
data = {d["n"]: d for d in json.load(open(os.environ.get("DATA", "l1.json")))}
CAP_RE = re.compile(r"^[A-Z].{0,60}?\(\d{4}[a-z]?\)[a-z]?, Fig\.")


def runs(text):
    """Split '**bold**' and '*italic*' markup into (text, bold, italic) runs."""
    out = []
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        if part.startswith("**"):
            out.append((part[2:-2], True, False))
        elif part.startswith("*"):
            out.append((part[1:-1], False, True))
        else:
            out.append((part, False, False))
    return out


def plain(t):
    return t.replace("**", "").replace("*", "")


def n_lines(text, size, width_pt):
    """Greedy word wrap with Liberation Sans (Arial metrics); 4% safety margin."""
    f = ImageFont.truetype(FONT[False], 100)
    scale = size / 100 * 1.06
    lines, cur = 1, 0.0
    space = f.getlength(" ") * scale
    for w in plain(text).split():
        wl = f.getlength(w) * scale
        if cur and cur + space + wl > width_pt:
            lines += 1
            cur = wl
        else:
            cur = cur + (space if cur else 0) + wl
    return lines


EMU_PT = 12700
W_PT, H_PT = BOX[2] / EMU_PT, BOX[3] / EMU_PT * float(os.environ.get("HFRAC", "1"))


def _subs(sup):
    return list(sup) if isinstance(sup, (list, tuple)) else [sup]


def layout(version, groups, size):
    """Return list of paragraph specs and total height in pt. sup may be a string or a list of sub-bullets."""
    paras = []
    if version == "A":
        for lead, sup in groups:
            paras.append(dict(text=lead, lvl=0, size=size, marL=127000, indent=-127000, bu="\u2022",
                              ln=1.0, after=3))
            subs = _subs(sup)
            for k, s in enumerate(subs):
                paras.append(dict(text=s, lvl=1, size=size - 0.5, marL=355600, indent=-152400, bu="\u25e6",
                                  ln=1.0, after=9 if k == len(subs) - 1 else 3))
    else:
        for lead, sup in groups:
            paras.append(dict(text=lead + " " + " ".join(_subs(sup)), lvl=0, size=size, marL=0, indent=0,
                              bu=None, ln=1.0, after=12))
    h = 0
    for p in paras:
        width = W_PT - p["marL"] / EMU_PT
        h += n_lines(p["text"], p["size"], width) * p["size"] * 1.17 * p["ln"] + p["after"]
    return paras, h - paras[-1]["after"]


def fit(version, groups):
    fixed = os.environ.get(f"FIXED_{version}") or os.environ.get("FIXED")
    if fixed:
        paras, h = layout(version, groups, float(fixed))
        return paras, float(fixed), h
    for size in (15, 14.5, 14, 13.5, 13, 12.5):
        paras, h = layout(version, groups, size)
        if h <= H_PT:
            return paras, size, h
    raise SystemExit(f"text does not fit: {groups[0][0][:40]}")


def rpr(parent_tag, size, bold, italic):
    el = etree.SubElement(parent_tag, A + "rPr") if parent_tag is not None else etree.Element(A + "rPr")
    el.set("lang", "en-US")
    el.set("sz", str(int(round(size * 100))))
    el.set("b", "1" if bold else "0")
    el.set("i", "1" if italic else "0")
    fill = etree.SubElement(el, A + "solidFill")
    etree.SubElement(fill, A + "srgbClr").set("val", BOLD_COLOR if bold else BODY_COLOR)
    for tag in ("latin", "ea", "cs", "sym"):
        etree.SubElement(el, A + tag).set("typeface", "Arial")
    return el


def add_textbox(slide, name, paras):
    tb = slide.shapes.add_textbox(Emu(BOX[0]), Emu(BOX[1]), Emu(BOX[2]), Emu(BOX[3]))
    tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    body = tf._txBody
    bp = body.find(A + "bodyPr")
    for k in ("lIns", "tIns", "rIns", "bIns"):
        bp.set(k, "0")
    bp.set("anchor", "t")
    for child in list(bp):
        bp.remove(child)
    etree.SubElement(bp, A + "noAutofit")
    for p in body.findall(A + "p"):
        body.remove(p)
    for spec in paras:
        p = etree.SubElement(body, A + "p")
        ppr = etree.SubElement(p, A + "pPr")
        ppr.set("marL", str(spec["marL"]))
        ppr.set("indent", str(spec["indent"]))
        if spec["lvl"]:
            ppr.set("lvl", str(spec["lvl"]))
        ppr.set("algn", "l")
        ln = etree.SubElement(ppr, A + "lnSpc")
        etree.SubElement(ln, A + "spcPct").set("val", str(int(spec["ln"] * 100000)))
        sb = etree.SubElement(ppr, A + "spcBef")
        etree.SubElement(sb, A + "spcPts").set("val", "0")
        sa = etree.SubElement(ppr, A + "spcAft")
        etree.SubElement(sa, A + "spcPts").set("val", str(int(spec["after"] * 100)))
        if spec["bu"]:
            bc = etree.SubElement(ppr, A + "buClr")
            etree.SubElement(bc, A + "srgbClr").set("val", BOLD_COLOR)
            etree.SubElement(ppr, A + "buFont").set("typeface", "Arial")
            etree.SubElement(ppr, A + "buChar").set("char", spec["bu"])
        else:
            etree.SubElement(ppr, A + "buNone")
        for text, b, i in runs(spec["text"]):
            r = etree.SubElement(p, A + "r")
            rpr(r, spec["size"], b, i)
            etree.SubElement(r, A + "t").text = text
        end = etree.SubElement(p, A + "endParaRPr")
        end.set("lang", "en-US")
        end.set("sz", str(int(round(spec["size"] * 100))))
    return tb


def set_notes(slide, groups):
    tf = slide.notes_slide.notes_text_frame
    full = "\n".join(p.text for p in tf.paragraphs).replace("\x0b", "\n")
    refs = full[full.index("References:"):] if "References:" in full else (full[full.index("\nReferences"):].lstrip("\n") if "\nReferences" in full else "")
    transcript = [plain(lead + " " + " ".join(_subs(sup))) for lead, sup in groups]
    lines = ["Teaching transcript:"] + transcript + [""] + [l for l in refs.split("\n")]
    tf.text = "\n".join(lines)


def set_title(slide, text):
    title = min((sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip()), key=lambda s: s.top)
    runs_ = [r for p in title.text_frame.paragraphs for r in p.runs]
    runs_[0].text = text
    for r in runs_[1:]:
        r.text = ""


def build(version):
    prs = Presentation(SRC)
    report = []
    for idx, slide in enumerate(prs.slides, 1):
        if idx in S:
            old = {t for t in data[idx]["body"] if not CAP_RE.match(t)}
            for sh in list(slide.shapes):
                if sh.has_text_frame and sh.text_frame.text.strip() in old:
                    sh._element.getparent().remove(sh._element)
            if idx == 4 and LEC == "1":   # move the centred figure and its caption into the right column
                for sh in slide.shapes:
                    if sh.name == "Google Shape;58;p4":
                        sh.left, sh.top = Emu(6610350 + (5067300 - sh.width) // 2), Emu(1715123)
                    if sh.name == "Google Shape;59;p4":
                        sh.left, sh.top, sh.width = Emu(6610350), Emu(4250000), Emu(5067300)
            paras, size, h = fit(version, S[idx])
            add_textbox(slide, f"Teaching text - Version {version}", paras)
            set_notes(slide, S[idx])
            if idx in TITLES:
                set_title(slide, TITLES[idx])
            report.append((idx, size, round(h)))
        elif idx == len(prs.slides):
            named = [sh for sh in slide.shapes if sh.name.startswith("Takeaway")]
            boxes = sorted(named or [sh for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text.strip()
                            and 800000 < sh.top < 6000000], key=lambda s: (s.top, s.left))
            for sh, (lead, rest) in zip(boxes, TAKEAWAYS):
                rs = [r for p in sh.text_frame.paragraphs for r in p.runs]
                rs[0].text, rs[1].text = lead, " " + rest
                for r in rs[2:]:
                    r.text = ""
                if LEC.startswith("0"):
                    from pptx.dml.color import RGBColor
                    rs[0].font.bold, rs[1].font.bold = True, False
                    rs[0].font.color.rgb, rs[1].font.color.rgb = RGBColor.from_string(BOLD_COLOR), RGBColor.from_string("000000")
            tf = slide.notes_slide.notes_text_frame if slide.has_notes_slide else None
            if tf is not None:
                full = "\n".join(p.text for p in tf.paragraphs).replace("\x0b", "\n")
                refs = full[full.index("References:"):] if "References:" in full else (full[full.index("\nReferences"):].lstrip("\n") if "\nReferences" in full else "")
                tf.text = "\n".join(["Teaching transcript:"] + [f"{a} {b}" for a, b in TAKEAWAYS] + [""] + refs.split("\n"))
    out = f"Neuroethology_Lecture{LEC}_Scaffolded{SUFFIX}_Version_{version}.pptx"
    prs.save(out)
    print(version, out, "sizes:", sorted({s for _, s, _ in report}), "max h", max(h for *_, h in report), "of", round(H_PT))
    return out


if __name__ == "__main__":
    for v in sys.argv[1:] or ["A", "B"]:
        build(v)
