"""Maths content builder for Board Ready 12 (CBSE 041, chapters 301 to 313).

Templates are Python functions that draw small, hand-workable numbers and return a question with LaTeX text.
Every answer that can be computed is computed or checked with SymPy, and every wrong option is checked to be
really wrong (not equal to the answer, and not equal to another option). A failed check stops the build.
Output: content/math-1.js, math-2.js, math-3.js (generated, do not edit by hand). Run: python3 tools/mathgen/build.py
"""
import random, re, json, math
import sympy as sp
from sympy import latex, Rational as Q, sqrt, pi, sin, cos, tan, exp, log, asin, acos, atan, Matrix, symbols, Integer

x, y, t = symbols('x y t', real=True)
STORE = {}          # unit -> list of records
CUR = {'unit': None, 'ch': None, 'leaf': None}
COUNT = {}


class Skip(Exception):
    """Raised by a template when the drawn numbers are not usable; the builder draws again."""


def unit(name):
    CUR['unit'] = name
    STORE.setdefault(name, [])


def tex(e):
    if isinstance(e, str):
        return e
    if isinstance(e, sp.MatrixBase):
        return latex(e, mat_delim='[', mat_str='matrix')
    return tidy(latex(e, inv_trig_style='power', ln_notation=False))


_FN = re.compile(r'\\(sin|cos|tan|cot|sec|csc|log)\{\\left\(([a-z]) \\right\)\}')


_FNP = re.compile(r'\\(sin|cos|tan|cot|sec|csc)\^\{(\d+)\}\{\\left\(([a-z]) \\right\)\}')


def tidy(s):
    """Write sin x, log t (NCERT style) in place of SymPy's sin(x) with brackets, when the argument is one letter."""
    s = _FN.sub(lambda m: '\\' + m.group(1) + ' ' + m.group(2), s)
    s = _FNP.sub(lambda m: '\\' + m.group(1) + '^{' + m.group(2) + '} ' + m.group(3), s)
    return s.replace('\\csc', '\\operatorname{cosec}')


def M(e):
    return r'\(' + tex(e) + r'\)'


def DM(e):
    return r'\[' + tex(e) + r'\]'


def note(ch, leaf, title, idea, f, trap, hook):
    CUR['ch'], CUR['leaf'] = ch, leaf
    STORE[CUR['unit']].append(('note', dict(ch=ch, leaf=leaf, title=title, idea=idea, f=f, trap=trap, hook=hook)))


def _key(kind):
    ch, leaf = CUR['ch'], CUR['leaf']
    base = 'MA%02d-%s-%s' % (ch % 100, leaf, kind)
    COUNT[base] = COUNT.get(base, 0) + 1
    return base + str(COUNT[base])


def _num_zero(e, syms=None):
    """True when e is zero: exact simplify, then a numeric check at several points."""
    if isinstance(e, sp.MatrixBase):
        return all(_num_zero(v) for v in e)
    e = sp.sympify(e)
    try:
        if sp.simplify(e) == 0:
            return True
    except Exception:
        pass
    fs = sorted(e.free_symbols, key=str)
    if not fs:
        v = complex(sp.N(e, 30))
        return abs(v) < 1e-9
    R = random.Random(5)
    for _ in range(6):
        sub = {s: sp.Float(R.uniform(0.2, 0.9)) for s in fs}
        try:
            v = complex(sp.N(e.subs(sub), 30))
        except Exception:
            return False
        if abs(v) > 1e-8:
            return False
    return True


def same(a, b, mode='eq'):
    if isinstance(a, str) or isinstance(b, str):
        return a == b
    if isinstance(a, sp.MatrixBase) or isinstance(b, sp.MatrixBase):
        if not (isinstance(a, sp.MatrixBase) and isinstance(b, sp.MatrixBase)) or a.shape != b.shape:
            return False
        return _num_zero(a - b)
    if mode == 'anti':
        return _num_zero(sp.diff(sp.sympify(a) - sp.sympify(b), x))
    return _num_zero(sp.sympify(a) - sp.sympify(b))


def opt_text(v, mode):
    if isinstance(v, str):
        return v
    s = M(v)
    if mode == 'anti':
        s = r'\(' + abslog(tex(v)) + r' + C\)'
    return s


