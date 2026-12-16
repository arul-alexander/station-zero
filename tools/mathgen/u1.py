"""Unit I Relations and Functions (301, 302) and Unit II Algebra (303, 304)."""
from mlib import *
import itertools

unit('u1')

# ======================= 301 Relations and Functions =======================
note(301, 'relation-types', 'Reflexive, symmetric, transitive',
     r'A relation \(R\) on a set \(A\) is <b>reflexive</b> if \((a,a) \in R\) for every \(a \in A\), <b>symmetric</b> if \((a,b) \in R\) gives \((b,a) \in R\), and <b>transitive</b> if \((a,b), (b,c) \in R\) give \((a,c) \in R\). All three together make an <b>equivalence relation</b>.',
     [r'Reflexive: \((a,a) \in R\ \forall a \in A\)', r'Symmetric: \((a,b) \in R \Rightarrow (b,a) \in R\)', r'Transitive: \((a,b),(b,c) \in R \Rightarrow (a,c) \in R\)'],
     r'Checking reflexivity only for elements that appear in \(R\). Every element of \(A\) needs its pair \((a,a)\).',
     'Reflexive: me to me. Symmetric: you to me if me to you. Transitive: a chain gives a shortcut.')

def rel_props(A, Rl):
    S = set(Rl)
    ref = all((a, a) in S for a in A)
    sym = all((b, a) in S for (a, b) in S)
    tra = all((a, d) in S for (a, b) in S for (c, d) in S if b == c)
    return ref, sym, tra

def props_text(p):
    names = ['reflexive', 'symmetric', 'transitive']
    yes = [n for n, v in zip(names, p) if v]
    no = [n for n, v in zip(names, p) if not v]
    if not no:
        return 'reflexive, symmetric and transitive (an equivalence relation)'
    if not yes:
        return 'neither reflexive, nor symmetric, nor transitive'
    return ' and '.join(yes) + ', but not ' + ' and not '.join(no)

@mcq('concept', 2, 'Checks the property only for some pairs', r'Test each property one by one: every \((a,a)\)? every reverse pair? every chain \((a,b),(b,c)\)?', n=10)
def rel_check(R):
    A = [1, 2, 3]
    pairs = [(a, b) for a in A for b in A]
    k = R.randint(3, 6)
    Rl = sorted(R.sample(pairs, k))
    p = rel_props(A, Rl)
    right = props_text(p)
    others = [props_text(q) for q in itertools.product([True, False], repeat=3) if q != p]
    R.shuffle(others)
    S = r'\{' + ', '.join('(%d, %d)' % ab for ab in Rl) + r'\}'
    why = []
    why.append('Reflexive: ' + ('yes, (1, 1), (2, 2) and (3, 3) are all in R.' if p[0] else 'no, ' + ', '.join('(%d, %d)' % (a, a) for a in A if (a, a) not in Rl) + ' missing.'))
    miss = [(b, a) for (a, b) in Rl if (b, a) not in Rl]
    why.append('Symmetric: ' + ('yes, every pair has its reverse.' if p[1] else 'no, (%d, %d) is in R but (%d, %d) is not.' % (miss[0][1], miss[0][0], miss[0][0], miss[0][1])))
    br = [((a, b), (b, d)) for (a, b) in Rl for (c, d) in Rl if b == c and (a, d) not in Rl]
    why.append('Transitive: ' + ('yes, every chain closes.' if p[2] else 'no, (%d, %d) and (%d, %d) are in R but (%d, %d) is not.' % (br[0][0] + br[0][1] + (br[0][0][0], br[0][1][1]))))
    return dict(q=r'On the set \(A = \{1, 2, 3\}\), the relation \(R = %s\) is' % S, a=right, w=others[:3], sol=' '.join(why))

fixed('concept', 1, 'Mixes up the empty, identity and universal relations', 'Write out what each relation contains for a set with two elements, then test the three properties.', [
    [r'The empty relation on a non-empty set \(A\) is', 'symmetric and transitive, but not reflexive', 'reflexive, symmetric and transitive', 'reflexive only', 'not symmetric', r'No pair \((a,a)\) is present, so it is not reflexive. Symmetry and transitivity have no pair that could break them, so both hold.'],
    [r'The universal relation \(A \times A\) on a set \(A\) is', 'an equivalence relation', 'reflexive but not symmetric', 'symmetric but not transitive', 'neither reflexive nor transitive', 'Every possible pair is in it, so every pair it could need is present: reflexive, symmetric and transitive.'],
    [r'The identity relation \(\{(a,a) : a \in A\}\) on \(A\) is', 'an equivalence relation', 'reflexive but not symmetric', 'symmetric but not reflexive', 'transitive but not reflexive', r'It has every \((a,a)\), each pair is its own reverse, and every chain \((a,a),(a,a)\) closes on \((a,a)\).'],
    [r'The relation "is less than" on the set of real numbers is', 'transitive, but not reflexive and not symmetric', 'reflexive and transitive', 'an equivalence relation', 'symmetric and transitive', r'\(a < a\) is false, and \(a < b\) does not give \(b < a\). But \(a < b\), \(b < c\) give \(a < c\).'],
    [r'The relation \(R = \{(a, b) : a \le b\}\) on \(\mathbb{R}\) is', 'reflexive and transitive, but not symmetric', 'an equivalence relation', 'symmetric only', 'reflexive and symmetric, but not transitive', r'\(a \le a\) holds and \(\le\) chains, but \(1 \le 2\) does not give \(2 \le 1\).'],
])

note(301, 'equivalence', 'Equivalence relations and classes',
     r'An equivalence relation splits a set into disjoint <b>equivalence classes</b>. The class \([a]\) holds every element related to \(a\). Congruence modulo \(n\) on \(\mathbb{Z}\) gives \(n\) classes: the remainders \(0, 1, \dots, n-1\).',
     [r'\(a R b \iff n \mid (a - b)\) is an equivalence relation on \(\mathbb{Z}\)', r'\([a] = \{x : x R a\}\)', 'Two classes are either equal or disjoint'],
     'Writing the class as a single number. A class is a set.', 'Same remainder, same class.')

