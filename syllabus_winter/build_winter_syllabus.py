"""Build the Winter 2026-27 NEUR 411 syllabus from the final Fall 2026 syllabus (Drive JL_NEUR411.docx)."""
import copy, datetime as dt, re, sys
import docx
from docx.oxml.ns import qn

SRC = sys.argv[1]; OUT = sys.argv[2]
d = docx.Document(SRC)
P = d.paragraphs

def D(m, day):  # month/day -> date in the Winter session
    return dt.date(2026 if m == 12 else 2027, m, day)
def fmt(x): return x.strftime('%a %b ') + str(x.day)

def set_runs(p, texts):
    """texts: list of strings, one per existing run (keeps each run's formatting); extra runs are emptied."""
    runs = p.runs
    for i, r in enumerate(runs):
        r.text = texts[i] if i < len(texts) else ''

def sub(p, old, new):
    for r in p.runs:
        if old in r.text:
            r.text = r.text.replace(old, new); return
    raise SystemExit(f'not found in one run: {old!r} || {p.text[:80]!r}')

def set_cell(cell, text, bold=None):
    lines = text.split('\n')
    ps = cell.paragraphs
    for extra in ps[1:]:
        extra._p.getparent().remove(extra._p)
    p = ps[0]
    runs = p.runs
    if not runs:
        p.add_run(''); runs = p.runs
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    r = runs[0]; r.text = lines[0]
    if bold is not None: r.bold = bold
    last = r
    for ln in lines[1:]:
        last.add_break(); r2 = p.add_run(ln)
        if r._r.find(qn('w:rPr')) is not None: r2._r.insert(0, copy.deepcopy(r._r.find(qn('w:rPr'))))
        if bold is not None: r2.bold = bold
        last = r2

def set_fill(row, fill):
    for tc in row._tr.findall(qn('w:tc')):
        tcPr = tc.get_or_add_tcPr()
        shd = tcPr.find(qn('w:shd'))
        if fill is None:
            if shd is not None: tcPr.remove(shd)
        else:
            if shd is None:
                shd = tcPr.makeelement(qn('w:shd'), {}); tcPr.append(shd)
            shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fill)

# ---------------- schedule ----------------
LECT = {D(12,16):[1,2], D(12,17):[3,4], D(12,21):[5,6], D(12,22):[7,8], D(12,23):[9,10],
        D(12,28):[11,12], D(12,29):[13], D(12,30):[14,15],
        D(1,4):[16,17], D(1,5):[18,19], D(1,6):[20,21], D(1,7):[22],
        D(1,11):[23,24], D(1,12):[25,26], D(1,13):[27,28], D(1,14):[29,30],
        D(1,19):[31], D(1,20):[32,33], D(1,21):[34,35],
        D(1,25):[36,37], D(1,26):[38,39], D(1,27):[40]}
lect_date = {n: day for day, ns in LECT.items() for n in ns}
assert sorted(lect_date) == list(range(1, 41))
for day in LECT: assert day.weekday() <= 3, day          # Mon-Thu only
EXAMS = [(D(12,29),1,'1 to 10'), (D(1,7),2,'11 to 20'), (D(1,19),3,'21 to 30'), (D(1,28),4,'31 to 40')]
for day, k, _ in EXAMS: assert lect_date[10*k] < day
LABS = [(D(12,18),D(12,22)), (D(12,21),D(12,27)), (D(12,23),D(12,30)), (D(12,30),D(1,4)), (D(1,4),D(1,8)),
        (D(1,6),D(1,10)), (D(1,8),D(1,12)), (D(1,13),D(1,16)), (D(1,15),D(1,20)), (D(1,22),D(1,26))]
MAKEUP = (D(1,27), D(1,31))
for meet, due in LABS + [MAKEUP]: assert meet.weekday() in (0, 2, 4), meet   # labs Mon/Wed/Fri
COMPS = [D(1,3), D(1,11), D(1,23)]
ESSAY = D(1,24)
MILE = [D(1,9), D(1,21), D(1,31)]
HOLIDAYS = {D(12,24):'Christmas Eve', D(12,25):'Christmas Day', D(12,31):"New Year's Eve", D(1,1):"New Year's Day",
            D(1,17):'Eve of Martin Luther King Jr. Day', D(1,18):'Martin Luther King Jr. Day'}
every_date = list(LECT) + [e[0] for e in EXAMS] + [x for l in LABS + [MAKEUP] for x in l] + COMPS + MILE + [ESSAY]
assert not set(every_date) & set(HOLIDAYS), set(every_date) & set(HOLIDAYS)

