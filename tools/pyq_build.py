#!/usr/bin/env python3
"""Build content/pyq.js from tools/pyq/<subject>-<year>.json.

Each file holds the past board questions of one paper, reworded for practice (some stay close to the original),
with the paper code and question number, the marks, the value points of the CBSE marking scheme
(reworded) and a worked model answer. Objective questions (mcq, assertion-reason) become ordinary
templates in SZQ with a year tag; written questions go to SZPQ and are self-marked against the value points.
Run: python3 tools/pyq_build.py
"""
import json, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(open(os.path.join(ROOT, 'tools', 'pyq_map.json')))
SEC = {'mcq': 'A', 'ar': 'A', 'vsa': 'A', 'sa2': 'B', 'sa3': 'C', 'case4': 'D', 'la5': 'E'}
SEC_MATH = {'mcq': 'A', 'ar': 'A', 'sa2': 'B', 'sa3': 'C', 'la5': 'D', 'case4': 'E'}  # Maths 041: 38 questions, 80 marks
AR_PHY = ['Both A and R are true, and R is the correct explanation of A.', 'Both A and R are true, but R is not the correct explanation of A.', 'A is true, but R is false.', 'Both A and R are false.']
AR_CS = ['Both A and R are true, and R is the correct explanation for A.', 'Both A and R are true, and R is not the correct explanation for A.', 'A is true, but R is false.', 'A is false, but R is true.']
# Questions whose wording, data or options differ from the printed paper because the original had an error ('q'),
# and questions where the worked answer differs from CBSE's marking scheme ('k'). The reason is in the solution.
FIXED = json.load(open(os.path.join(ROOT, 'tools', 'pyq_fixed.json')))
OFFICIAL = {'qp': 'https://www.cbse.gov.in/cbsenew/question-paper.html', 'ms': 'https://www.cbse.gov.in/cbsenew/marking-scheme.html'}

def pretty(t):
    """Physics notation: x_1 -> subscript, 10^-34 and (..)^(3/2) -> superscript. Not used for code."""
    if not isinstance(t, str):
        return t
    t = re.sub(r'\^\(([^()]{1,12})\)', r'<sup>\1</sup>', t)
    t = re.sub(r'\^([-−]?\d+(?:\.\d+)?)', r'<sup>\1</sup>', t)
    t = re.sub(r'(?<=[A-Za-zα-ωΑ-Ωϕφε\u0302])_([+−-]?[A-Za-z0-9]{1,3})(?![A-Za-z0-9_])', r'<sub>\1</sub>', t)
    return t

ELEMENTS = set('H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am R X Y A B'.split())

def _formula(tok):
    """Subscript the counts in a chemical formula token such as Cr2O7, [Co(NH3)6]Cl3 or C6H5COOH."""
    if not re.search(r'[A-Za-z\])]\d', tok) or tok in ('SN1', 'SN2', 'T1', 'T2', 'T1T2', 'P1', 'P2', 'E1', 'E2', 'k1', 'k2'):
        return tok
    parts = re.findall(r'\((?:en|ox)\)|[A-Z][a-z]?|\d+|[()\[\]]|.', tok)
    parts = [x for x in parts if x not in ('(en)', '(ox)')]
    if any(len(x) <= 2 and x[0].isupper() and x not in ELEMENTS for x in parts) or any(x.islower() and x not in ('en', 'ox') for x in parts):
        return tok
    return re.sub(r'(?<=[A-Za-z)\]])(\d+)', r'<sub>\1</sub>', tok)

def _charge(m):
    coef, tok, sign = m.group(1), m.group(2), m.group(3)
    if tok == 'e':
        return coef + 'e^' + sign
    if not (tok[0].isupper() or tok[0] in '(['):
        return m.group(0)
    parts = re.findall(r'[A-Z][a-z]?|\d+|[()\[\]]|.', tok)
    if any((x[0].isupper() and x not in ELEMENTS) or x.islower() for x in parts):
        return m.group(0)
    br = re.fullmatch(r'(.*\])(\d)', tok)
    if br:
        return coef + br.group(1) + '^' + br.group(2) + sign
    mono = re.fullmatch(r'([A-Z][a-z]?)(\d)', tok)
    if mono:
        return coef + mono.group(1) + '^' + mono.group(2) + sign
    return coef + tok + '^' + sign