@mcq('concept', 2, 'Picks the multiples of n in place of the numbers with the same remainder', r'The class of \(k\) holds every integer that leaves the same remainder as \(k\) on division by \(n\).', n=10)
def eq_class(R):
    n = R.randint(2, 6); k = R.randint(1, n - 1) if n > 2 else 1
    def cls(r, step):
        r = r % step
        return r'\{\dots, %d, %d, %d, %d, \dots\}' % (r - step, r, r + step, r + 2 * step)
    right = M(cls(k, n))
    w = [M(cls(0, n)), M(cls(k, n + 1)), M(r'\{%d\}' % k)]
    if n == 2:
        w[1] = M(cls(k, 4))
    return dict(q=r'On \(\mathbb{Z}\), \(R = \{(a, b) : %d \text{ divides } a - b\}\). The equivalence class \([%d]\) is' % (n, k), a=right, w=w,
                sol=r'\(x \in [%d]\) when \(%d\) divides \(x - %d\), so \(x = %d + %dm\) for an integer \(m\): \(%s\). There are %d classes in all.' % (k, n, k, k, n, cls(k, n), n))

ar(r'The relation \(R = \{(a, b) : a - b \text{ is even}\}\) on \(\mathbb{Z}\) is an equivalence relation.', r'\(a - a = 0\) is even; if \(a - b\) is even so is \(b - a\); and \((a - b) + (b - c) = a - c\).', 'a',
   'All three properties follow from the facts in R, so R is the reason A holds.')

note(301, 'function-types', 'One-one and onto functions',
     r'\(f : A \to B\) is <b>one-one</b> (injective) if \(f(x_1) = f(x_2) \Rightarrow x_1 = x_2\). It is <b>onto</b> (surjective) if every \(y \in B\) has some \(x\) with \(f(x) = y\). Both together: <b>bijective</b>. The codomain matters for onto.',
     [r'One-one: \(f(x_1) = f(x_2) \Rightarrow x_1 = x_2\)', r'Onto: range of \(f\) = codomain', r'For finite \(A, B\) with \(|A| = |B|\): one-one \(\iff\) onto'],
     r'Showing one-one with a single example. Use the definition with \(x_1, x_2\); one counter example is enough only to disprove it.',
     'One-one: no two arrows land on the same point. Onto: no point of B is left out.')

FUNS = [
    (r'f : \mathbb{R} \to \mathbb{R},\ f(x) = %s' % lin(3, -2), 'one-one and onto', r'\(3x_1 - 2 = 3x_2 - 2 \Rightarrow x_1 = x_2\); and \(y = 3x - 2\) gives \(x = \frac{y + 2}{3} \in \mathbb{R}\) for every \(y\).'),
    (r'f : \mathbb{R} \to \mathbb{R},\ f(x) = x^2', 'neither one-one nor onto', r'\(f(-1) = f(1)\), so not one-one; \(-1\) has no pre-image, so not onto.'),
    (r'f : \mathbb{R} \to \mathbb{R},\ f(x) = x^3', 'one-one and onto', r'\(x_1^3 = x_2^3 \Rightarrow x_1 = x_2\), and every real \(y\) has the cube root \(y^{1/3}\) as pre-image.'),
    (r'f : \mathbb{N} \to \mathbb{N},\ f(x) = 2x', 'one-one but not onto', r'\(2x_1 = 2x_2 \Rightarrow x_1 = x_2\), but odd numbers such as 1 have no pre-image.'),
    (r'f : \mathbb{R} \to \mathbb{R},\ f(x) = |x|', 'neither one-one nor onto', r'\(f(-2) = f(2)\), and negative numbers have no pre-image.'),
    (r'f : \mathbb{N} \to \mathbb{N},\ f(1) = f(2) = 1,\ f(x) = x - 1 \text{ for } x > 2', 'onto but not one-one', r'\(f(1) = f(2)\), so not one-one; any \(y\) comes from \(x = y + 1\), so onto.'),
    (r'f : \mathbb{R} \to [0, \infty),\ f(x) = x^2', 'onto but not one-one', r'Every \(y \ge 0\) is \((\sqrt{y})^2\), so onto; \(f(-1) = f(1)\), so not one-one.'),
    (r'f : [0, \infty) \to \mathbb{R},\ f(x) = x^2', 'one-one but not onto', r'On \(x \ge 0\), \(x_1^2 = x_2^2 \Rightarrow x_1 = x_2\); negative numbers have no pre-image.'),
    (r'f : \mathbb{Z} \to \mathbb{Z},\ f(x) = x + 5', 'one-one and onto', r'\(x_1 + 5 = x_2 + 5 \Rightarrow x_1 = x_2\); \(y\) comes from \(y - 5 \in \mathbb{Z}\).'),
    (r'f : \mathbb{R} \to \mathbb{R},\ f(x) = 1 + x^2', 'neither one-one nor onto', r'\(f(-1) = f(1)\), and values below 1 are never reached.'),
]
KINDS = ['one-one and onto', 'one-one but not onto', 'onto but not one-one', 'neither one-one nor onto']
fixed('concept', 2, 'Ignores the domain or codomain when testing one-one and onto', 'Test one-one with two inputs that might give the same output; test onto by solving y = f(x) inside the domain.',
      [[r'The function \(%s\) is' % f, k] + [w for w in KINDS if w != k] + [s] for f, k, s in FUNS])

ar(r'\(f : \mathbb{R} \to \mathbb{R},\ f(x) = 3x + 5\) is one-one and onto.', r'Every one-one function from \(\mathbb{R}\) to \(\mathbb{R}\) is onto.', 'c',
   r'A is true: \(x = \frac{y - 5}{3}\) works for every \(y\). R is false: \(f(x) = e^x\) is one-one but never takes negative values.')
ar(r'\(f : \mathbb{R} \to \mathbb{R},\ f(x) = x^2\) is not one-one.', r'\(f(-2) = f(2)\) although \(-2 \ne 2\).', 'a', 'One pair of different inputs with the same output is exactly what stops a function being one-one.')

note(301, 'counting', 'Counting relations and functions',
     r'If \(|A| = m\) and \(|B| = n\): there are \(2^{mn}\) relations from \(A\) to \(B\), \(n^m\) functions from \(A\) to \(B\), and \(\frac{n!}{(n-m)!}\) one-one functions when \(m \le n\).',
     [r'Relations on \(A\) with \(|A| = n\): \(2^{n^2}\)', r'Functions \(A \to B\): \(n^m\)', r'One-one functions \(A \to B\): \(^{n}P_{m}\)', r'Bijections \(A \to A\): \(n!\)'],
     r'Writing \(m^n\) for functions from \(A\) to \(B\). Each of the \(m\) inputs picks one of \(n\) outputs: \(n^m\).',
     'Each input chooses its output: outputs to the power of inputs.')