def abslog(s):
    s = re.sub(r'\\log ([a-z])(?![a-z])', r'\\log|\1|', s)
    return re.sub(r'\\log\{\\left\((.*?)\\right\)\}', r'\\log\\left|\1\\right|', s)


def _check_options(name, a, ws, mode):
    allv = [a] + list(ws)
    for i in range(len(allv)):
        for j in range(i + 1, len(allv)):
            if same(allv[i], allv[j], mode):
                raise AssertionError('%s: option %d equals option %d (%s | %s)' % (name, i, j, allv[i], allv[j]))
    texts = [opt_text(v, mode) for v in allv]
    if len(set(texts)) != len(texts):
        raise AssertionError('%s: duplicate option text %s' % (name, texts))
    return texts


def _variants(fn, n, tries=400):
    out, seen = [], set()
    for s in range(tries):
        if len(out) >= n:
            break
        R = random.Random(1000003 * (s + 1) + sum(map(ord, fn.__name__)))
        try:
            d = fn(R)
        except Skip:
            continue
        if d['q'] in seen:
            continue
        seen.add(d['q'])
        out.append(d)
    if not out:
        raise AssertionError(fn.__name__ + ': no variants')
    return out


def mcq(skill, diff, mc, hint, n=8, mode='eq', minv=1):
    """Decorator. fn(R) -> dict(q, a, w=[3 wrong], sol, check=True, hint=optional). a and w may be SymPy objects or strings."""
    def deco(fn):
        key = _key('m')
        vs = []
        for d in _variants(fn, n):
            if d.get('check', True) is not True:
                raise AssertionError('%s: answer check failed for %s' % (fn.__name__, d['q']))
            texts = _check_options(fn.__name__, d['a'], d['w'], d.get('mode', mode))
            vs.append([d['q']] + texts + [d['sol']] + ([d['hint']] if d.get('hint') else []))
        if len(vs) < minv:
            raise AssertionError(fn.__name__ + ': too few variants')
        STORE[CUR['unit']].append(('mcq', dict(key=key, ch=CUR['ch'], leaf=CUR['leaf'], skill=skill, diff=diff, mc=mc, hint=hint, vars=vs)))
        return fn
    return deco


def fixed(skill, diff, mc, hint, rows):
    """Hand-written multiple choice variants: rows of [question, right, wrong, wrong, wrong, solution]."""
    key = _key('m')
    for r in rows:
        assert len(r) == 6 and len(set(r[1:5])) == 4, r
    STORE[CUR['unit']].append(('mcq', dict(key=key, ch=CUR['ch'], leaf=CUR['leaf'], skill=skill, diff=diff, mc=mc, hint=hint, vars=[list(r) for r in rows])))


def num(skill, diff, fopts, hint, n=8):
    """Decorator for typed exact answers. fn(R) -> dict(q, ans (rational SymPy number), sol, check=True)."""
    assert len(fopts) == 4 and len(set(fopts)) == 4
    def deco(fn):
        key = _key('n')
        vs = []
        for d in _variants(fn, n):
            if d.get('check', True) is not True:
                raise AssertionError('%s: answer check failed for %s' % (fn.__name__, d['q']))
            a = sp.nsimplify(d['ans'])
            if not a.is_rational:
                raise AssertionError('%s: answer is not rational: %s' % (fn.__name__, a))
            show = str(a) if a.is_integer else M(a)
            vs.append([d['q'], float(a), show, d['sol']])
        STORE[CUR['unit']].append(('num', dict(key=key, ch=CUR['ch'], leaf=CUR['leaf'], skill=skill, diff=diff, fopts=fopts, hint=hint, vars=vs)))
        return fn
    return deco


def ar(A, R_, ans, why, leaf=None):
    assert ans in 'abcd'
    leaf = leaf or CUR['leaf']
    key = 'MA%02d-ar-%s' % (CUR['ch'] % 100, leaf)
    COUNT[key] = COUNT.get(key, 0) + 1
    if COUNT[key] > 1:
        key += str(COUNT[key])
    STORE[CUR['unit']].append(('ar', dict(key=key, ch=CUR['ch'], leaf=leaf, A=A, R=R_, ans=ans, why=why)))


# ---------- output ----------
_MATH = re.compile(r'(\\\(.*?\\\)|\\\[.*?\\\])', re.S)