def bare_charges(t):
    """Mg2+ -> Mg^2+, H3O+ -> H3O^+, MnO4- + ... -> MnO4^- (only where a charge is certain)."""
    return re.sub(r'(?<![A-Za-z0-9^])(\d*)([A-Za-z(\[][A-Za-z0-9()\[\]]*?)([+\-−])(?=\s|[,;.:)\]]|$|\(aq\))', _charge, t)

def chem(t):
    """Chemistry notation: Fe^2+ and 10^-3 -> superscript, H2O and [Co(NH3)6]^3+ -> subscripted counts."""
    if not isinstance(t, str):
        return t
    t = bare_charges(t)
    t = re.sub(r'[A-Za-z0-9()\[\]]+', lambda m: _formula(m.group(0)), t)
    t = re.sub(r'\^\(([^()]{1,12})\)', r'<sup>\1</sup>', t)
    t = re.sub(r'\^(\d+-\d+)', r'<sup>\1</sup>', t)
    t = re.sub(r'\^(\d+(?:/\d+)?[+\-−](?![\d(]))', r'<sup>\1</sup>', t)
    t = re.sub(r'\^([-−]?\d+(?:\.\d+)?(?:/\d+)?)', r'<sup>\1</sup>', t)
    t = re.sub(r'\^([+\-−])', r'<sup>\1</sup>', t)
    return t

def qnum(pq):
    m = re.match(r'Q(\d+)', pq)
    return int(m.group(1)) if m else 0