@num('numerical', 2, [r'Each element of \(A\) chooses an image in \(B\): \(n^m\)', r'Each element of \(B\) chooses an image in \(A\): \(m^n\)', r'\(2^{mn}\), one choice per ordered pair', r'\(m \times n\)'], r'Count how many choices each element of \(A\) has.')
def count_fun(R):
    m, n = R.randint(2, 4), R.randint(2, 4)
    return dict(q=r'\(A\) has %d elements and \(B\) has %d elements. How many functions are there from \(A\) to \(B\)?' % (m, n), ans=Integer(n) ** m,
                sol=r'Each of the %d elements of \(A\) has %d choices of image: \(%d^{%d} = %d\).' % (m, n, n, m, n ** m))

@num('numerical', 2, [r'Ordered choices of distinct images: \(\frac{n!}{(n-m)!}\)', r'\(n^m\), any image for each element', r'\(\binom{n}{m}\), a choice of images without order', r'\(m!\)'], 'The first element has n choices, the next n − 1, and so on.')
def count_inj(R):
    m = R.randint(2, 3); n = R.randint(m, 5)
    v = math.factorial(n) // math.factorial(n - m)
    return dict(q=r'\(A\) has %d elements and \(B\) has %d elements. How many one-one functions are there from \(A\) to \(B\)?' % (m, n), ans=Integer(v),
                sol=r'Distinct images in order: \(%s = %d\).' % (r' \times '.join(str(n - i) for i in range(m)), v))

@num('numerical', 1, [r'\(2^{n^2}\): each of the \(n^2\) ordered pairs is in or out', r'\(n^2\)', r'\(2^n\)', r'\(n!\)'], r'A relation on A is any subset of \(A \times A\).')
def count_rel(R):
    n = R.randint(1, 3)
    return dict(q=r'How many relations are there on a set with %d element%s?' % (n, 's' if n > 1 else ''), ans=Integer(2) ** (n * n),
                sol=r'\(A \times A\) has \(%d^2 = %d\) pairs, and a relation is any subset: \(2^{%d} = %d\).' % (n, n * n, n * n, 2 ** (n * n)))

# ======================= 302 Inverse Trigonometric Functions =======================
note(302, 'principal-value', 'Principal values',
     r'Each inverse trig function returns the one angle in its <b>principal value branch</b>. \(\sin^{-1}: [-\frac{\pi}{2}, \frac{\pi}{2}]\), \(\cos^{-1}: [0, \pi]\), \(\tan^{-1}: (-\frac{\pi}{2}, \frac{\pi}{2})\), \(\cot^{-1}: (0, \pi)\), \(\sec^{-1}: [0, \pi] - \{\frac{\pi}{2}\}\), \(\csc^{-1}: [-\frac{\pi}{2}, \frac{\pi}{2}] - \{0\}\).',
     [r'\(\sin^{-1}(-x) = -\sin^{-1}x\), \(\tan^{-1}(-x) = -\tan^{-1}x\)', r'\(\cos^{-1}(-x) = \pi - \cos^{-1}x\), \(\cot^{-1}(-x) = \pi - \cot^{-1}x\)', r'\(\sec^{-1}x = \cos^{-1}\frac{1}{x}\)'],
     r'Answering \(\cos^{-1}(-\frac{1}{2}) = -\frac{\pi}{3}\). Negative angles are outside \([0, \pi]\); the answer is \(\frac{2\pi}{3}\).',
     'Sine and tan stay near zero (fourth and first quadrant); cos and cot live in the top half (first and second).')

VALS = {'sin': [Q(1, 2), sqrt(3) / 2, 1 / sqrt(2), Integer(1)], 'cos': [Q(1, 2), sqrt(3) / 2, 1 / sqrt(2), Integer(1), Integer(0)], 'tan': [Integer(1), sqrt(3), 1 / sqrt(3)]}
FN = {'sin': asin, 'cos': acos, 'tan': atan}

@mcq('calc', 1, 'Gives an angle outside the principal value branch', 'Find the angle in the principal branch whose trig ratio is this value. Watch the sign.', n=14)
def pv(R):
    f = pick(R, ['sin', 'cos', 'tan'])
    v = pick(R, VALS[f]) * pick(R, [1, -1])
    a = sp.nsimplify(FN[f](v))
    cands = [-a, pi - a, a - pi, pi + a, pi / 2 - a, 2 * pi - a, a + pi / 2]
    w = pick_wrong(R, a, [c for c in cands if c != 0])
    rng = {'sin': r'[-\frac{\pi}{2}, \frac{\pi}{2}]', 'cos': r'[0, \pi]', 'tan': r'(-\frac{\pi}{2}, \frac{\pi}{2})'}[f]
    return dict(q=r'The principal value of \(\%s^{-1}\left(%s\right)\) is' % (f, tex(v)), a=a, w=w,
                sol=r'The principal branch of \(\%s^{-1}\) is \(%s\). The angle there with \(\%s\theta = %s\) is \(%s\).' % (f, rng, f, tex(v), tex(a)))

@mcq('calc', 2, 'Uses the wrong branch for cot, sec or cosec inverse', r'Turn it into a sin, cos or tan inverse first: \(\sec^{-1}x = \cos^{-1}\frac{1}{x}\), \(\csc^{-1}x = \sin^{-1}\frac{1}{x}\), and \(\cot^{-1}\) lies in \((0, \pi)\).', n=12)
def pv2(R):
    f = pick(R, ['sec', 'csc', 'cot'])
    if f == 'cot':
        v = pick(R, [Integer(1), sqrt(3), 1 / sqrt(3)]) * pick(R, [1, -1]); a = sp.nsimplify(pi / 2 - atan(v))
    else:
        v = pick(R, [Integer(2), 2 / sqrt(3), sqrt(2)]) * pick(R, [1, -1])
        a = sp.nsimplify(acos(1 / v) if f == 'sec' else asin(1 / v))
    w = pick_wrong(R, a, [-a, pi - a, a - pi, pi / 2 - a, a + pi / 2])
    name = {'sec': r'\sec', 'csc': r'\operatorname{cosec}', 'cot': r'\cot'}[f]
    return dict(q=r'The principal value of \(%s^{-1}\left(%s\right)\) is' % (name, tex(sp.radsimp(v))), a=a, w=w,
                sol=r'The principal branch of \(%s^{-1}\) is \(%s\); the angle there is \(%s\).' % (name, {'sec': r'[0, \pi] - \{\frac{\pi}{2}\}', 'csc': r'[-\frac{\pi}{2}, \frac{\pi}{2}] - \{0\}', 'cot': r'(0, \pi)'}[f], tex(a)))

