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
        # another regional series or set (e.g. 65/2/1) gets its own file and an S<series><set> tag in its ids
        self.tag = '' if code == '65/1/1' else '-S' + ''.join(code.split('/')[1:])
    def q(self, n, ch, leaf, marks, text, opts=None, ans=None, scheme=None, model='', ar=False):
        m = re.fullmatch(r'(\d+)([ab]?)', str(n))
        num, alt = int(m.group(1)), m.group(2)
        pq = f'Q{num}' + (f' ({alt})' if alt else '') + (' (OR)' if alt == 'b' else '')
        fmt = 'ar' if ar else FMT[marks]
        it = {'id': f'MA{ch % 100:02d}-Y{self.year}{self.tag}-Q{num:02d}{alt}', 'ch': ch, 'leaf': leaf, 'mch': ch, 'topic': leaf,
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
        assert not any(x.get('id') == it['id'] for x in self.items), it['id']
        self.items.append(it)
    def ref(self, code, pq):
        # id of the item asked as question pq ('Q5', 'Q23 (a)') in another written paper of the same year
        name = f'math-{self.year}' + ('' if code == '65/1/1' else '-' + code.replace('/', '-'))
        for x in json.load(open(os.path.join(ROOT, 'tools', 'pyq', name + '.json'))):
            if x['pq'] == pq:
                return x.get('id') or x['same']
        raise KeyError((code, pq))
    def same(self, iid, pq):
        # sets 2 and 3: a question repeated from another paper of the year points at that item
        self.items.append({'same': iid, 'pq': pq})
    def save(self):
        nums = {int(re.match(r'Q(\d+)', x['pq']).group(1)) for x in self.items}
        assert nums == set(range(1, 39)), sorted(set(range(1, 39)) - nums)
        name = f'math-{self.year}' + ('' if not self.tag else '-' + self.code.replace('/', '-'))
        p = os.path.join(ROOT, 'tools', 'pyq', name + '.json')
        with open(p, 'w') as f:
            json.dump(self.items, f, ensure_ascii=False, indent=0)
        print(p, len(self.items), 'items')
