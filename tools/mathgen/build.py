"""Build the Maths content files. Usage: python3 tools/mathgen/build.py  (from the repo root or anywhere)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
import mlib
t0 = time.time()
want = sys.argv[1:] or ['u1', 'u2', 'u3']
heads = {'u1': 'Maths Unit I Relations and Functions (301, 302) and Unit II Algebra (303, 304).',
         'u2': 'Maths Unit III Calculus (305 to 309).', 'u3': 'Maths Unit IV Vectors and 3D (310, 311), Unit V LP (312), Unit VI Probability (313).'}
out = {'u1': 'math-1.js', 'u2': 'math-2.js', 'u3': 'math-3.js'}
for u in want:
    __import__(u)
    n = mlib.write(u, os.path.join(ROOT, 'content', out[u]), heads[u])
    print(u, 'templates', n, 'variants', sum(len(d['vars']) for k, d in mlib.STORE[u] if k in ('mcq', 'num')), '%.0fs' % (time.time() - t0))