@mcq('calc', 2, 'Adds angles from the wrong branches', 'Find each principal value separately, then add.', n=10)
def pv_sum(R):
    f1, f2 = R.sample(['sin', 'cos', 'tan'], 2)
    v1 = pick(R, VALS[f1][:3]) * pick(R, [1, -1]); v2 = pick(R, VALS[f2][:3]) * pick(R, [1, -1])
    a1, a2 = sp.nsimplify(FN[f1](v1)), sp.nsimplify(FN[f2](v2)); a = sp.nsimplify(a1 + a2)
    wrong1 = -a1 if f1 == 'cos' else (pi - a1)
    w = pick_wrong(R, a, [wrong1 + a2, a1 - a2, a1 + (pi - a2 if f2 == 'cos' else -a2), a + pi / 2, pi - a, -a])
    return dict(q=r'\(\%s^{-1}\left(%s\right) + \%s^{-1}\left(%s\right)\) equals' % (f1, tex(v1), f2, tex(v2)), a=a, w=w,
                sol=r'\(\%s^{-1}(%s) = %s\) and \(\%s^{-1}(%s) = %s\), so the sum is \(%s\).' % (f1, tex(v1), tex(a1), f2, tex(v2), tex(a2), tex(a)))

note(302, 'properties', 'Inverse of a function of the angle',
     r'\(\sin^{-1}(\sin\theta) = \theta\) only when \(\theta\) is in \([-\frac{\pi}{2}, \frac{\pi}{2}]\). Outside it, find the angle in the principal branch that has the same sine. The same holds for \(\cos^{-1}(\cos\theta)\) on \([0, \pi]\) and \(\tan^{-1}(\tan\theta)\) on \((-\frac{\pi}{2}, \frac{\pi}{2})\).',
     [r'\(\sin(\pi - \theta) = \sin\theta\)', r'\(\cos(2\pi - \theta) = \cos\theta\)', r'\(\tan(\theta - \pi) = \tan\theta\)', r'\(\sin^{-1}x + \cos^{-1}x = \frac{\pi}{2}\), \(\tan^{-1}x + \cot^{-1}x = \frac{\pi}{2}\)'],
     r'Writing \(\sin^{-1}(\sin\frac{2\pi}{3}) = \frac{2\pi}{3}\). The answer must lie in the branch: \(\frac{\pi}{3}\).',
     'First check the range, then shift the angle into it.')

@mcq('calc', 3, 'Cancels the inverse without checking the principal branch', 'Is the angle inside the principal branch? If not, use a trig identity to move it in.', n=12)
def inv_of(R):
    f = pick(R, ['sin', 'cos', 'tan'])
    k = pick(R, [5, 6, 7, 8, 9, 10, 12])
    j = R.randint(1, 2 * k - 1)
    th = Q(j, k) * pi
    a = {'sin': asin, 'cos': acos, 'tan': atan}[f]({'sin': sin, 'cos': cos, 'tan': tan}[f](th))
    # compute principal value from the identities, then check numerically against SymPy
    if f == 'sin':
        p = th if th <= pi / 2 else (pi - th if th <= 3 * pi / 2 else th - 2 * pi)
    elif f == 'cos':
        p = th if th <= pi else 2 * pi - th
    else:
        if sp.simplify(th - pi / 2) == 0 or sp.simplify(th - 3 * pi / 2) == 0:
            raise Skip()
        p = th if th < pi / 2 else (th - pi if th < 3 * pi / 2 else th - 2 * pi)
    if sp.simplify(p - th) == 0:
        raise Skip()
    check = abs(float(sp.N(a)) - float(sp.N(p))) < 1e-9
    w = pick_wrong(R, p, [th, -p, pi - p, p + pi, pi / 2 - p])
    return dict(q=r'\(\%s^{-1}\left(\%s \frac{%s}{%d}\right)\) equals' % (f, f, tex(j * pi) if j > 1 else r'\pi', k), a=sp.nsimplify(p), w=w, check=check,
                sol=r'\(\frac{%s}{%d}\) is not in the principal branch of \(\%s^{-1}\). The angle in the branch with the same \(\%s\) is \(%s\).' % (tex(j * pi) if j > 1 else r'\pi', k, f, f, tex(p)))

note(302, 'domain-range', 'Domains and ranges',
     r'Each inverse trig function is defined only where the trig ratio can take that value: \(\sin^{-1}\) and \(\cos^{-1}\) on \([-1, 1]\), \(\tan^{-1}\) and \(\cot^{-1}\) on \(\mathbb{R}\), \(\sec^{-1}\) and \(\csc^{-1}\) on \(\mathbb{R} - (-1, 1)\). The range is the principal value branch.',
     [r'\(\sin^{-1}(g(x))\) needs \(-1 \le g(x) \le 1\)', r'\(\sec^{-1}(g(x))\) needs \(|g(x)| \ge 1\)'],
     'Mixing up the domain (inputs, numbers) with the range (outputs, angles).', 'Domain: the values sine can give. Range: the angles we allow back.')

@mcq('concept', 2, 'Forgets the conditions on the domain', r'Solve \(-1 \le \text{inside} \le 1\) for \(x\).', n=10)
def domain(R):
    a = R.randint(2, 4); b = R.randint(-3, 3)
    lo, hi = Q(-1 - b, a), Q(1 - b, a)
    right = M(r'\left[%s, %s\right]' % (tex(lo), tex(hi)))
    w = [M(r'[-1, 1]'), M(r'\left[%s, %s\right]' % (tex(Q(-1 + b, a)), tex(Q(1 + b, a)))), M(r'\left[%s, %s\right]' % (tex(-1 - b), tex(1 - b)))]
    if len({right} | set(w)) < 4:
        raise Skip()
    sol = sp.solve_univariate_inequality(sp.And(a * x + b >= -1, a * x + b <= 1).args[0], x, relational=False).intersect(sp.solve_univariate_inequality(a * x + b <= 1, x, relational=False))
    return dict(q=r'The domain of \(\sin^{-1}(%s)\) is' % lin(a, b), a=right, w=w, check=(sol == sp.Interval(lo, hi)),
                sol=r'\(-1 \le %s \le 1 \Rightarrow %s \le %dx \le %s \Rightarrow %s \le x \le %s\).' % (lin(a, b), -1 - b, a, 1 - b, tex(lo), tex(hi)))

