"""Helpers for the Maths past papers (CBSE 041, paper 65/1/1). Every question here is written in OUR OWN WORDS;
only the mathematics (numbers, matrices, functions) is kept so the question can be checked against the official paper.
Answers to objective questions were checked against the official CBSE marking scheme; written answers with SymPy
(substitution and numeric checks). Output: tools/pyq/math-<year>.json, read by tools/pyq_build.py."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
FMT = {1: 'mcq', 2: 'sa2', 3: 'sa3', 5: 'la5', 4: 'case4'}

class Paper:
    def __init__(self, year, code='65/1/1'):
        self.year, self.code, self.items = year, code, []
    def q(self, n, ch, leaf, marks, text, opts=None, ans=None, scheme=None, model='', ar=False):
        m = re.fullmatch(r'(\d+)([ab]?)', str(n))
        num, alt = int(m.group(1)), m.group(2)
        pq = f'Q{num}' + (f' ({alt})' if alt else '') + (' (OR)' if alt == 'b' else '')
        fmt = 'ar' if ar else FMT[marks]
        it = {'id': f'MA{ch % 100:02d}-Y{self.year}-Q{num:02d}{alt}', 'ch': ch, 'leaf': leaf, 'mch': ch, 'topic': leaf,
              'marks': marks, 'fmt': fmt, 'paper': f'CBSE {self.year} · {self.code}', 'pq': pq, 'text': text, 'model': model}
        if opts is not None or ar:
            it['opts'] = opts or ['A', 'B', 'C', 'D']
            it['ans'] = 'ABCD'.index(ans)
        else:
            it['scheme'] = [list(s) for s in scheme]
            tot = sum(s[1] for s in scheme)
            assert abs(tot - marks) < 1e-9, (it['id'], tot, marks)
        for s in [text, model] + (it.get('opts') or []) + [s[0] for s in it.get('scheme', [])]:
            assert s.count('\\(') == s.count('\\)'), (it['id'], s)
            assert '\\\'' not in s, it['id']
        assert not any(x['id'] == it['id'] for x in self.items), it['id']
        self.items.append(it)
    def save(self):
        nums = {int(re.match(r'Q(\d+)', x['pq']).group(1)) for x in self.items}
        assert nums == set(range(1, 39)), sorted(set(range(1, 39)) - nums)
        p = os.path.join(ROOT, 'tools', 'pyq', f'math-{self.year}.json')
        json.dump(self.items, open(p, 'w'), ensure_ascii=False, indent=0)
        print(p, len(self.items), 'items')