def html_safe(s):
    """Inside maths, & < > must reach the page as text: escape them so innerHTML keeps them."""
    if not isinstance(s, str):
        return s
    return _MATH.sub(lambda m: m.group(0).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'), s)


def deep(o):
    if isinstance(o, str):
        return html_safe(o.replace("\\'", "'"))
    if isinstance(o, list):
        return [deep(v) for v in o]
    if isinstance(o, dict):
        return {k: deep(v) for k, v in o.items()}
    return o


def js(o):
    return json.dumps(deep(o), ensure_ascii=False)


def write(unit_name, path, header):
    lines = ['/* ' + header + '\n   GENERATED by tools/mathgen/build.py from tools/mathgen/' + unit_name + '.py. Do not edit by hand. */',
             '(function (root) {', '  const M = root.SZMATH;']
    for kind, d in STORE[unit_name]:
        if kind == 'note':
            lines.append('  M.note(%d, %s, %s, %s, %s, %s, %s);' % (d['ch'], js(d['leaf']), js(d['title']), js(d['idea']), js(d['f']), js(d['trap']), js(d['hook'])))
        elif kind == 'mcq':
            lines.append('  M.mcq(%s, %d, %s, %s, %d, %s, %s, %s);' % (js(d['key']), d['ch'], js(d['leaf']), js(d['skill']), d['diff'], js(d['mc']), js(d['hint']), js(d['vars'])))
        elif kind == 'num':
            lines.append('  M.num(%s, %d, %s, %s, %d, %s, %s, %s);' % (js(d['key']), d['ch'], js(d['leaf']), js(d['skill']), d['diff'], js(d['fopts']), js(d['hint']), js(d['vars'])))
        elif kind == 'ar':
            lines.append('  M.ar(%s, %d, %s, %s, %s, %s, %s);' % (js(d['key']), d['ch'], js(d['leaf']), js(d['A']), js(d['R']), js(d['ans']), js(d['why'])))
    lines.append('})(typeof window !== \'undefined\' ? window : globalThis);')
    open(path, 'w').write('\n'.join(lines) + '\n')
    return len([1 for k, _ in STORE[unit_name] if k != 'note'])


# ---------- helpers for templates ----------
def pick(R, xs):
    return R.choice(list(xs))


def nz(R, lo, hi, avoid=(0,)):
    while True:
        v = R.randint(lo, hi)
        if v not in avoid:
            return v


def sgn(v):
    return '+' if v >= 0 else '-'


def lin(a, b, var='x'):
    """a var + b as LaTeX with tidy signs."""
    return tex(sp.sympify(a) * symbols(var) + b)


def frac_t(a):
    return tex(sp.nsimplify(a))


def pick_wrong(R, a, cands, k=3, mode='eq'):
    """Choose k distinct candidates that differ from a and from each other."""
    out = []
    for c in cands:
        if c is None:
            continue
        if same(c, a, mode) or any(same(c, o, mode) for o in out):
            continue
        if isinstance(c, str) or opt_text(c, mode) not in [opt_text(o, mode) for o in out] + [opt_text(a, mode)]:
            out.append(c)
        if len(out) == k:
            return out
    raise Skip()


QUADS = [(1, 2, 2, 3), (2, 3, 6, 7), (1, 4, 8, 9), (4, 4, 7, 9), (2, 6, 9, 11), (6, 6, 7, 11), (2, 10, 11, 15), (3, 4, 12, 13), (2, 1, 2, 3), (6, 2, 3, 7)]


def quad(R):
    a, b, c, n = pick(R, QUADS)
    v = [a, b, c]
    R.shuffle(v)
    v = [s * R.choice([1, -1]) for s in v]
    return v, n


def vec_t(v):
    """(a, b, c) -> a i + b j + c k in LaTeX."""
    parts = []
    for c, e in zip(v, [r'\hat{i}', r'\hat{j}', r'\hat{k}']):
        c = sp.nsimplify(c)
        if c == 0:
            continue
        cs = '' if c == 1 else '-' if c == -1 else tex(c)
        if parts and not cs.startswith('-'):
            cs = '+ ' + cs
        elif parts:
            cs = '- ' + cs[1:]
        parts.append(cs + e)
    return ' '.join(parts) if parts else r'\vec{0}'