fixed('recall', 1, 'Mixes up the principal value branches', 'Picture the graph: sin and tan inverse are centred on 0; cos and cot inverse run from 0 to π.', [
    [r'The range of the principal value branch of \(\cos^{-1}x\) is', r'\([0, \pi]\)', r'\([-\frac{\pi}{2}, \frac{\pi}{2}]\)', r'\((0, \pi)\)', r'\((-\frac{\pi}{2}, \frac{\pi}{2})\)', r'\(\cos^{-1}\) takes values from 0 (at \(x = 1\)) to \(\pi\) (at \(x = -1\)).'],
    [r'The range of the principal value branch of \(\tan^{-1}x\) is', r'\((-\frac{\pi}{2}, \frac{\pi}{2})\)', r'\([-\frac{\pi}{2}, \frac{\pi}{2}]\)', r'\((0, \pi)\)', r'\([0, \pi]\)', r'Open interval: \(\tan\) is undefined at \(\pm\frac{\pi}{2}\).'],
    [r'The domain of \(\cos^{-1}x\) is', r'\([-1, 1]\)', r'\([0, \pi]\)', r'\(\mathbb{R}\)', r'\(\mathbb{R} - (-1, 1)\)', r'\(\cos\theta\) only takes values in \([-1, 1]\).'],
    [r'The domain of \(\sec^{-1}x\) is', r'\(\mathbb{R} - (-1, 1)\)', r'\([-1, 1]\)', r'\(\mathbb{R}\)', r'\([0, \pi] - \{\frac{\pi}{2}\}\)', r'\(|\sec\theta| \ge 1\), so \(x\) must satisfy \(|x| \ge 1\).'],
    [r'The range of the principal value branch of \(\cot^{-1}x\) is', r'\((0, \pi)\)', r'\([0, \pi]\)', r'\((-\frac{\pi}{2}, \frac{\pi}{2})\)', r'\([-\frac{\pi}{2}, \frac{\pi}{2}] - \{0\}\)', r'\(\cot\) is undefined at 0 and \(\pi\), so both ends are left out.'],
])

ar(r'\(\sin^{-1}\left(\sin\frac{2\pi}{3}\right) = \frac{2\pi}{3}\).', r'\(\sin^{-1}(\sin x) = x\) for \(x \in [-\frac{\pi}{2}, \frac{\pi}{2}]\).', 'd',
   r'A is false: \(\frac{2\pi}{3}\) is outside \([-\frac{\pi}{2}, \frac{\pi}{2}]\), and the value is \(\frac{\pi}{3}\). R is true.', leaf='properties')
ar(r'The principal value of \(\cos^{-1}\left(-\frac{1}{2}\right)\) is \(\frac{2\pi}{3}\).', r'\(\cos^{-1}(-x) = \pi - \cos^{-1}x\) for \(x \in [-1, 1]\).', 'a',
   r'\(\pi - \cos^{-1}\frac{1}{2} = \pi - \frac{\pi}{3} = \frac{2\pi}{3}\): R gives A directly.', leaf='principal-value')

# ======================= 303 Matrices =======================
note(303, 'operations', 'Matrix operations',
     r'Add matrices of the same order entry by entry. \(AB\) is defined when columns of \(A\) = rows of \(B\); entry \((i, j)\) of \(AB\) is row \(i\) of \(A\) times column \(j\) of \(B\). In general \(AB \ne BA\).',
     [r'\(A_{m \times n} B_{n \times p} = C_{m \times p}\)', r'\(c_{ij} = \sum_k a_{ik} b_{kj}\)', r'\(A(BC) = (AB)C\), \(A(B + C) = AB + AC\)'],
     'Multiplying entry by entry, or assuming AB = BA.', 'Row into column: run along the row, down the column.')

def small_m(R, n=2, lo=-3, hi=4):
    return Matrix(n, n, lambda i, j: R.randint(lo, hi))

@num('calc', 2, [r'Row \(i\) of \(A\) times column \(j\) of \(B\)', r'Row \(i\) of \(A\) times row \(j\) of \(B\)', r'Column \(i\) of \(A\) times column \(j\) of \(B\)', r'\(a_{ij} \times b_{ij}\)'], 'Multiply matching entries of the row and the column, then add.')
def prod_entry(R):
    A, B = small_m(R), small_m(R); C = A * B
    i, j = R.randint(1, 2), R.randint(1, 2)
    row, col = A.row(i - 1), B.col(j - 1)
    return dict(q=r'\(A = %s\), \(B = %s\). Find the entry in row %d, column %d of \(AB\).' % (tex(A), tex(B), i, j), ans=C[i - 1, j - 1],
                sol=r'\((%d)(%d) + (%d)(%d) = %d\).' % (row[0], col[0], row[1], col[1], C[i - 1, j - 1]))

@mcq('calc', 2, 'Squares each entry in place of multiplying the matrix by itself', r'\(A^2 = A \cdot A\): row times column.', n=10)
def square(R):
    A = small_m(R, lo=-2, hi=3)
    k = R.randint(1, 3)
    a = A * A - k * A
    w = pick_wrong(R, a, [A.applyfunc(lambda v: v * v) - k * A, A * A + k * A, A * A - k * sp.eye(2), A.T * A - k * A])
    return dict(q=r'If \(A = %s\), then \(A^2 - %sA\) equals' % (tex(A), '' if k == 1 else k), a=a, w=w,
                sol=r'\(A^2 = %s\), so \(A^2 - %sA = %s\).' % (tex(A * A), '' if k == 1 else k, tex(a)))

@mcq('concept', 1, 'Matches the wrong pair of dimensions', 'AB needs columns of A = rows of B; the result has rows of A and columns of B.', n=10)
def order(R):
    m, n, p = R.randint(2, 5), R.randint(2, 5), R.randint(2, 5)
    if len({m, n, p}) < 3:
        raise Skip()
    right = r'\(%d \times %d\)' % (m, p)
    w = [r'\(%d \times %d\)' % (p, m), r'\(%d \times %d\)' % (n, n), r'\(AB\) is not defined']
    return dict(q=r'\(A\) is a \(%d \times %d\) matrix and \(B\) is a \(%d \times %d\) matrix. The order of \(AB\) is' % (m, n, n, p), a=right, w=w,
                sol=r'Columns of \(A\) (%d) match rows of \(B\) (%d), so \(AB\) exists and is \(%d \times %d\). Note that \(BA\) is not defined, since %d ≠ %d.' % (n, n, m, p, p, m))

