"""Build the Computer Science content files. Run from the repository root: python3 tools/cs_build.py"""
import os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cslib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = {'cs-u1.js': ['cs_u1a', 'cs_u1b'], 'cs-u23.js': ['cs_u2', 'cs_u3']}
for fn, mods in PARTS.items():
    start = len(cslib.ITEMS)
    for m in mods:
        try:
            importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name != m: raise
            print('skipped', m)
    cslib.write(os.path.join(ROOT, 'content', fn), cslib.ITEMS[start:])
cslib.write_reviews(os.path.join(ROOT, 'content', 'cs-reviews.js'))
per = {}
for i in cslib.ITEMS:
    per[i['ch']] = per.get(i['ch'], 0) + 1
    if '%d:%s' % (i['ch'], i['leaf']) not in cslib.REVIEWS:
        cslib.PROBLEMS.append('no review for %s:%s' % (i['ch'], i['leaf']))
print('templates', len(cslib.ITEMS), 'variants', sum(len(i['v']) for i in cslib.ITEMS), 'reviews', len(cslib.REVIEWS), 'per chapter', per)
for p in cslib.PROBLEMS: print('PROBLEM', p)
sys.exit(1 if cslib.PROBLEMS else 0)
