import json, re, sys
from pptx import Presentation
E_ = 914400
CAP_RE = re.compile(r"^[A-Z].{0,60}?\(\d{4}[a-z]?\)[a-z]?, Fig\.")
P = Presentation(sys.argv[1]); out = []
for n, s in enumerate(P.slides, 1):
    d = dict(n=n, title="", body=[], caps=[], foot="", notes="", bpos=[], pics=[])
    for sh in s.shapes:
        if sh.shape_type == 13:
            d["pics"].append([round(sh.left/E_,2), round(sh.top/E_,2), round((sh.left+sh.width)/E_,2), round((sh.top+sh.height)/E_,2)]); continue
        if not sh.has_text_frame or not sh.text_frame.text.strip(): continue
        t = sh.text_frame.text.strip().replace("\x0b", "\n")
        top = sh.top / E_
        if top < 1.0 and not d["title"]: d["title"] = t
        elif top > 6.8: d["foot"] = d["foot"] or t
        elif CAP_RE.match(t): d["caps"].append(t)
        else:
            d["body"].append(t); d["bpos"].append([round(sh.left/E_,2), round(top,2), round(sh.width/E_,2)])
    if s.has_notes_slide:
        d["notes"] = s.notes_slide.notes_text_frame.text.replace("\x0b", "\n")
    out.append(d)
json.dump(out, open(sys.argv[2], "w"), indent=1)