ar(r'If \(A\) is \(2 \times 3\) and \(B\) is \(3 \times 2\), then both \(AB\) and \(BA\) are defined.', r'\(AB = BA\) for all matrices for which both products are defined.', 'c', r'A is true: \(AB\) is \(2 \times 2\) and \(BA\) is \(3 \times 3\). R is false: they even have different orders here.')

note(303, 'transpose', 'Transpose, symmetric and skew-symmetric',
     r'\(A^T\) swaps rows and columns. \(A\) is <b>symmetric</b> if \(A^T = A\) and <b>skew-symmetric</b> if \(A^T = -A\) (its diagonal is all zeros). Every square matrix is the sum of a symmetric and a skew-symmetric matrix.',
     [r'\((AB)^T = B^T A^T\), \((A^T)^T = A\)', r'\(A = \frac{1}{2}(A + A^T) + \frac{1}{2}(A - A^T)\)', r'\(A + A^T\) is symmetric, \(A - A^T\) is skew-symmetric'],
     r'Writing \((AB)^T = A^T B^T\). The order reverses.', 'Skew means a zero diagonal and opposite signs across it.')

@mcq('calc', 3, 'Mixes up the symmetric and skew-symmetric parts', r'Skew-symmetric part: \(\frac{1}{2}(A - A^T)\). Its diagonal must be zero.', n=10)
def skew_part(R):
    A = Matrix(2, 2, lambda i, j: R.randint(-4, 5))
    if A[0, 1] == A[1, 0]:
        raise Skip()
    a = (A - A.T) / 2
    w = pick_wrong(R, a, [(A + A.T) / 2, A - A.T, (A.T - A) / 2, A.T])
    return dict(q=r'For \(A = %s\), the skew-symmetric matrix \(Q\) with \(A = P + Q\) (\(P\) symmetric) is' % tex(A), a=a, w=w,
                sol=r'\(Q = \frac{1}{2}(A - A^T) = \frac{1}{2}%s = %s\). Check: \(Q^T = -Q\).' % (tex(A - A.T), tex(a)))

fixed('concept', 2, 'Forgets that the order reverses or that the diagonal of a skew matrix is zero', 'Write the rule for a transpose of a product before choosing.', [
    [r'If \(A\) is a skew-symmetric matrix, its diagonal entries are', 'all zero', 'all equal to 1', 'equal in pairs', 'any real numbers', r'\(a_{ii} = -a_{ii}\) gives \(a_{ii} = 0\).'],
    [r'For matrices \(A\) and \(B\) for which \(AB\) is defined, \((AB)^T\) equals', r'\(B^T A^T\)', r'\(A^T B^T\)', r'\(AB\)', r'\(BA\)', 'The transpose of a product reverses the order.'],
    [r'If \(A\) is any square matrix, then \(A - A^T\) is', 'skew-symmetric', 'symmetric', 'the zero matrix', 'the identity matrix', r'\((A - A^T)^T = A^T - A = -(A - A^T)\).'],
    [r'If \(A\) and \(B\) are symmetric matrices of the same order, then \(AB - BA\) is', 'skew-symmetric', 'symmetric', 'the zero matrix', 'the identity matrix', r'\((AB - BA)^T = B^T A^T - A^T B^T = BA - AB\).'],
])

ar(r'For any square matrix \(A\), the matrix \(A + A^T\) is symmetric.', r'\((A + B)^T = A^T + B^T\) and \((A^T)^T = A\).', 'a', r'\((A + A^T)^T = A^T + A = A + A^T\), using exactly the two rules in R.')

