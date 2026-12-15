"""Builder for the Computer Science question bank.

Every template is written here with its Python or SQL source. The builder runs the real code (Python 3, SQLite)
to get the correct answer and the wrong answers that common slips would give, then writes plain data files
to content/. Nothing is executed on the student's device.
"""
import html, json, os, sqlite3, subprocess, sys, tempfile
from string import Template

ITEMS, REVIEWS, PROBLEMS = [], {}, []
MIN_VARIANTS = 2


def esc(s):
    return html.escape(str(s), quote=False)


def code(src):
    return '<pre class="code">' + esc(src.strip('\n')) + '</pre>'


def sub(t, p):
    return Template(t).substitute(p) if p is not None else t


def subh(t, p, **extra):
    """Fill a template that holds HTML: the values are escaped, the template is not."""
    d = {k: esc(v) for k, v in (p or {}).items()}
    d.update(extra)
    return Template(t).substitute(d)


def run_py(src, files=None):
    """Run a program in an empty folder. Returns stdout, or None if it fails or prints nothing."""
    with tempfile.TemporaryDirectory() as d:
        for name, text in (files or {}).items():
            with open(os.path.join(d, name), 'w', newline='') as f:
                f.write(text)
        with open(os.path.join(d, 'prog.py'), 'w') as f:
            f.write(src)
        try:
            r = subprocess.run([sys.executable, '-I', 'prog.py'], cwd=d, capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired:
            return None, 'timeout'
        if r.returncode != 0:
            last = r.stderr.strip().split('\n')[-1]
            return None, last
        return r.stdout.rstrip('\n'), None


def fmt_cell(v):
    if v is None:
        return 'NULL'
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else ('%.2f' % v)
    return str(v)


def table_html(cols, rows, caption=None):
    h = '<table class="data">' + ('<caption>' + esc(caption) + '</caption>' if caption else '')
    h += '<tr>' + ''.join('<th>' + esc(c) + '</th>' for c in cols) + '</tr>'
    for r in rows:
        h += '<tr>' + ''.join('<td>' + esc(fmt_cell(c)) + '</td>' for c in r) + '</tr>'
    if not rows:
        h += '<tr><td colspan="%d">Empty set (no rows)</td></tr>' % len(cols)
    return h + '</table>'


DBS = {}


def db(name, setup, show):
    DBS[name] = (setup, show)


def run_sql(dbname, query, after=None):
    """Run one statement on a fresh copy of the sample database. after: a SELECT to show the effect of a change."""
    con = sqlite3.connect(':memory:')
    con.execute('PRAGMA foreign_keys = ON')
    try:
        con.executescript(DBS[dbname][0])
        cur = con.execute(query)
        if after:
            cur = con.execute(after)
        cols = [c[0] for c in cur.description] if cur.description else []
        return cols, [tuple(r) for r in cur.fetchall()], None
    except sqlite3.Error as e:
        return None, None, str(e)
    finally:
        con.close()


def show_db(dbname, only=None):
    con = sqlite3.connect(':memory:')
    con.executescript(DBS[dbname][0])
    out = ''
    for t in (only or DBS[dbname][1]):
        cur = con.execute('SELECT * FROM ' + t)
        out += table_html([c[0] for c in cur.description], cur.fetchall(), 'Table: ' + t)
    con.close()
    return out


def add(meta, variants):
    if len(variants) < (1 if meta.pop('single', False) else MIN_VARIANTS):
        PROBLEMS.append('%s: only %d usable variants' % (meta['id'], len(variants)))
    if any(i['id'] == meta['id'] for i in ITEMS):
        PROBLEMS.append('duplicate id ' + meta['id'])
    for v in variants:
        if 'traps' in v:
            okset = {str(v['out']).strip().lower()} | {str(x).strip().lower() for x in v.get('alts', [])}
            seen, keep = set(), []
            for t in v['traps']:
                k = str(t['o']).strip().lower()
                if k not in okset and k not in seen:
                    seen.add(k)
                    keep.append(t)
            v['traps'] = keep
    meta['v'] = variants
    ITEMS.append(meta)


def meta_of(id, ch, topic, leaf, skill, diff, novel=False, type=None):
    m = dict(id=id, ch=ch, topic=topic, leaf=leaf, skill=skill, diff=diff)
    if novel:
        m['novel'] = True
    if type:
        m['type'] = type
    return m


def out(id, ch, topic, leaf, diff, src, params, traps=(), text='What does this code print?', hints=(), sol='',
        mode='type', files=None, skill='output', novel=False, wrong=(), show_files=True, single=False, pre='', swap=()):
    """Predict the output. traps: (label, old, new) edits to the program that model a common slip.
    pre and swap let a MySQL program be checked against SQLite: pre is hidden set-up code, swap replaces the
    connection lines shown to the student with their SQLite equivalents for the run."""
    def prep(x):
        for a, b in swap:
            x = x.replace(a, b)
        return pre + x
    vs = []
    for p in params:
        s = sub(src, p)
        fl = {k: sub(v, p) for k, v in (files or {}).items()}
        o, err = run_py(prep(s), fl)
        if o is None or o == '':
            PROBLEMS.append('%s %s: program failed (%s)' % (id, p, err))
            continue
        bad, seen = [], {o}
        for label, old, new in traps:
            if sub(old, p) not in s:
                PROBLEMS.append('%s: trap text not found: %s' % (id, old))
                continue
            w, _ = run_py(prep(s.replace(sub(old, p), sub(new, p))), fl)
            if w and w not in seen:
                seen.add(w)
                bad.append((w, label))
        for w, label in wrong:
            w = sub(w, p)
            if w not in seen:
                seen.add(w)
                bad.append((w, label))
        ftxt = ''
        if fl and show_files:
            ftxt = ''.join('<p class="small">The file <code>%s</code> contains:</p>%s' % (esc(k), code(v)) for k, v in fl.items())
        v = dict(text=sub(text, p) + ftxt + code(s), hints=[subh(h, p) for h in hints], sol=subh(sol, p, out=esc(o)))
        if mode == 'mcq':
            if len(bad) < 2:
                PROBLEMS.append('%s %s: fewer than 2 wrong options' % (id, p))
                continue
            v['opts'] = [dict(t=code(o), ok=True)] + [dict(t=code(w), mc=l) for w, l in bad[:3]]
        else:
            v['out'] = o
            v['traps'] = [dict(o=w, mc=l) for w, l in bad]
        vs.append(v)
    m = meta_of(id, ch, topic, leaf, skill, diff, novel)
    m['single'] = single
    add(m, vs)


def mcq(id, ch, topic, leaf, diff, variants, skill='concept', hints=(), novel=False, ok_py=None, bad_py=None, single=False):
    """Multiple choice. variants: dicts with text, right, wrong=[(text, misconception)], sol, optional code.
    ok_py / bad_py in a variant are programs that must run cleanly / must fail with the named error."""
    vs = []
    for d in variants:
        if 'ok_py' in d:
            o, err = run_py(d['ok_py'], d.get('files'))
            if err:
                PROBLEMS.append('%s: ok_py failed: %s' % (id, err))
        if 'bad_py' in d:
            srcb, name = d['bad_py']
            o, err = run_py(srcb, d.get('files'))
            if not err or name not in err:
                PROBLEMS.append('%s: bad_py expected %s, got %s' % (id, name, err))
        t = d['text'] + (code(d['code']) if d.get('code') else '') + d.get('after', '')
        opts = [dict(t=d['right'], ok=True)] + [dict(t=w, mc=l) for w, l in d['wrong']]
        if len({o['t'] for o in opts}) != len(opts) or len(opts) < 3:
            PROBLEMS.append('%s: options not distinct or too few' % id)
        vs.append(dict(text=t, opts=opts, hints=list(d.get('hints', hints)), sol=d['sol']))
    m = meta_of(id, ch, topic, leaf, skill, diff, novel)
    m['single'] = single
    add(m, vs)


def fill(id, ch, topic, leaf, diff, variants, skill='code', hints=(), novel=False, single=False):
    """Type the missing piece of code. variants: dicts with text, code containing ____, answer, alts, expect (optional
    exact output), files, sol. Every accepted answer is put into the program and run."""
    vs = []
    for d in variants:
        answers = [d['answer']] + list(d.get('alts', []))
        base = None
        okv = True
        for a in answers:
            o, err = run_py(d['code'].replace('____', a), d.get('files'))
            if err or (base is not None and o != base) or ('expect' in d and o != d['expect']):
                PROBLEMS.append('%s: answer %r gives %r %s' % (id, a, o, err or ''))
                okv = False
            base = o if base is None else base
        for w, l in d.get('traps', []):
            o, err = run_py(d['code'].replace('____', w), d.get('files'))
            if not err and o == base:
                PROBLEMS.append('%s: trap %r also works' % (id, w))
        if not okv:
            continue
        ftxt = ''.join('<p class="small">The file <code>%s</code> contains:</p>%s' % (esc(k), code(v)) for k, v in (d.get('files') or {}).items()) if d.get('show_files', True) else ''
        want = '<p class="small">It must print:</p>' + code(base) if base and d.get('show_out', True) else ''
        v = dict(text=d['text'] + ftxt + code(d['code']) + want, out=d['answer'], alts=list(d.get('alts', [])),
                 traps=[dict(o=w, mc=l) for w, l in d.get('traps', [])], hints=list(d.get('hints', hints)),
                 sol=d['sol'], note='Type only the missing part, exactly as Python needs it.', err='Syntax recall')
        vs.append(v)
    m = meta_of(id, ch, topic, leaf, skill, diff, novel)
    m['single'] = single
    add(m, vs)


def typed(id, ch, topic, leaf, diff, variants, skill='recall', hints=(), ci=True, single=False):
    """Short typed answer with a fixed key (a keyword, a full form, a number). No program to run."""
    vs = []
    for d in variants:
        v = dict(text=d['text'] + (code(d['code']) if d.get('code') else ''), out=d['answer'], alts=list(d.get('alts', [])), ci=ci,
                 traps=[dict(o=w, mc=l) for w, l in d.get('traps', [])], hints=list(d.get('hints', hints)), sol=d['sol'],
                 note=d.get('note', 'Type the answer in a word or a short phrase.'), err=d.get('err', 'Recall slip'))
        vs.append(v)
    m = meta_of(id, ch, topic, leaf, skill, diff)
    m['single'] = single
    add(m, vs)


def sql(id, ch, topic, leaf, diff, dbname, query, params=(None,), traps=(), text='What does this query return?', hints=(), sol='',
        show=None, after=None, skill='query', novel=False, mode=None, wrong=(), single=False):
    """Predict the result of a query on a sample table. Single values are typed, tables are picked from options."""
    vs = []
    for p in params:
        q = sub(query, p)
        cols, rows, err = run_sql(dbname, q, sub(after, p) if after else None)
        if err:
            PROBLEMS.append('%s: query failed: %s' % (id, err))
            continue
        one = len(rows) == 1 and len(cols) == 1
        key = (tuple(cols), tuple(rows))
        bad, seen = [], {key}
        for label, old, new in traps:
            if sub(old, p) not in q:
                PROBLEMS.append('%s: trap text not found: %s' % (id, old))
                continue
            c2, r2, e2 = run_sql(dbname, q.replace(sub(old, p), sub(new, p)), sub(after, p) if after else None)
            if e2 or (tuple(c2), tuple(r2)) in seen:
                continue
            if one and not (len(r2) == 1 and len(c2) == 1):
                continue
            seen.add((tuple(c2), tuple(r2)))
            bad.append((c2, r2, label))
        v = dict(text=sub(text, p) + show_db(dbname, show) + code(q), hints=[subh(h, p) for h in hints])
        typed_mode = (mode or ('type' if one else 'mcq')) == 'type'
        if typed_mode:
            val = rows[0][0]
            o = fmt_cell(val)
            if isinstance(val, float) and val != int(val):
                o = ('%.4f' % val).rstrip('0').rstrip('.')
                v['alts'] = ['%.2f' % val, '%.3f' % val, '%.4f' % val]
            elif isinstance(val, float):
                v['alts'] = [o + '.0', o + '.00', o + '.0000']
            v['out'] = o
            v['ci'] = True
            v['traps'] = [dict(o=fmt_cell(r2[0][0]), mc=l) for c2, r2, l in bad] + [dict(o=sub(w, p), mc=l) for w, l in wrong]
            v['note'] = 'Type the single value the query returns.'
            v['err'] = 'Query traced incorrectly'
            v['sol'] = subh(sol, p, out=esc(o))
        else:
            if len(bad) < 2:
                PROBLEMS.append('%s %s: fewer than 2 wrong results' % (id, p))
                continue
            v['opts'] = [dict(t=table_html(cols, rows), ok=True)] + [dict(t=table_html(c2, r2), mc=l) for c2, r2, l in bad[:3]]
            v['sol'] = subh(sol, p, out=str(len(rows)))
        vs.append(v)
    m = meta_of(id, ch, topic, leaf, skill, diff, novel)
    m['single'] = single or len(params) == 1
    add(m, vs)


def order(id, ch, topic, leaf, diff, variants, lang='py', skill='code', hints=(), novel=False, single=False):
    """Put the lines of a program, or the clauses of a query, in order. The assembled code is run to check it."""
    vs = []
    for d in variants:
        steps = d['steps']
        if lang == 'py':
            o, err = run_py('\n'.join(steps), d.get('files'))
            if err or not o:
                PROBLEMS.append('%s: ordered program failed: %s' % (id, err))
                continue
            t = d['text'] + '<p class="small">When the lines are in order, the program prints:</p>' + code(o)
        else:
            cols, rows, err = run_sql(d['db'], ' '.join(steps))
            if err or not rows:
                PROBLEMS.append('%s: ordered query failed: %s' % (id, err))
                continue
            t = d['text'] + show_db(d['db'], d.get('show')) + '<p class="small">Result wanted:</p>' + table_html(cols, rows)
        vs.append(dict(text=t, steps=['<code>' + esc(s) + '</code>' for s in steps], hints=list(d.get('hints', hints)), sol=d['sol']))
    m = meta_of(id, ch, topic, leaf, skill, diff, novel, type='order')
    m['single'] = single
    add(m, vs)


def review(ch, leaf, title, idea, f, trap, hook):
    REVIEWS['%d:%s' % (ch, leaf)] = dict(title=title, idea=idea, f=[esc(x) for x in f], trap=trap, hook=hook)


def write(path, items):
    js = ('/* Computer Science question bank. Generated by tools/cs_build.py: every answer here was produced by running the\n'
          '   real Python or SQL at build time. Do not edit by hand. */\n'
          '(function (root) {\n  const Q = root.SZQ = root.SZQ || [];\n  const D = ' + json.dumps(items, ensure_ascii=False, separators=(',', ':')) +
          ';\n  for (const d of D) { const v = d.v; delete d.v; d.gen = r => v[Math.floor(r() * v.length)]; Q.push(d); }\n'
          "})(typeof window !== 'undefined' ? window : globalThis);\n")
    open(path, 'w').write(js)


def write_reviews(path):
    js = ('/* Computer Science topic notes. Generated by tools/cs_build.py. */\n(function (root) {\n  const R = root.SZR = root.SZR || {};\n  Object.assign(R, ' +
          json.dumps(REVIEWS, ensure_ascii=False, separators=(',', ':')) + ");\n})(typeof window !== 'undefined' ? window : globalThis);\n")
    open(path, 'w').write(js)