# ---------------- front matter ----------------
set_runs(P[2], ['Winter Session 2026–27 (Wed Dec 16, 2026 to Sun Jan 31, 2027)'])
# office hours unchanged (Tue/Thu 5-7 pm no longer conflicts with lecture)
for s in d.sections:
    for p in s.footer.paragraphs:
        for r in p.runs:
            if 'Fall 2026' in r.text: r.text = r.text.replace('Fall 2026', 'Winter 2026–27')
sub(P[13], 'By the end of the semester', 'Winter is a compressed six-week session that covers the full course, usually two lectures per day. By the end of the session')

# Field experience
set_runs(P[14], ['Field Experience: Taken With the Spring Semester Class'])
set_runs(P[15], ['There is no field trip during the Winter session. The session is short and runs through the holidays, so the four-day Field Experience cannot be scheduled inside it. The Field Experience is still part of this course, and Winter students may join the trip with the Spring 2027 class. (Summer session students join the Fall class.) Trip dates will be posted on the course site once the Spring trip is scheduled. The trip is educational. You will evaluate animal welfare and behavior scientifically, using the methods and concepts from lecture. It is not recreational tourism. Your job is to observe, critique, and understand what animals’ environments and behaviors show about sensory processing, learning, stress, and enrichment. The host sites know we are coming and are prepared for us. There is no cost to students. All expenses are paid by the program.'])
for i, label in zip([16, 19, 22, 25], ['Day 1: ', 'Day 2: ', 'Day 3: ', 'Day 4: ']):
    P[i].runs[0].text = label
if P[22].runs[0].text == 'Day 3: ' and 'Aquarium' not in P[22].text:
    raise SystemExit('day 3 text lost')
sub(P[30], 'It will be evaluated through the Captivity and Conservation Reflection.', 'It is evaluated through the Captivity and Conservation Reflection, written by students who attend the trip. Winter students instead write the Animal Conservation Essay during the session (see Laboratory Component).')
set_runs(P[31], ['Joining the trip. ', 'If you plan to join the Spring trip, tell me by the end of the Winter session so you can be included in planning. The trip is costly and is planned in advance, so do not wait.'])
set_runs(P[32], ['The four trip days take place during the Spring semester and do not appear in the Winter Course Calendar. Your Winter grade does not depend on the trip. We will meet as a group during the trip for informal discussions, animal observations, and group activities, with time to explore and enjoy the visits. No assignments are due during the trip.'])

# semester -> session (Winter wording)
for i in [56, 66, 88]:
    for r in [x for x in P[i].runs if 'semester' in x.text]:
        r.text = r.text.replace('for this semester', 'for this session').replace('end of the semester', 'end of the session').replace('throughout the semester', 'throughout the session')
sub(P[68], 'at the beginning of the semester (and/or before Exam I)', 'on the first day of class (and before Exam 1)')
for r in [x for x in P[89].runs if 'semester' in x.text]: r.text = r.text.replace('This semester’s lectures', 'This session’s lectures')
sub(P[59], 'Exams are given on Mondays at 12:00 PM in NEU 100A or NEU 100B', 'Exams are given at 12:00 PM on Tue Dec 29, Thu Jan 7, Tue Jan 19, and Thu Jan 28 in NEU 100A or NEU 100B')
set_runs(P[70], ['New lecture content is introduced on the first three exam days. ', 'One lecture meets from 9:00 to 11:00 AM on those days, and the exam starts at 12:00 PM after the break. Attendance is required, and the material will be covered on the next exam. No lecture meets on the Exam 4 day.'])
set_runs(P[83], ['Animal Conservation Essay (15%). ', 'Winter students cannot attend the Field Experience during the session, so this essay replaces the Captivity and Conservation Reflection. Write a 5-page essay on one animal species and its conservation. Describe the animal\u2019s behavior and the sensory and neural capacities that support it, the threats the species faces, and the conservation efforts in place, and evaluate the scientific evidence behind these claims. The essay is due Sun Jan 24. It is the best opportunity in the course to show you understand the biology, and it is also the one most students skip. Do not skip it.'])

set_runs(P[88], ['Lectures are recorded. Recordings are released ', 'two days before the exam that covers them', '. Because Winter exams are about a week apart, earlier release is not possible. You are responsible for attending lecture, taking thorough notes, and studying throughout the session. ', 'Do not wait for recordings to begin preparing for an exam.'])
set_runs(P[113], ['All dates are final unless announced in class and posted on the course site. There is one lecture section. Class meets Monday through Thursday from 9:00 AM to 2:00 PM in NEU 500: one 2-hour lecture from 9:00 to 11:00 AM, a 1-hour break, and a second 2-hour lecture from 12:00 to 2:00 PM. On exam days, one lecture meets from 9:00 to 11:00 AM and the exam starts at 12:00 PM. Labs meet Monday, Wednesday, and Friday on the dates listed in the Lab Schedule above, and each student attends one lab section per lab. There are no classes, labs, exams, or due dates on a holiday or the day before one: Thu Dec 24, Fri Dec 25, Thu Dec 31, Fri Jan 1, Sun Jan 17, and Mon Jan 18 (Martin Luther King Jr. Day). Exams are at 12:00 PM in NEU 100A or NEU 100B.'])