@num('numerical', 1, [r'Number of divisors of the number of elements', r'Half the number of elements', r'The number of elements', r'Number of prime factors'], r'An order \(m \times n\) needs \(mn\) = the number of elements.')
def orders(R):
    N = pick(R, [6, 8, 12, 18, 24, 13, 7, 30, 36])
    d = sp.divisor_count(N)
    pairs = ', '.join(r'\(%d \times %d\)' % (a, N // a) for a in sp.divisors(N))
    return dict(q=r'A matrix has %d elements. How many different orders can it have?' % N, ans=Integer(d), sol='The orders are ' + pairs + ': %d in all.' % d)

@num('numerical', 1, [r'Each entry has 2 choices: \(2^{\text{number of entries}}\)', r'2 × number of entries', r'Number of entries squared', r'\(2^{\text{order}}\)'], 'Count the entries first.')
def count_mat(R):
    m, n = R.randint(1, 3), R.randint(2, 3); k = pick(R, [2, 3])
    if k == 3 and m * n > 4:
        raise Skip()
    return dict(q=r'How many matrices of order \(%d \times %d\) can be made if each entry is one of %s?' % (m, n, '0 or 1' if k == 2 else '0, 1 or 2'), ans=Integer(k) ** (m * n),
                sol=r'There are %d entries, each with %d choices: \(%d^{%d} = %d\).' % (m * n, k, k, m * n, k ** (m * n)))

note(303, 'equality', 'Equal matrices',
     'Two matrices are equal when they have the same order and every corresponding entry is equal. This gives one equation per entry.',
     [r'\(A = B \iff a_{ij} = b_{ij}\) for all \(i, j\)'], 'Equating entries in different positions.', 'Same place, same value.')

@num('calc', 2, [r'Equate corresponding entries and solve the pair of equations', r'Add all entries of each matrix and equate', r'Equate the determinants', r'Equate the diagonals only'], 'Write one equation for each position, then solve.')
def equal_mat(R):
    a, b = R.randint(-4, 6), R.randint(-4, 6)
    if a == b:
        raise Skip()
    ask = pick(R, ['x', 'y'])
    return dict(q=r'If \(\begin{bmatrix} x + y & 2 \\ 5 & x - y \end{bmatrix} = \begin{bmatrix} %d & 2 \\ 5 & %d \end{bmatrix}\), find \(%s\).' % (a + b, a - b, ask),
                ans=Integer(a if ask == 'x' else b), sol=r'\(x + y = %d\), \(x - y = %d\). Adding: \(x = %d\); then \(y = %d\).' % (a + b, a - b, a, b))


# ======================= 304 Determinants =======================
note(304, 'value', 'Value of a determinant',
     r'Expand along any row or column: each entry times its cofactor \(A_{ij} = (-1)^{i+j} M_{ij}\). Choose the row or column with the most zeros.',
     [r'\(\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc\)', r'\(|A| = a_{11}A_{11} + a_{12}A_{12} + a_{13}A_{13}\)', r'\(A_{ij} = (-1)^{i+j}M_{ij}\)'],
     'Missing the minus sign on the middle term of the expansion.', 'Signs go + − + across the top row.')

@num('calc', 2, [r'Expand along a row: \(\sum a_{1j}(-1)^{1+j}M_{1j}\)', r'Multiply the diagonal entries only', r'Expand with all signs +', r'Add the products of the diagonals'], 'Expand along the row or column with the most zeros, and keep the + − + signs.')
def det3(R):
    A = Matrix(3, 3, lambda i, j: R.randint(-3, 4))
    A[R.randint(0, 2), R.randint(0, 2)] = 0
    d = A.det()
    if d == 0:
        raise Skip()
    m = [A[0, j] * (-1) ** j * A.minor_submatrix(0, j).det() for j in range(3)]
    return dict(q=r'Evaluate \(\left|%s\right|\).' % tex(A).replace(r'\left[', '').replace(r'\right]', ''), ans=d,
                sol=r'Along row 1: \((%d)(%d) - (%d)(%d) + (%d)(%d) = %d\).' % (A[0, 0], A.minor_submatrix(0, 0).det(), A[0, 1], A.minor_submatrix(0, 1).det(), A[0, 2], A.minor_submatrix(0, 2).det(), d), check=(sum(m) == d))

@num('calc', 2, [r'\(A_{ij} = (-1)^{i+j} M_{ij}\)', r'\(A_{ij} = M_{ij}\)', r'\(A_{ij} = -M_{ij}\)', r'\(A_{ij} = a_{ij} M_{ij}\)'], 'Strike out row i and column j, take the 2 × 2 determinant, then apply the sign.')
def cofactor(R):
    A = Matrix(3, 3, lambda i, j: R.randint(-3, 5))
    i, j = R.randint(1, 3), R.randint(1, 3)
    Mij = A.minor_submatrix(i - 1, j - 1).det(); c = (-1) ** (i + j) * Mij
    if c == 0:
        raise Skip()
    return dict(q=r'For \(A = %s\), find the cofactor \(A_{%d%d}\).' % (tex(A), i, j), ans=c, check=(c == A.cofactor(i - 1, j - 1)),
                sol=r'Minor \(M_{%d%d} = %d\). Sign \((-1)^{%d} = %d\), so \(A_{%d%d} = %d\).' % (i, j, Mij, i + j, (-1) ** (i + j), i, j, c))

note(304, 'properties', 'Determinant rules',
     r'For a square matrix of order \(n\): multiplying the whole matrix by \(k\) multiplies the determinant by \(k^n\). \(|AB| = |A||B|\), \(|A^T| = |A|\), \(|A^{-1}| = \frac{1}{|A|}\) and \(|\operatorname{adj} A| = |A|^{n-1}\).',
     [r'\(|kA| = k^n|A|\)', r'\(|\operatorname{adj} A| = |A|^{n-1}\)', r'\(A(\operatorname{adj} A) = |A| I\)', r'\(|A^{-1}| = |A|^{-1}\)'],
     r'Writing \(|kA| = k|A|\). Every row gets the factor \(k\), so it comes out \(n\) times.', 'k comes out once per row.')

@num('calc', 2, [r'\(|kA| = k^n|A|\)', r'\(|kA| = k|A|\)', r'\(|kA| = nk|A|\)', r'\(|kA| = k^2|A|\) for every order'], 'Every row of kA carries the factor k.')
def det_k(R):
    n = pick(R, [2, 3]); d = nz(R, -5, 6); k = pick(R, [2, 3, -2, -1])
    return dict(q=r'\(A\) is a square matrix of order %d with \(|A| = %d\). Find \(|%dA|\).' % (n, d, k), ans=Integer(k) ** n * d,
                sol=r'\(|%dA| = (%d)^%d \times %d = %d\).' % (k, k, n, d, k ** n * d))

@num('calc', 3, [r'\(|\operatorname{adj} A| = |A|^{n-1}\)', r'\(|\operatorname{adj} A| = |A|\)', r'\(|\operatorname{adj} A| = |A|^n\)', r'\(|\operatorname{adj} A| = \frac{1}{|A|}\)'], r'Take determinants of \(A(\operatorname{adj} A) = |A| I\).')
def det_adj(R):
    n = pick(R, [2, 3]); d = pick(R, [2, 3, -2, 4, 5, -3])
    kind = pick(R, ['adj', 'inv', 'adjA'])
    if kind == 'inv':
        return dict(q=r'\(A\) is an invertible matrix of order %d with \(|A| = %d\). Find \(|A^{-1}|\).' % (n, d), ans=Q(1, d), sol=r'\(|A||A^{-1}| = |I| = 1\), so \(|A^{-1}| = %s\).' % tex(Q(1, d)))
    if kind == 'adjA':
        return dict(q=r'\(A\) is a square matrix of order %d with \(|A| = %d\). Find \(|A(\operatorname{adj} A)|\).' % (n, d), ans=Integer(d) ** n, sol=r'\(A(\operatorname{adj} A) = %dI\), so its determinant is \(%d^%d = %d\).' % (d, d, n, d ** n))
    return dict(q=r'\(A\) is a square matrix of order %d with \(|A| = %d\). Find \(|\operatorname{adj} A|\).' % (n, d), ans=Integer(d) ** (n - 1), sol=r'\(|\operatorname{adj} A| = |A|^{%d} = %d\).' % (n - 1, d ** (n - 1)))

note(304, 'area', 'Area of a triangle',
     r'The area of the triangle with vertices \((x_1, y_1), (x_2, y_2), (x_3, y_3)\) is half the absolute value of a determinant. If the determinant is zero, the points are collinear.',
     [r'\(\Delta = \frac{1}{2}\left|\begin{vmatrix} x_1 & y_1 & 1 \\ x_2 & y_2 & 1 \\ x_3 & y_3 & 1 \end{vmatrix}\right|\)', r'Collinear \(\iff\) the determinant is 0'],
     'Forgetting the ½ or leaving a negative area.', 'Half the determinant, always positive.')

@num('calc', 2, [r'\(\frac{1}{2}\left|\begin{vmatrix} x_1 & y_1 & 1 \\ x_2 & y_2 & 1 \\ x_3 & y_3 & 1 \end{vmatrix}\right|\)', r'The determinant without the \(\frac{1}{2}\)', r'\(\frac{1}{2}(x_1 y_2 - x_2 y_1)\)', r'\(\frac{1}{3}\) of the determinant'], 'Expand the determinant, halve it, and take the positive value.')
def area_tri(R):
    P = [(R.randint(-3, 5), R.randint(-3, 5)) for _ in range(3)]
    D = Matrix([[p[0], p[1], 1] for p in P]).det()
    if D == 0:
        raise Skip()
    a = abs(Q(D, 2))
    return dict(q=r'Find the area of the triangle with vertices \((%d, %d)\), \((%d, %d)\) and \((%d, %d)\).' % (P[0] + P[1] + P[2]), ans=a,
                sol=r'The determinant is \(%d\), so the area is \(\frac{1}{2}|%d| = %s\) square units.' % (D, D, tex(a)))

note(304, 'inverse', 'Adjoint and inverse',
     r'\(\operatorname{adj} A\) is the transpose of the matrix of cofactors. If \(|A| \ne 0\), \(A^{-1} = \frac{1}{|A|}\operatorname{adj} A\). For a \(2 \times 2\) matrix: swap the diagonal, change the signs of the other two, divide by \(|A|\).',
     [r'\(A^{-1} = \frac{1}{|A|}\operatorname{adj} A\)', r'\(\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}\)', r'\((AB)^{-1} = B^{-1}A^{-1}\)'],
     'Forgetting to transpose the cofactor matrix, or to divide by |A|.', 'Swap, negate, divide.')

@mcq('calc', 2, 'Forgets to divide by the determinant or swaps the wrong pair', r'Swap \(a\) and \(d\), negate \(b\) and \(c\), divide by \(ad - bc\).', n=10)
def inv2(R):
    A = small_m(R, lo=-3, hi=5)
    d = A.det()
    if d == 0:
        raise Skip()
    a = A.inv()
    adj = A.adjugate()
    w = pick_wrong(R, a, [adj, Matrix([[A[0, 0], -A[0, 1]], [-A[1, 0], A[1, 1]]]) / d, -a, adj.T / d, A / d])
    return dict(q=r'The inverse of \(%s\) is' % tex(A), a=a, w=w, sol=r'\(|A| = %d\) and \(\operatorname{adj} A = %s\), so \(A^{-1} = %s\).' % (d, tex(adj), tex(a)))

note(304, 'linear-system', 'Solving equations with matrices',
     r'Write the equations as \(AX = B\). If \(|A| \ne 0\) there is a unique solution \(X = A^{-1}B\). If \(|A| = 0\): when \((\operatorname{adj} A)B \ne O\) there is no solution; when \((\operatorname{adj} A)B = O\) there are infinitely many solutions or none.',
     [r'\(X = A^{-1}B\)', r'\(|A| \ne 0\): unique solution', r'\(|A| = 0,\ (\operatorname{adj} A)B \ne O\): inconsistent'],
     r'Computing \(BA^{-1}\) in place of \(A^{-1}B\).', 'Inverse first, then multiply B on the right.')

@num('calc', 4, [r'\(X = A^{-1}B\) with \(A^{-1} = \frac{1}{|A|}\operatorname{adj} A\)', r'\(X = BA^{-1}\)', r'\(X = (\operatorname{adj} A)B\)', r'\(X = A^T B\)'], r'Find \(|A|\), then adj A, then multiply by B.', n=8)
def solve3(R):
    while True:
        A = Matrix(3, 3, lambda i, j: R.randint(-2, 3))
        d = A.det()
        if d in (1, -1, 2, -2, 3, -3, 4, -4, 5, 6, -6):
            break
    X = Matrix([R.randint(-3, 4) for _ in range(3)]); B = A * X
    ask = R.randint(0, 2); var = 'xyz'[ask]
    eqs = r' \\ '.join(' + '.join('%d%s' % (A[i, j], 'xyz'[j]) for j in range(3)).replace('+ -', '- ').replace('1x', 'x').replace('1y', 'y').replace('1z', 'z') + ' &= %d' % B[i] for i in range(3))
    eqs = re.sub(r'(?<![0-9])0[xyz] [+-] ', '', eqs)
    sys = r'\[\begin{aligned} %s \end{aligned}\]' % ' \\\\ '.join(tex(sum(A[i, j] * symbols('xyz'[j]) for j in range(3))) + ' &= %d' % B[i] for i in range(3))
    chk = (A.inv() * B == X)
    return dict(q=r'Solve by the matrix method and give the value of \(%s\): %s' % (var, sys), ans=X[ask], check=chk,
                sol=r'\(|A| = %d \ne 0\), so \(X = A^{-1}B\) with \(\operatorname{adj} A = %s\). This gives \(x = %d,\ y = %d,\ z = %d\).' % (d, tex(A.adjugate()), X[0], X[1], X[2]))

fixed('concept', 2, 'Treats |A| = 0 as always meaning no solution', r'Check \(|A|\) first; when it is zero, look at \((\operatorname{adj} A)B\).', [
    [r'For the system \(AX = B\), if \(|A| \ne 0\) the system', 'has a unique solution', 'has no solution', 'has infinitely many solutions', 'may or may not have a solution', r'\(A^{-1}\) exists, so \(X = A^{-1}B\) is the only solution.'],
    [r'For \(AX = B\), if \(|A| = 0\) and \((\operatorname{adj} A)B \ne O\), the system', 'is inconsistent (no solution)', 'has a unique solution', 'has infinitely many solutions', r'has the solution \(X = O\)', 'This is the NCERT test for an inconsistent system.'],
    [r'A square matrix \(A\) is invertible if and only if', r'\(|A| \ne 0\)', r'\(|A| = 0\)', r'\(A\) is symmetric', r'\(A = A^T\)', r'\(A^{-1} = \frac{1}{|A|}\operatorname{adj} A\) needs \(|A| \ne 0\).'],
])

ar(r'If \(A\) is a \(3 \times 3\) matrix with \(|A| = 2\), then \(|2A| = 16\).', r'\(|kA| = k^n|A|\) for a square matrix \(A\) of order \(n\).', 'a', r'\(|2A| = 2^3 \times 2 = 16\), using R with \(n = 3\).', leaf='properties')
ar(r'A square matrix \(A\) has an inverse when \(|A| = 0\).', r'\(A^{-1} = \frac{1}{|A|}\operatorname{adj} A\) when \(|A| \ne 0\).', 'd', r'A is false: the inverse needs \(|A| \ne 0\). R is true.', leaf='inverse')