out_q, papers = [], []
# the original paper of a year (phy-2025.json) first, then set 1 of the other series, then sets 2 and 3, so 'same' links resolve
for path in sorted(glob.glob(os.path.join(ROOT, 'tools', 'pyq', '*.json')), key=lambda p: (os.path.basename(p)[:-5].split('-')[:2], len(os.path.basename(p)[:-5].split('-')) == 5 and os.path.basename(p)[:-5].split('-')[4] != '1', os.path.basename(p)[:-5])):
    key = os.path.basename(path)[:-5]
    sub, year = key.split('-')[:2]   # phy-2025.json (first set) or phy-2025-55-4-1.json (another regional series or set)
    raw = json.load(open(path))
    # {"same": "<id>", "pq": "Q5"}: this set repeats a question already written for another set of the same series
    same = [q for q in raw if 'same' in q]
    items = [q for q in raw if 'same' not in q]
    if sub == 'phy':
        for q in items:
            q['text'] = pretty(q['text']); q['model'] = pretty(q['model'])
            if q.get('opts'): q['opts'] = [pretty(o) for o in q['opts']]
            if q.get('scheme'): q['scheme'] = [[pretty(a), m] for a, m in q['scheme']]
    if sub == 'chem':
        for q in items:
            q['text'] = chem(q['text']); q['model'] = chem(q['model'])
            if q.get('opts'): q['opts'] = [chem(o) for o in q['opts']]
            if q.get('scheme'): q['scheme'] = [[chem(a), m] for a, m in q['scheme']]
    ids, sat = [], []
    for q in items:
        # Maths files (tools/mathgen/pyq/) name the app chapter and leaf directly
        mk = [q['ch'], q['leaf']] if 'leaf' in q else MAP.get(f"{sub}|{q['mch']}|{q['topic']}")
        if not mk:
            raise SystemExit(f"no topic map for {sub}|{q['mch']}|{q['topic']} ({q['id']})")
        ch, leaf = mk
        fmt = q['fmt']
        objective = fmt in ('mcq', 'ar') and q.get('opts')
        code = q['paper'].split('·')[-1].strip()
        tag = {'paper': q['paper'], 'q': q['pq'], 'year': int(year), 'code': code, 'marks': q['marks'], 'fmt': fmt, 'sec': (SEC_MATH if sub == 'math' else SEC).get(fmt, 'A')}
        if q['id'] in FIXED['q']:
            tag['fix'] = 'q'
        elif q['id'] in FIXED['k']:
            tag['fix'] = 'k'
        e = {'id': 'PYQ-' + q['id'], 'ch': ch, 'leaf': leaf, 'diff': 2 if q['marks'] == 1 else 3 if q['marks'] <= 3 else 4, 'pyq': tag}
        if objective:
            opts = q['opts']
            if fmt == 'ar':
                std = AR_PHY if sub == 'phy' else AR_CS
                opts = [f"({'abcd'[i]}) {t}" for i, t in enumerate(std)]
            e['skill'] = 'assertion' if fmt == 'ar' else 'concept'
            e['v'] = {'text': q['text'], 'opts': [{'t': t, 'ok': True} if i == q['ans'] else {'t': t, **({'mc': q['mc']} if q.get('mc') else {})} for i, t in enumerate(opts)], 'fixed': True,
                      'hints': q.get('hints') or [], 'sol': q['model']}
        else:
            e['skill'] = 'written'
            e['written'] = True
            e['v'] = {'text': q['text'], 'scheme': q['scheme'], 'sol': q['model']}
            tot = sum(p[1] for p in q['scheme'])
            if abs(tot - q['marks']) > 1e-9:
                raise SystemExit(f"{q['id']}: scheme adds to {tot}, question is worth {q['marks']}")
        out_q.append(e)
        ids.append(e['id'])
        sat.append((qnum(q['pq']), '(OR)' in q['pq'], e['id'], q['marks']))
    known = {e['id']: e for e in out_q}
    for q in same:
        e = known.get('PYQ-' + q['same'])
        if not e:
            raise SystemExit(f"{key}: 'same' points at {q['same']}, which is not written yet (its file must sort first)")
        e['pyq'].setdefault('also', []).append(raw[0].get('paper', '').split('·')[-1].strip() + ' ' + q['pq'])
        sat.append((qnum(q['pq']), '(OR)' in q['pq'], e['id'], e['pyq']['marks']))
    # sitting order: question number, then the first alternative of an internal choice
    order, seen, marks = [], set(), 0
    for n, alt, i, mk in sorted(sat):
        if n in seen:
            continue
        seen.add(n)
        order.append(i)
        marks += mk
    paper = next((q['paper'] for q in raw if q.get('paper')), '')
    m = re.search(r'(\d+)/(\d+)/(\d+)', paper)
    papers.append({'key': key, 'sub': sub, 'year': int(year), 'paper': paper, 'code': paper.split('·')[-1].strip(), 'series': int(m.group(2)) if m else 0, 'set': int(m.group(3)) if m else 0,
                   'ids': ids, 'order': order, 'marks': marks})

js = ['/* Past CBSE board questions, generated by tools/pyq_build.py from tools/pyq/*.json. Do not edit by hand.',
      '   Questions are reworded for practice and some stay close to the original. Copyright in the papers belongs to CBSE.',
      '   The tag gives the paper and question number so each one can be checked',
      '   against the official paper (' + OFFICIAL['qp'] + ') and marking scheme (' + OFFICIAL['ms'] + '). */',
      '(function (root) {',
      '  const Q = root.SZQ = root.SZQ || [], P = root.SZPQ = root.SZPQ || [];',
      '  const D = ' + json.dumps(out_q, ensure_ascii=False) + ';',
      '  for (const e of D) { const v = e.v; delete e.v; e.gen = () => v; const known = Q.find(q => q.ch === e.ch && q.leaf === e.leaf); e.topic = known ? known.topic : e.leaf; (e.written ? P : Q).push(e); }',
      '  root.SZPAPERS = ' + json.dumps(papers, ensure_ascii=False) + ';',
      '  root.SZPAPERS.links = ' + json.dumps(OFFICIAL) + ';',
      '})(typeof window !== "undefined" ? window : globalThis);', '']
open(os.path.join(ROOT, 'content', 'pyq.js'), 'w').write('\n'.join(js))
print(len(out_q), 'questions,', sum(1 for e in out_q if e.get('written')), 'written,', len(papers), 'papers:', ', '.join(f"{p['key']} {len(p['ids'])}q/{len(p['order'])} sat/{p['marks']}m" for p in papers))