for p in d.paragraphs:
    for r in p.runs:
        t = r.text.replace('throughout the semester', 'throughout the session').replace('this semester', 'this session').replace('the semester', 'the session')
        if t != r.text: r.text = t

for i, p in enumerate(d.paragraphs):
    if i in (30, 83): continue
    for r in p.runs:
        t = r.text.replace('Captivity and Conservation Reflection', 'Animal Conservation Essay')
        if t != r.text: r.text = t

# ---------------- tables ----------------
T = d.tables
# 0: times & locations
set_cell(T[0].rows[1].cells[0], 'Lecture (one section)'); set_cell(T[0].rows[1].cells[1], 'Mon – Thu, 9:00 AM to 2:00 PM: lecture 9:00 to 11:00 AM, 1-hour break, lecture 12:00 to 2:00 PM')
T[0].rows[2]._tr.getparent().remove(T[0].rows[2]._tr)  # Section 2 removed
set_cell(T[0].rows[2].cells[1], 'Mon / Wed / Fri on lab dates (see Lab Schedule). Each student attends one lab section per lab; section times are posted on the course site.')
set_cell(T[0].rows[2].cells[2], 'NEU LAB5A or NEU LAB5B')
_ref = T[0].rows[1].cells[2].paragraphs[0].runs[0]._r.find(qn('w:rPr'))
for _r in T[0].rows[2].cells[2].paragraphs[0].runs:
    if _r._r.find(qn('w:rPr')) is not None: _r._r.remove(_r._r.find(qn('w:rPr')))
    _r._r.insert(0, copy.deepcopy(_ref))
_pp = T[0].rows[1].cells[2].paragraphs[0]._p.find(qn('w:pPr'))
_tp = T[0].rows[2].cells[2].paragraphs[0]._p
if _tp.find(qn('w:pPr')) is not None: _tp.remove(_tp.find(qn('w:pPr')))
if _pp is not None: _tp.insert(0, copy.deepcopy(_pp))
set_cell(T[0].rows[3].cells[1], 'Tue Dec 29, Thu Jan 7, Tue Jan 19, Thu Jan 28, at 12:00 PM')
# 1: TAs
set_cell(T[1].rows[1].cells[0], 'Lab TA'); set_cell(T[1].rows[1].cells[3], 'Tue 2:30–4:30 PM, Thu 2:30–4:30 PM, HNB107')
set_cell(T[1].rows[2].cells[0], 'Lab TA')
set_cell(T[1].rows[2].cells[3], 'Tue 4:30–6:30 PM, Thu 4:30–6:30 PM, HNB107')
set_cell(T[1].rows[3].cells[3], 'Exam days, NEU 100A, 12:00 PM\nExam days, NEU 100B, 12:00 PM')
for row in T[3].rows:
    if 'Captivity' in row.cells[0].text: set_cell(row.cells[0], 'Animal Conservation Essay (5 pages)')
# 5: milestones
for row, day in zip(T[5].rows[1:], MILE):
    set_cell(row.cells[1], f'{fmt(day)}, 11:59 PM')
# 6: lab schedule
set_cell(T[6].rows[0].cells[1], 'Lab Date')
lab_topics = {}
for i, (meet, due) in enumerate(LABS, start=1):
    row = T[6].rows[i]; assert row.cells[0].text.strip() == f'Lab {i}'
    lab_topics[i] = row.cells[2].text.strip()
    set_cell(row.cells[1], fmt(meet)); set_cell(row.cells[3], f'Report due {fmt(due)}')
row = T[6].rows[11]; assert row.cells[0].text.startswith('Make-up')
set_cell(row.cells[1], fmt(MAKEUP[0])); set_cell(row.cells[3], f'Report due {fmt(MAKEUP[1])}')
comp_topics = {}
for k, day in enumerate(COMPS, start=1):
    row = T[6].rows[11 + k]; assert row.cells[0].text.strip() == f'Computational Assignment {k}', row.cells[0].text
    comp_topics[k] = row.cells[2].text.strip(); set_cell(row.cells[1], fmt(day))
row = T[6].rows[15]
set_cell(row.cells[0], 'Conservation Essay'); set_cell(row.cells[1], fmt(ESSAY)); set_cell(row.cells[2], 'Animal Conservation Essay (5 pages)'); set_cell(row.cells[3], 'Due 11:59 PM')

# 7: course calendar (rebuilt)
cal = T[7]
rows = cal.rows
lecture_tpl = next(r for r in rows if r.cells[1].text.strip() == 'Lecture 2')._tr
other_tpl = next(r for r in rows if r.cells[1].text.strip() == 'Lab 2')._tr
topics = {}
for r in rows:
    m = re.fullmatch(r'Lecture (\d+)', r.cells[1].text.strip())
    if m: topics[int(m.group(1))] = r.cells[2].text.strip()
first_note = next(r for r in rows if r.cells[1].text.strip() == 'Lecture 1').cells[3].text.strip()
lab1_note = next(r for r in rows if r.cells[1].text.strip() == 'Lab 1').cells[3].text.strip()
assert len(topics) == 40
for r in list(rows)[1:]:
    r._tr.getparent().remove(r._tr)
set_cell(cal.rows[0].cells[0], 'Date (2026–27)')

events = []  # (date, order, kind, session, topic, note)
for n, day in lect_date.items():
    note = first_note if n == 1 else ''
    if n == 13 or n == 22 or n == 31: note = 'Exam day: one lecture, 9:00–11:00 AM'
    events.append((day, 0, 'lec', f'Lecture {n}', topics[n], note))
for day, k, rng in EXAMS:
    events.append((day, 2, 'exam', f'Exam {k}', f'Covers Lectures {rng}', '12:00 PM, NEU 100A or NEU 100B'))
for i, (meet, due) in enumerate(LABS, start=1):
    t = lab_topics[i][0].lower() + lab_topics[i][1:]
    events.append((meet, 1, 'lab', f'Lab {i}', f'Lab {i} meets: {t}', lab1_note if i == 1 else ''))
    events.append((due, 3, 'due', f'Lab {i}', f'Lab {i} report due', 'Due 11:59 PM'))
events.append((MAKEUP[0], 1, 'lab', 'Make-up lab', 'Make-up lab for students who missed a scheduled lab', ''))
events.append((MAKEUP[1], 3, 'due', 'Make-up lab', 'Make-up lab report due', 'Due 11:59 PM'))
for k, day in enumerate(COMPS, start=1):
    t = comp_topics[k][0].lower() + comp_topics[k][1:]
    events.append((day, 4, 'due', f'Comp. {k}', f'Computational Assignment {k}: {t}', 'Due 11:59 PM'))
for day, what in zip(MILE, ['Lecture project proposal due', 'Lecture project progress check due', 'Lecture project final submission due']):
    events.append((day, 5, 'due', 'Project', what, 'Due 11:59 PM'))
events.append((ESSAY, 5, 'due', 'Essay', 'Animal Conservation Essay (5 pages) due', 'Due 11:59 PM'))
for day, name in HOLIDAYS.items():
    events.append((day, 0, 'off', 'No class', f'No class, labs, or due dates ({name})', ''))
events.sort(key=lambda e: (e[0], e[1], int(re.sub(r'\D', '', e[3]) or 0)))
for day, _, kind, sess, topic, note in events:
    tr = copy.deepcopy(lecture_tpl if kind == 'lec' else other_tpl)
    cal._tbl.append(tr)
    row = cal.rows[-1]
    bold = True if kind == 'exam' else None
    for cell, txt in zip(row.cells, [fmt(day), sess, topic, note]):
        set_cell(cell, txt, bold)
    set_fill(row, None if kind == 'lec' else 'fafafa')
    ref = row.cells[2].paragraphs[0].runs[0]._r.find(qn('w:rPr'))
    for p in row.cells[3].paragraphs:
        for rr in p.runs:
            old_rpr = rr._r.find(qn('w:rPr'))
            if old_rpr is not None: rr._r.remove(old_rpr)
            if ref is not None: rr._r.insert(0, copy.deepcopy(ref))
            if bold is not None: rr.bold = bold

# 8: readings calendar dates
set_cell(T[8].rows[0].cells[0], 'Date (2026–27)')
for r in T[8].rows[1:]:
    m = re.fullmatch(r'Lecture (\d+)', r.cells[1].text.strip())
    if m: set_cell(r.cells[0], fmt(lect_date[int(m.group(1))]))

# sanity: no leftover Fall dates/terms
full = '\n'.join(p.text for p in d.paragraphs) + '\n'.join(c.text for t in d.tables for row in t.rows for c in row.cells)
for bad in ['Fall Recess', 'Fall 2026', 'Mondays at 12', 'Nov 21', 'October 8']:
    if bad in full: print('WARNING leftover:', bad)
import re as _re
assert _re.search(r'<wp:inline', d.paragraphs[0]._p.xml), 'banner image lost'
d.save(OUT)
print('saved', OUT, 'calendar rows', len(cal.rows) - 1)
