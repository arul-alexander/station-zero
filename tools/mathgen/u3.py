"""Unit IV Vectors and 3D (310, 311), Unit V Linear Programming (312), Unit VI Probability (313)."""
from mlib import *
from mlib import _num_zero
from fractions import Fraction as F
import itertools

unit('u3')

def V(*c):
    return Matrix(c)

def vt(v):
    return vec_t(list(v))

# ======================= 310 Vector Algebra =======================
note(310, 'basics', 'Magnitude, unit vectors and components',
     r'For \(\vec{a} = a_1\hat{i} + a_2\hat{j} + a_3\hat{k}\), \(|\vec{a}| = \sqrt{a_1^2 + a_2^2 + a_3^2}\). The unit vector along \(\vec{a}\) is \(\hat{a} = \frac{\vec{a}}{|\vec{a}|}\). The vector from \(P\) to \(Q\) is \(\vec{PQ}\) = position vector of \(Q\) minus that of \(P\).',
     [r'\(|\vec{a}| = \sqrt{a_1^2 + a_2^2 + a_3^2}\)', r'\(\hat{a} = \frac{\vec{a}}{|\vec{a}|}\)', r'\(\vec{PQ} = \vec{OQ} - \vec{OP}\)', r'Section formula: \(\vec{r} = \frac{m\vec{b} + n\vec{a}}{m + n}\)'],
     r'Writing \(\vec{PQ} = \vec{OP} - \vec{OQ}\): it is end minus start.', 'Unit vector: same direction, length one.')

@mcq('calc', 1, 'Forgets to divide by the magnitude, or divides by the sum of components', r'Find \(|\vec{a}|\) first, then divide each component by it.', n=10)
def unitv(R):
    v, n = quad(R)
    a = r'\frac{1}{%d}\left(%s\right)' % (n, vt(v))
    w = [vt(v), r'\frac{1}{%d}\left(%s\right)' % (abs(sum(v)) if abs(sum(v)) not in (0, 1, n) else n * n, vt(v)), r'\frac{1}{%d}\left(%s\right)' % (n, vt([-c for c in v]))]
    return dict(q=r'The unit vector in the direction of \(\vec{a} = %s\) is' % vt(v), a=M(a), w=[M(s) for s in w], check=(sum(c * c for c in v) == n * n),
                sol=r'\(|\vec{a}| = \sqrt{%s} = %d\), so \(\hat{a} = %s\).' % (' + '.join(str(c * c) for c in v), n, a))

@num('calc', 1, [r'\(|\vec{PQ}|\) with \(\vec{PQ} = \vec{OQ} - \vec{OP}\)', r'\(|\vec{OP}| + |\vec{OQ}|\)', r'\(|\vec{OP}| - |\vec{OQ}|\)', r'\(|\vec{OP} + \vec{OQ}|\)'], 'Subtract the position vectors, then find the magnitude.')
def dist(R):
    v, n = quad(R); P = [R.randint(-3, 3) for _ in range(3)]; Qp = [p + c for p, c in zip(P, v)]
    return dict(q=r'Find the distance between the points \(P(%d, %d, %d)\) and \(Q(%d, %d, %d)\).' % tuple(P + Qp), ans=Integer(n),
                sol=r'\(\vec{PQ} = %s\), \(|\vec{PQ}| = \sqrt{%s} = %d\).' % (vt(v), ' + '.join(str(c * c) for c in v), n))

note(310, 'dot', 'Scalar (dot) product',
     r'\(\vec{a}\cdot\vec{b} = |\vec{a}||\vec{b}|\cos\theta = a_1b_1 + a_2b_2 + a_3b_3\). It is zero for perpendicular vectors. The projection of \(\vec{a}\) on \(\vec{b}\) is \(\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|}\).',
     [r'\(\cos\theta = \frac{\vec{a}\cdot\vec{b}}{|\vec{a}||\vec{b}|}\)', r'\(\vec{a}\perp\vec{b} \iff \vec{a}\cdot\vec{b} = 0\)', r'Projection of \(\vec{a}\) on \(\vec{b}\): \(\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|}\)', r'\(|\vec{a} + \vec{b}|^2 = |\vec{a}|^2 + |\vec{b}|^2 + 2\vec{a}\cdot\vec{b}\)'],
     r'Dividing by \(|\vec{a}|\) for the projection of \(\vec{a}\) on \(\vec{b}\). Divide by the vector you project onto.', 'Dot: multiply matching parts and add.')

@num('calc', 1, [r'\(a_1b_1 + a_2b_2 + a_3b_3\)', r'\(|\vec{a}||\vec{b}|\)', r'\(a_1b_1 \times a_2b_2 \times a_3b_3\)', r'\((a_1 + a_2 + a_3)(b_1 + b_2 + b_3)\)'], 'Multiply matching components and add.')
def dotp(R):
    a = [R.randint(-4, 4) for _ in range(3)]; b = [R.randint(-4, 4) for _ in range(3)]
    if not any(a) or not any(b):
        raise Skip()
    v = sum(p * q for p, q in zip(a, b))
    return dict(q=r'Find \(\vec{a}\cdot\vec{b}\) for \(\vec{a} = %s\) and \(\vec{b} = %s\).' % (vt(a), vt(b)), ans=Integer(v), check=(V(*a).dot(V(*b)) == v),
                sol=r'\(%s = %d\).' % (' + '.join('(%d)(%d)' % pq for pq in zip(a, b)), v))

@num('calc', 2, [r'\(\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|}\)', r'\(\frac{\vec{a}\cdot\vec{b}}{|\vec{a}|}\)', r'\(\vec{a}\cdot\vec{b}\)', r'\(\frac{|\vec{a}|}{|\vec{b}|}\)'], 'Dot product divided by the length of the vector you project on.')
def proj(R):
    b, n = quad(R); a = [R.randint(-3, 4) for _ in range(3)]
    d = sum(p * q for p, q in zip(a, b))
    if d == 0:
        raise Skip()
    return dict(q=r'Find the projection of \(\vec{a} = %s\) on \(\vec{b} = %s\).' % (vt(a), vt(b)), ans=Q(d, n),
                sol=r'\(\vec{a}\cdot\vec{b} = %d\), \(|\vec{b}| = %d\); projection \(= %s\).' % (d, n, tex(Q(d, n))))

@num('calc', 2, [r'Set \(\vec{a}\cdot\vec{b} = 0\) and solve for \(\lambda\)', r'Set \(\vec{a}\times\vec{b} = \vec{0}\)', r'Set \(|\vec{a}| = |\vec{b}|\)', r'Equate the components'], 'Perpendicular means the dot product is zero.')
def perp(R):
    a = [nz(R, -3, 4) for _ in range(3)]; b = [R.randint(-3, 4) for _ in range(3)]
    i = R.randrange(3)
    if b[i] == 0:
        raise Skip()
    rest = sum(a[j] * b[j] for j in range(3) if j != i)
    lam = Q(-rest, b[i])
    a_t = [r'\lambda' if j == i else a[j] for j in range(3)]
    parts = []
    for c, e in zip(a_t, [r'\hat{i}', r'\hat{j}', r'\hat{k}']):
        if c == r'\lambda':
            parts.append(('+ ' if parts else '') + r'\lambda' + e)
        else:
            parts.append(('' if not parts else ('+ ' if c > 0 else '- ')) + ('' if abs(c) == 1 else str(abs(c) if parts else c)) + ('-' if (not parts and c == -1) else '') + e)
    lam_s = sp.symbols('lambda'); chk = sp.solve(sum((lam_s if j == i else a[j]) * b[j] for j in range(3)), lam_s) == [lam]
    return dict(q=r'Find \(\lambda\) if \(%s\) is perpendicular to \(%s\).' % (' '.join(parts), vt(b)), ans=lam, check=chk,
                sol=r'Dot product \(= %d\lambda %s %d = 0\), so \(\lambda = %s\).' % (b[i], sgn(rest), abs(rest), tex(lam)))

@mcq('calc', 2, 'Forgets the 2 a·b term or its sign', r'\(|\vec{a} \pm \vec{b}|^2 = |\vec{a}|^2 + |\vec{b}|^2 \pm 2\vec{a}\cdot\vec{b}\).', n=10)
def magsum(R):
    a, b = R.randint(2, 6), R.randint(2, 6); d = R.randint(-4, 6); s = pick(R, ['+', '-'])
    val = a * a + b * b + (2 * d if s == '+' else -2 * d)
    if val <= 0:
        raise Skip()
    right = sp.sqrt(val)
    w = pick_wrong(R, right, [sp.sqrt(a * a + b * b), Integer(a + b), sp.sqrt(a * a + b * b + (-2 * d if s == '+' else 2 * d)), sp.sqrt(a * a + b * b + (d if s == '+' else -d))])
    return dict(q=r'\(|\vec{a}| = %d\), \(|\vec{b}| = %d\) and \(\vec{a}\cdot\vec{b} = %d\). Then \(|\vec{a} %s \vec{b}|\) equals' % (a, b, d, s), a=right, w=w,
                sol=r'\(|\vec{a} %s \vec{b}|^2 = %d + %d %s 2(%d) = %d\), so the answer is \(%s\).' % (s, a * a, b * b, s, d, val, tex(right)))

note(310, 'cross', 'Vector (cross) product',
     r'\(\vec{a}\times\vec{b}\) is perpendicular to both, with magnitude \(|\vec{a}||\vec{b}|\sin\theta\) = area of the parallelogram on \(\vec{a}\) and \(\vec{b}\). Work it out as a determinant. \(\vec{b}\times\vec{a} = -\vec{a}\times\vec{b}\).',
     [r'\(\vec{a}\times\vec{b} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ a_1 & a_2 & a_3 \\ b_1 & b_2 & b_3 \end{vmatrix}\)', r'Area of parallelogram \(= |\vec{a}\times\vec{b}|\); triangle \(= \frac{1}{2}|\vec{a}\times\vec{b}|\)', r'\(\vec{a}\parallel\vec{b} \iff \vec{a}\times\vec{b} = \vec{0}\)', r'\(|\vec{a}\times\vec{b}|^2 + (\vec{a}\cdot\vec{b})^2 = |\vec{a}|^2|\vec{b}|^2\)'],
     r'A sign slip in the \(\hat{j}\) term: it is \(-(a_1b_3 - a_3b_1)\).', 'i, j, k on top; minus in the middle.')

@mcq('calc', 2, 'Drops the minus sign on the j term or reverses the order', r'Expand the determinant with \(\hat{i}, \hat{j}, \hat{k}\) on top; the \(\hat{j}\) term carries a minus sign.', n=10)
def crossp(R):
    a = [R.randint(-3, 3) for _ in range(3)]; b = [R.randint(-3, 3) for _ in range(3)]
    c = V(*a).cross(V(*b))
    if not any(c) or sum(1 for v in c if v != 0) < 2:
        raise Skip()
    jflip = [c[0], -c[1], c[2]]
    w = pick_wrong(R, vt(c), [vt([-v for v in c]), vt(jflip), vt([a[1] * b[2] + a[2] * b[1], a[2] * b[0] + a[0] * b[2], a[0] * b[1] + a[1] * b[0]]), vt([p * q for p, q in zip(a, b)])])
    return dict(q=r'For \(\vec{a} = %s\) and \(\vec{b} = %s\), \(\vec{a}\times\vec{b}\) is' % (vt(a), vt(b)), a=M(vt(c)), w=[M(s) for s in w],
                sol=r'\(\hat{i}(%d) - \hat{j}(%d) + \hat{k}(%d) = %s\).' % (c[0], -c[1], c[2], vt(c)))

@mcq('calc', 3, 'Forgets the half for a triangle or adds the vectors', r'Area of a parallelogram is \(|\vec{a}\times\vec{b}|\); a triangle is half of that.', n=10)
def area_cross(R):
    a = [R.randint(-2, 3) for _ in range(3)]; b = [R.randint(-2, 3) for _ in range(3)]
    c = V(*a).cross(V(*b)); m2 = sum(v * v for v in c)
    if m2 == 0:
        raise Skip()
    tri = pick(R, [True, False])
    A = sp.sqrt(m2) / (2 if tri else 1)
    w = pick_wrong(R, A, [sp.sqrt(m2) * (1 if tri else Q(1, 2)), Integer(m2), sp.sqrt(m2) * 2, Integer(abs(sum(p * q for p, q in zip(a, b)))) or Integer(m2) + 1])
    what = 'triangle with two sides' if tri else 'parallelogram with adjacent sides'
    return dict(q=r'The area of the %s \(\vec{a} = %s\) and \(\vec{b} = %s\) is' % (what, vt(a), vt(b)), a=A, w=w,
                sol=r'\(\vec{a}\times\vec{b} = %s\), \(|\vec{a}\times\vec{b}| = \sqrt{%d}\). Area \(= %s\).' % (vt(c), m2, tex(A)))

fixed('concept', 1, 'Mixes up the dot and cross products of unit vectors', r'\(\hat{i}\cdot\hat{i} = 1\), \(\hat{i}\times\hat{i} = \vec{0}\), and \(\hat{i}\times\hat{j} = \hat{k}\) going round i, j, k.', [
    [r'\(\hat{i}\times\hat{j}\) equals', r'\(\hat{k}\)', r'\(-\hat{k}\)', r'\(0\)', r'\(1\)', r'Cyclic order \(\hat{i} \to \hat{j} \to \hat{k}\) gives \(+\hat{k}\).'],
    [r'\(\hat{j}\times\hat{i}\) equals', r'\(-\hat{k}\)', r'\(\hat{k}\)', r'\(0\)', r'\(1\)', r'Against the cyclic order: \(-\hat{k}\).'],
    [r'\(\hat{k}\cdot\hat{k}\) equals', r'\(1\)', r'\(0\)', r'\(\hat{k}\)', r'\(\vec{0}\)', 'A unit vector dotted with itself gives 1.'],
    [r'\(\vec{a}\cdot(\vec{a}\times\vec{b})\) equals', r'\(0\)', r'\(|\vec{a}|^2|\vec{b}|\)', r'\(\vec{a}\times\vec{b}\)', r'\(1\)', r'\(\vec{a}\times\vec{b}\) is perpendicular to \(\vec{a}\).'],
    [r'If \(|\vec{a}\times\vec{b}| = \vec{a}\cdot\vec{b}\) for non-zero vectors, the angle between them is', r'\(\frac{\pi}{4}\)', r'\(\frac{\pi}{2}\)', r'\(0\)', r'\(\frac{\pi}{3}\)', r'\(\sin\theta = \cos\theta\) gives \(\theta = \frac{\pi}{4}\).'],
])
ar(r'If \(\vec{a}\cdot\vec{b} = 0\) for non-zero vectors \(\vec{a}\) and \(\vec{b}\), then \(\vec{a}\) is perpendicular to \(\vec{b}\).', r'\(\vec{a}\cdot\vec{b} = |\vec{a}||\vec{b}|\cos\theta\).', 'a', r'With non-zero lengths, \(\cos\theta = 0\) so \(\theta = \frac{\pi}{2}\): R explains A.', leaf='dot')
ar(r'\(\vec{a}\times\vec{b} = \vec{b}\times\vec{a}\) for all vectors.', r'\(|\vec{a}\times\vec{b}| = |\vec{b}\times\vec{a}|\).', 'd', r'A is false: \(\vec{b}\times\vec{a} = -\vec{a}\times\vec{b}\). R is true: the two have the same length.')

# ======================= 311 Three Dimensional Geometry =======================
note(311, 'direction', 'Direction cosines and ratios',
     r'Direction cosines \(l, m, n\) are the cosines of the angles a line makes with the axes, and \(l^2 + m^2 + n^2 = 1\). Any numbers \(a, b, c\) proportional to them are direction ratios; divide by \(\sqrt{a^2 + b^2 + c^2}\) to get the cosines.',
     [r'\(l^2 + m^2 + n^2 = 1\)', r'\(l = \frac{a}{\sqrt{a^2 + b^2 + c^2}}\), and so on', r'Line through \(P, Q\): direction ratios \(x_2 - x_1, y_2 - y_1, z_2 - z_1\)'],
     'Giving direction ratios when direction cosines are asked.', 'Cosines: ratios scaled to length one.')

@mcq('calc', 1, 'Gives the direction ratios or divides by the wrong number', r'Divide each direction ratio by \(\sqrt{a^2 + b^2 + c^2}\).', n=10)
def dcs(R):
    v, n = quad(R)
    right = r'%s, %s, %s' % tuple(tex(Q(c, n)) for c in v)
    w = [r'%d, %d, %d' % tuple(v), r'%s, %s, %s' % tuple(tex(Q(c, n * n)) for c in v), ', '.join([tex(Q(-v[0], n))] + [tex(Q(c, n)) for c in v[1:]])]
    if len({right} | set(w)) < 4:
        raise Skip()
    return dict(q=r'The direction cosines of a line with direction ratios \(%d, %d, %d\) are' % tuple(v), a=M(right), w=[M(s) for s in w], check=sum(Q(c, n) ** 2 for c in v) == 1,
                sol=r'\(\sqrt{%s} = %d\), so the direction cosines are \(%s\). (The negatives of all three also describe the line.)' % (' + '.join(str(c * c) for c in v), n, right))

fixed('concept', 2, 'Uses the angles in place of their cosines', r'Take the cosine of each angle; check \(l^2 + m^2 + n^2 = 1\).', [
    [r'A line makes angles \(90^\circ, 135^\circ, 45^\circ\) with the \(x\), \(y\) and \(z\) axes. Its direction cosines are', r'\(0, -\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\)', r'\(0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\)', r'\(1, -\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\)', r'\(90, 135, 45\)', r'\(\cos 90^\circ = 0\), \(\cos 135^\circ = -\frac{1}{\sqrt{2}}\), \(\cos 45^\circ = \frac{1}{\sqrt{2}}\).'],
    [r'The direction cosines of the \(y\)-axis are', r'\(0, 1, 0\)', r'\(1, 0, 0\)', r'\(0, 0, 1\)', r'\(1, 1, 0\)', r'The \(y\)-axis makes \(90^\circ, 0^\circ, 90^\circ\) with the axes.'],
    [r'If a line makes equal angles with the three axes, its direction cosines are', r'\(\pm\frac{1}{\sqrt{3}}, \pm\frac{1}{\sqrt{3}}, \pm\frac{1}{\sqrt{3}}\) (all the same sign)', r'\(\frac{1}{3}, \frac{1}{3}, \frac{1}{3}\)', r'\(1, 1, 1\)', r'\(\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\)', r'\(3l^2 = 1\) gives \(l = \pm\frac{1}{\sqrt{3}}\).'],
])

note(311, 'line', 'Equation of a line',
     r'Through the point \(\vec{a}\) parallel to \(\vec{b}\): \(\vec{r} = \vec{a} + \lambda\vec{b}\). In Cartesian form, through \((x_1, y_1, z_1)\) with direction ratios \(a, b, c\): \(\frac{x - x_1}{a} = \frac{y - y_1}{b} = \frac{z - z_1}{c}\).',
     [r'\(\vec{r} = \vec{a} + \lambda\vec{b}\)', r'\(\frac{x - x_1}{a} = \frac{y - y_1}{b} = \frac{z - z_1}{c}\)', r'Through two points: direction \(\vec{b} = \vec{q} - \vec{p}\)'],
     r'Putting the point in the denominators and the direction ratios in the numerators.', 'Point on top (subtracted), direction underneath.')

def cart(P, d):
    return r' = '.join(r'\frac{%s}{%d}' % (tex(s - p), c) for s, p, c in zip(symbols('x y z'), P, d))

@mcq('calc', 2, 'Swaps the point and the direction or gets the signs wrong', r'Form: \(\frac{x - x_1}{a} = \frac{y - y_1}{b} = \frac{z - z_1}{c}\).', n=10)
def line_eq(R):
    P = [R.randint(-4, 4) for _ in range(3)]; d = [nz(R, -4, 5) for _ in range(3)]
    if P == d or not any(P):
        raise Skip()
    right = cart(P, d)
    w = [cart([-p for p in P], d), cart(d, [p if p else 1 for p in P]) if all(P) else cart(P, [c + 1 if c != -1 else 2 for c in d]), cart(P, [-c if i == 0 else c for i, c in enumerate(d)])]
    if len({right} | set(w)) < 4:
        raise Skip()
    return dict(q=r'The Cartesian equation of the line through \((%d, %d, %d)\) parallel to \(%s\) is' % tuple(P + [vt(d)]), a=M(right), w=[M(s) for s in w],
                sol=r'Point \((%d, %d, %d)\), direction ratios \(%d, %d, %d\): \(%s\).' % tuple(P + d + [right]))

note(311, 'angle', 'Angle between two lines',
     r'Use the direction vectors: \(\cos\theta = \frac{|\vec{b_1}\cdot\vec{b_2}|}{|\vec{b_1}||\vec{b_2}|}\). The lines are perpendicular when \(a_1a_2 + b_1b_2 + c_1c_2 = 0\) and parallel when the direction ratios are proportional.',
     [r'\(\cos\theta = \left|\frac{a_1a_2 + b_1b_2 + c_1c_2}{\sqrt{a_1^2 + b_1^2 + c_1^2}\sqrt{a_2^2 + b_2^2 + c_2^2}}\right|\)', r'Perpendicular: \(a_1a_2 + b_1b_2 + c_1c_2 = 0\)', r'Parallel: \(\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}\)'],
     'Using points on the lines in place of their direction ratios.', 'Angle between lines = angle between their directions.')

@num('calc', 2, [r'\(\cos\theta = \frac{|\vec{b_1}\cdot\vec{b_2}|}{|\vec{b_1}||\vec{b_2}|}\)', r'\(\cos\theta = \vec{b_1}\cdot\vec{b_2}\)', r'\(\cos\theta = \frac{|\vec{b_1}\times\vec{b_2}|}{|\vec{b_1}||\vec{b_2}|}\)', r'Use the points on the lines'], 'Dot product of the direction vectors over the product of their lengths.')
def angle_lines(R):
    b1, n1 = quad(R); b2, n2 = quad(R)
    d = abs(sum(p * q for p, q in zip(b1, b2)))
    if d == 0:
        raise Skip()
    P1 = [R.randint(-3, 3) for _ in range(3)]; P2 = [R.randint(-3, 3) for _ in range(3)]
    return dict(q=r'Find \(\cos\theta\), where \(\theta\) is the acute angle between the lines \(%s\) and \(%s\).' % (cart(P1, b1), cart(P2, b2)), ans=Q(d, n1 * n2),
                sol=r'Directions \((%d, %d, %d)\) and \((%d, %d, %d)\): \(\cos\theta = \frac{%d}{%d \times %d} = %s\).' % tuple(b1 + b2 + [d, n1, n2, tex(Q(d, n1 * n2))]))

@num('calc', 2, [r'\(a_1a_2 + b_1b_2 + c_1c_2 = 0\)', r'\(\frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2}\)', r'\(a_1 + a_2 = 0\)', r'Points on the lines are equal'], 'Perpendicular lines have zero dot product of direction ratios.')
def perp_lines(R):
    b1 = [nz(R, -3, 4) for _ in range(3)]; b2 = [nz(R, -3, 4) for _ in range(3)]
    i = R.randrange(3); rest = sum(b1[j] * b2[j] for j in range(3) if j != i)
    k = Q(-rest, b1[i])
    d2 = [r'k' if j == i else str(b2[j]) for j in range(3)]
    l1 = r' = '.join(r'\frac{%s}{%d}' % (s, c) for s, c in zip(['x - 1', 'y + 2', 'z'], b1))
    l2 = r' = '.join(r'\frac{%s}{%s}' % (s, c) for s, c in zip(['x', 'y - 3', 'z + 1'], d2))
    return dict(q=r'Find \(k\) if the lines \(%s\) and \(%s\) are perpendicular.' % (l1, l2), ans=k,
                sol=r'\(%s = 0\), so \(k = %s\).' % (' + '.join('(%s)(%s)' % (b1[j], 'k' if j == i else b2[j]) for j in range(3)), tex(k)))

note(311, 'shortest-distance', 'Shortest distance between two lines',
     r'For skew lines \(\vec{r} = \vec{a_1} + \lambda\vec{b_1}\) and \(\vec{r} = \vec{a_2} + \mu\vec{b_2}\): \(d = \left|\frac{(\vec{b_1}\times\vec{b_2})\cdot(\vec{a_2} - \vec{a_1})}{|\vec{b_1}\times\vec{b_2}|}\right|\). For parallel lines with direction \(\vec{b}\): \(d = \frac{|\vec{b}\times(\vec{a_2} - \vec{a_1})|}{|\vec{b}|}\). If \(d = 0\) the lines intersect.',
     [r'Skew: \(d = \frac{|(\vec{b_1}\times\vec{b_2})\cdot(\vec{a_2} - \vec{a_1})|}{|\vec{b_1}\times\vec{b_2}|}\)', r'Parallel: \(d = \frac{|\vec{b}\times(\vec{a_2} - \vec{a_1})|}{|\vec{b}|}\)'],
     r'Using \(\vec{a_1} + \vec{a_2}\), or dividing by \(|\vec{b_1}||\vec{b_2}|\).', 'Cross the directions, dot with the gap, divide by the cross.')

@mcq('calc', 4, 'Divides by the wrong length or uses the sum of the points', r'Find \(\vec{b_1}\times\vec{b_2}\), dot it with \(\vec{a_2} - \vec{a_1}\), divide by \(|\vec{b_1}\times\vec{b_2}|\).', n=10)
def sd(R):
    a1 = [R.randint(-2, 3) for _ in range(3)]; a2 = [R.randint(-2, 3) for _ in range(3)]
    b1 = [R.randint(-2, 3) for _ in range(3)]; b2 = [R.randint(-2, 3) for _ in range(3)]
    c = V(*b1).cross(V(*b2)); m2 = c.dot(c)
    if m2 == 0:
        raise Skip()
    g = V(*a2) - V(*a1); num_ = c.dot(g)
    if num_ == 0:
        raise Skip()
    d = sp.radsimp(abs(num_) / sp.sqrt(m2))
    w = pick_wrong(R, d, [Integer(abs(num_)), sp.radsimp(abs(c.dot(V(*a2) + V(*a1))) / sp.sqrt(m2)), sp.radsimp(abs(num_) / (sp.sqrt(V(*b1).dot(V(*b1))) * sp.sqrt(V(*b2).dot(V(*b2))))), sp.radsimp(abs(num_) / m2)])
    return dict(q=r'The shortest distance between \(\vec{r} = (%s) + \lambda(%s)\) and \(\vec{r} = (%s) + \mu(%s)\) is' % (vt(a1), vt(b1), vt(a2), vt(b2)), a=d, w=w,
                sol=r'\(\vec{b_1}\times\vec{b_2} = %s\), \(\vec{a_2} - \vec{a_1} = %s\). Dot product \(= %d\), \(|\vec{b_1}\times\vec{b_2}| = \sqrt{%d}\). \(d = %s\).' % (vt(c), vt(g), num_, m2, tex(d)))

ar(r'The lines \(\vec{r} = \hat{i} + \lambda(2\hat{i} + 3\hat{j} + 6\hat{k})\) and \(\vec{r} = 2\hat{j} + \mu(4\hat{i} + 6\hat{j} + 12\hat{k})\) are parallel.', r'Two lines are parallel when their direction ratios are proportional.', 'a', r'\(4 : 6 : 12 = 2(2 : 3 : 6)\), so by R the lines are parallel.', leaf='angle')
ar(r'The direction cosines of the \(x\)-axis are \(1, 0, 0\).', r'The \(x\)-axis makes angles \(0^\circ, 90^\circ, 90^\circ\) with the \(x\), \(y\) and \(z\) axes.', 'a', 'The cosines of those angles are 1, 0, 0.', leaf='direction')

# ======================= 312 Linear Programming =======================
note(312, 'corner-point', 'Corner point method',
     r'Draw each constraint as a line, shade the side that satisfies it, and find the feasible region. If it is bounded, the maximum and the minimum of \(Z = ax + by\) occur at corner points: evaluate \(Z\) at every corner and compare.',
     [r'Corner points: intersections of the boundary lines inside the region', r'Bounded region: max and min both exist, at corners', r'Unbounded: check with \(ax + by > M\) (or \(< m\)) whether the region meets that half plane'],
     'Missing a corner point, or reading a corner that is outside the region.', 'Corners carry the crown.')

def lp_region(R):
    """Random bounded region in the first quadrant from two constraints, returned with its corner points."""
    for _ in range(100):
        a1, b1, c1 = R.randint(1, 3), R.randint(1, 3), R.randint(6, 18)
        a2, b2, c2 = R.randint(1, 4), R.randint(1, 4), R.randint(6, 24)
        if a1 * b2 == a2 * b1:
            continue
        lines = [(a1, b1, c1), (a2, b2, c2), (1, 0, 0), (0, 1, 0)]
        pts = set()
        for (p, q, r), (s, u, v) in itertools.combinations(lines, 2):
            det = p * u - q * s
            if det == 0:
                continue
            X = F(r * u - q * v, det); Y = F(p * v - r * s, det)
            if X >= 0 and Y >= 0 and a1 * X + b1 * Y <= c1 and a2 * X + b2 * Y <= c2:
                pts.add((X, Y))
        if len(pts) == 4 and all(p[0].denominator == 1 and p[1].denominator == 1 for p in pts):
            return (a1, b1, c1), (a2, b2, c2), sorted(pts)
    raise Skip()

def ineq(a, b, c, s=r'\le'):
    return r'%s %s %d' % (tex(a * symbols('x') + b * symbols('y')), s, c)

@num('calc', 4, [r'Find every corner point of the feasible region and evaluate \(Z\) at each', r'Evaluate \(Z\) at the intercepts of the first line only', r'Put \(x = y\)', r'Evaluate \(Z\) at the origin only'], 'Sketch the two lines, find the four corners (including the origin), put each into Z.')
def lp_solve(R):
    L1, L2, pts = lp_region(R)
    p, q = R.randint(1, 6), R.randint(1, 6)
    Z = {pt: p * pt[0] + q * pt[1] for pt in pts}
    v = max(Z.values())
    # brute force check on a fine grid of feasible rational points
    best = max(p * F(i, 4) + q * F(j, 4) for i in range(0, 4 * 25) for j in range(0, 4 * 25) if L1[0] * F(i, 4) + L1[1] * F(j, 4) <= L1[2] and L2[0] * F(i, 4) + L2[1] * F(j, 4) <= L2[2])
    return dict(q=r'Maximise \(Z = %s\) subject to \(%s\), \(%s\), \(x \ge 0\), \(y \ge 0\). Give the maximum value of \(Z\).' % (tex(p * x + q * y), ineq(*L1), ineq(*L2)), ans=Integer(int(v)), check=(best <= v),
                sol=r'Corner points: %s. Values of \(Z\): %s. Maximum \(Z = %d\).' % (', '.join('(%d, %d)' % (a, b) for a, b in pts), ', '.join(str(Z[pt]) for pt in pts), v))

@num('calc', 2, [r'Evaluate \(Z\) at every corner point and take the largest or smallest', r'Average the values of \(Z\)', r'Use the corner farthest from the origin', r'Use the first corner given'], 'Put each corner into Z and compare.')
def lp_corner(R):
    pts = sorted({(R.randint(0, 8), R.randint(0, 8)) for _ in range(4)})
    if len(pts) < 4:
        raise Skip()
    p, q = R.randint(-3, 6), R.randint(1, 6)
    Z = [p * a + q * b for a, b in pts]
    ask = pick(R, ['maximum', 'minimum'])
    v = max(Z) if ask == 'maximum' else min(Z)
    return dict(q=r'The corner points of a bounded feasible region are %s. Find the %s value of \(Z = %s\).' % (', '.join(r'\((%d, %d)\)' % pt for pt in pts), ask, tex(p * x + q * y)), ans=Integer(v),
                sol='Values of Z: %s. The %s is %d.' % (', '.join('%d' % z for z in Z), ask, v))

@mcq('concept', 2, 'Tests only one constraint', 'Put the point into every constraint; it must satisfy all of them.', n=10)
def lp_point(R):
    L1, L2, pts = lp_region(R)
    ok = lambda P: P[0] >= 0 and P[1] >= 0 and L1[0] * P[0] + L1[1] * P[1] <= L1[2] and L2[0] * P[0] + L2[1] * P[1] <= L2[2]
    cand = [(i, j) for i in range(0, 12) for j in range(0, 12)]
    good = [P for P in cand if ok(P) and P != (0, 0)]
    bad1 = [P for P in cand if L1[0] * P[0] + L1[1] * P[1] <= L1[2] and not ok(P)]
    bad2 = [P for P in cand if L2[0] * P[0] + L2[1] * P[1] <= L2[2] and not ok(P)]
    if not good or not bad1 or not bad2:
        raise Skip()
    g = pick(R, good); w = [pick(R, bad1), pick(R, bad2), (-1, R.randint(0, 2))]
    if len({g, *w}) < 4:
        raise Skip()
    return dict(q=r'Which point lies in the feasible region of \(%s\), \(%s\), \(x \ge 0\), \(y \ge 0\)?' % (ineq(*L1), ineq(*L2)), a=r'\((%d, %d)\)' % g, w=[r'\((%d, %d)\)' % P for P in w],
                sol=r'\((%d, %d)\) satisfies every constraint. Each of the others breaks at least one.' % g)

fixed('concept', 2, 'Misremembers what the corner point theorems say', 'Recall the two NCERT theorems on bounded and unbounded regions.', [
    ['In a linear programming problem with a bounded feasible region, the objective function', 'has both a maximum and a minimum, each at a corner point', 'has only a maximum', 'may have no maximum', 'takes its maximum at the centre of the region', 'NCERT Theorem 2: a bounded region guarantees both, and they occur at corner points.'],
    [r'If the maximum of \(Z\) occurs at two corner points \(P\) and \(Q\), then', r'every point on the segment \(PQ\) gives the same maximum', r'only \(P\) and \(Q\) give the maximum', 'the problem has no solution', 'the region must be unbounded', r'\(Z\) is linear, so it is constant along the edge \(PQ\).'],
    ['The region that satisfies all the constraints of a linear programming problem is called the', 'feasible region', 'optimal region', 'objective region', 'infeasible region', 'Points in it are feasible solutions; the best one is the optimal solution.'],
    ['The objective function of a linear programming problem is', r'a linear function such as \(Z = ax + by\) to be maximised or minimised', 'one of the constraints', 'always a quadratic function', 'the boundary of the feasible region', 'It is the linear quantity we optimise.'],
])
ar(r'\(Z = 3x + 2y\) has no maximum value on the region \(x + y \ge 4\), \(x \ge 0\), \(y \ge 0\).', r'On this region \(Z\) can be made as large as we like.', 'a', r'The region is unbounded upwards: taking \(x\) large makes \(Z\) large, so no maximum exists, exactly as R says.')

# ======================= 313 Probability =======================
note(313, 'conditional', 'Conditional probability',
     r'\(P(A|B)\) is the probability of \(A\) given that \(B\) has happened: \(P(A|B) = \frac{P(A\cap B)}{P(B)}\), \(P(B) \ne 0\). With equally likely outcomes, count inside \(B\) only.',
     [r'\(P(A|B) = \frac{P(A\cap B)}{P(B)}\)', r'\(P(A\cap B) = P(B)P(A|B) = P(A)P(B|A)\)', r'\(P(A\'|B) = 1 - P(A|B)\)'],
     r'Dividing by \(P(A)\) instead of \(P(B)\) for \(P(A|B)\).', 'Given B: B becomes the whole world.')

def frac_s(f):
    return tex(sp.Rational(f.numerator, f.denominator))

@num('calc', 2, [r'\(P(A|B) = \frac{P(A\cap B)}{P(B)}\)', r'\(P(A|B) = \frac{P(A\cap B)}{P(A)}\)', r'\(P(A|B) = P(A)P(B)\)', r'\(P(A|B) = P(A) + P(B)\)'], 'Divide the probability of both by the probability of the given event.')
def cond_formula(R):
    den = pick(R, [10, 12, 15, 20]); pb = F(R.randint(3, den - 2), den); pab = F(R.randint(1, int(pb * den) - 1), den)
    return dict(q=r'\(P(B) = %s\) and \(P(A\cap B) = %s\). Find \(P(A|B)\).' % (frac_s(pb), frac_s(pab)), ans=sp.Rational(pab / pb),
                sol=r'\(P(A|B) = \frac{%s}{%s} = %s\).' % (frac_s(pab), frac_s(pb), frac_s(pab / pb)))

DICE = [
    ('the sum is %d', lambda s: (lambda o: o[0] + o[1] == s), range(4, 11)),
    ('the sum is greater than %d', lambda s: (lambda o: o[0] + o[1] > s), range(6, 10)),
    ('the first die shows %d', lambda s: (lambda o: o[0] == s), range(1, 7)),
    ('at least one die shows %d', lambda s: (lambda o: s in o), range(1, 7)),
    ('both numbers are odd%s', lambda s: (lambda o: o[0] % 2 and o[1] % 2), ['']),
    ('the two numbers are equal%s', lambda s: (lambda o: o[0] == o[1]), ['']),
]

@num('calc', 3, [r'Count outcomes in \(A\cap B\) and in \(B\); divide', r'Count outcomes in \(A\) and divide by 36', r'Count \(A\cap B\) and divide by 36', r'Multiply \(P(A)\) by \(P(B)\)'], 'List the outcomes of B first; then count those that are also in A.')
def dice(R):
    (ta, fa, ra), (tb, fb, rb) = R.sample(DICE, 2)
    sa, sb = pick(R, ra), pick(R, rb)
    A, B = fa(sa), fb(sb)
    om = [(i, j) for i in range(1, 7) for j in range(1, 7)]
    nB = sum(1 for o in om if B(o)); nAB = sum(1 for o in om if A(o) and B(o))
    if nB == 0 or nAB == 0 or nAB == nB:
        raise Skip()
    return dict(q=r'Two fair dice are thrown. Find the probability that %s, given that %s.' % (ta % sa if '%' in ta else ta, tb % sb if '%' in tb else tb), ans=Q(nAB, nB),
                sol=r'Outcomes with the given condition: %d. Of these, %d also satisfy the event. \(P = \frac{%d}{%d} = %s\).' % (nB, nAB, nAB, nB, tex(Q(nAB, nB))))

note(313, 'independent', 'Independent events',
     r'\(A\) and \(B\) are independent if \(P(A\cap B) = P(A)P(B)\), that is, knowing one does not change the chance of the other. Then \(A\) and \(B\'\), \(A\'\) and \(B\), \(A\'\) and \(B\'\) are also independent. Mutually exclusive events with non-zero probabilities are never independent.',
     [r'\(P(A\cap B) = P(A)P(B)\)', r'\(P(A\cup B) = P(A) + P(B) - P(A)P(B)\)', r'\(P(\text{at least one}) = 1 - P(A\')P(B\')\)'],
     'Treating mutually exclusive as the same as independent.', 'Independent: multiply. Exclusive: they cannot meet.')

@num('calc', 2, [r'\(P(A\cup B) = P(A) + P(B) - P(A)P(B)\)', r'\(P(A\cup B) = P(A) + P(B)\)', r'\(P(A\cup B) = P(A)P(B)\)', r'\(P(A\cup B) = 1 - P(A) - P(B)\)'], r'For independent events, \(P(A\cap B) = P(A)P(B)\); then use the addition rule.')
def indep(R):
    pa, pb = F(R.randint(1, 9), 10), F(R.randint(1, 9), 10)
    kind = pick(R, ['union', 'none', 'one'])
    if kind == 'union':
        v = pa + pb - pa * pb; qd = r'Find \(P(A\cup B)\).'; s = r'\(%s + %s - %s \times %s = %s\)' % (frac_s(pa), frac_s(pb), frac_s(pa), frac_s(pb), frac_s(v))
    elif kind == 'none':
        v = (1 - pa) * (1 - pb); qd = 'Find the probability that neither happens.'; s = r'\(P(A\')P(B\') = %s \times %s = %s\)' % (frac_s(1 - pa), frac_s(1 - pb), frac_s(v))
    else:
        v = pa * (1 - pb) + pb * (1 - pa); qd = 'Find the probability that exactly one of them happens.'; s = r'\(P(A)P(B\') + P(A\')P(B) = %s\)' % frac_s(v)
    return dict(q=r'\(A\) and \(B\) are independent events with \(P(A) = %s\) and \(P(B) = %s\). %s' % (frac_s(pa), frac_s(pb), qd), ans=sp.Rational(v), sol=s + '.')

fixed('concept', 2, 'Confuses independent and mutually exclusive events', r'Independent: \(P(A\cap B) = P(A)P(B)\). Mutually exclusive: \(P(A\cap B) = 0\).', [
    [r'If \(A\) and \(B\) are mutually exclusive with \(P(A) > 0\) and \(P(B) > 0\), then they are', 'not independent', 'always independent', 'independent only if P(A) = P(B)', 'exhaustive', r'\(P(A\cap B) = 0\) but \(P(A)P(B) > 0\), so the product rule fails.'],
    [r'If \(A\) and \(B\) are independent, then \(P(A|B)\) equals', r'\(P(A)\)', r'\(P(B)\)', r'\(P(A)P(B)\)', r'\(0\)', r'\(\frac{P(A)P(B)}{P(B)} = P(A)\): knowing \(B\) does not change \(A\).'],
    [r'\(P(A|A)\) for an event with \(P(A) > 0\) equals', '1', '0', r'\(P(A)\)', r'\(P(A)^2\)', r'\(\frac{P(A\cap A)}{P(A)} = 1\).'],
    [r'If \(A\) and \(B\) are independent, then \(A\'\) and \(B\'\) are', 'independent', 'mutually exclusive', 'exhaustive', 'equally likely', r'\(P(A\'\cap B\') = 1 - P(A\cup B) = (1 - P(A))(1 - P(B))\).'],
])

note(313, 'bayes', "Total probability and Bayes' theorem",
     r'If \(E_1, E_2, \dots, E_n\) split the sample space, then \(P(A) = \sum P(E_i)P(A|E_i)\) (total probability), and the chance that \(A\) came from \(E_i\) is \(P(E_i|A) = \frac{P(E_i)P(A|E_i)}{\sum_j P(E_j)P(A|E_j)}\) (Bayes). Draw a tree.',
     [r'\(P(A) = \sum_i P(E_i)P(A|E_i)\)', r'\(P(E_i|A) = \frac{P(E_i)P(A|E_i)}{\sum_j P(E_j)P(A|E_j)}\)'],
     r'Using \(P(A|E_i)\) itself as the answer, without the weights \(P(E_i)\).', 'One branch over all branches.')

def bayes_setup(R):
    k = pick(R, [2, 3])
    if k == 2:
        p1 = F(pick(R, [3, 4, 6, 7]), 10); pri = [p1, 1 - p1]
    else:
        a = pick(R, [(5, 3, 2), (4, 4, 2), (3, 3, 4), (5, 2, 3), (2, 3, 5)]); pri = [F(v, 10) for v in a]
    lik = [F(R.randint(1, 9), 100) for _ in range(k)]
    names = ['A', 'B', 'C'][:k]
    return pri, lik, names

def pct(f):
    return '%s%%' % (f * 100 if (f * 100).denominator == 1 else float(f * 100))

@num('application', 4, [r"Bayes: \(\frac{P(E_i)P(A|E_i)}{\sum_j P(E_j)P(A|E_j)}\)", r'\(P(A|E_i)\) on its own', r'\(P(E_i)\) on its own', r'\(P(E_i)P(A|E_i)\) without dividing'], 'Draw the tree: the chosen branch over the total of all defective branches.')
def bayes(R):
    pri, lik, names = bayes_setup(R)
    i = R.randrange(len(pri))
    tot = sum(p * l for p, l in zip(pri, lik))
    v = pri[i] * lik[i] / tot
    desc = ', '.join('%s makes %s' % (n, pct(p)) for n, p in zip(names, pri))
    dd = ', '.join('%s of the bolts from %s' % (pct(l), n) for n, l in zip(names, lik))
    return dict(q=r'Machines %s make bolts in a factory: %s of the output. %s are defective. A bolt picked at random is defective. Find the probability that it was made by %s.' % (' and '.join(names) if len(names) == 2 else 'A, B and C', desc, dd[0].upper() + dd[1:], names[i]),
                ans=sp.Rational(v), sol=r'Total \(P(D) = %s = %s\). \(P(%s|D) = \frac{%s}{%s} = %s\).' % (' + '.join(r'%s \times %s' % (frac_s(p), frac_s(l)) for p, l in zip(pri, lik)), frac_s(tot), names[i], frac_s(pri[i] * lik[i]), frac_s(tot), frac_s(v)))

@num('application', 3, [r'\(P(A) = \sum_i P(E_i)P(A|E_i)\)', r'Add the \(P(A|E_i)\)', r'Multiply the \(P(A|E_i)\)', r'Average the \(P(A|E_i)\)'], 'Each branch: P(machine) times P(defective from it). Add the branches.')
def total(R):
    pri, lik, names = bayes_setup(R)
    tot = sum(p * l for p, l in zip(pri, lik))
    return dict(q=r'Machines %s make %s of the bolts in a factory, and %s of their bolts are defective respectively. Find the probability that a bolt picked at random is defective.' % (', '.join(names), ', '.join(pct(p) for p in pri), ', '.join(pct(l) for l in lik)),
                ans=sp.Rational(tot), sol=r'\(P(D) = %s = %s\).' % (' + '.join(r'%s \times %s' % (frac_s(p), frac_s(l)) for p, l in zip(pri, lik)), frac_s(tot)))

@num('application', 3, [r"Bayes over two bags, each chosen with probability \(\frac{1}{2}\)", r'Count the red balls in both bags together', r'Use only the bag with more red balls', r'\(\frac{1}{2}\) always'], 'Each bag has probability 1/2; then use Bayes.')
def bags(R):
    r1, b1, r2, b2 = R.randint(1, 6), R.randint(1, 6), R.randint(1, 6), R.randint(1, 6)
    pr1, pr2 = F(r1, r1 + b1), F(r2, r2 + b2)
    if pr1 == pr2:
        raise Skip()
    v = (F(1, 2) * pr1) / (F(1, 2) * pr1 + F(1, 2) * pr2)
    return dict(q=r'Bag I has %d red and %d black balls; bag II has %d red and %d black balls. A bag is chosen at random and a ball drawn from it is red. Find the probability that it came from bag I.' % (r1, b1, r2, b2),
                ans=sp.Rational(v), sol=r'\(\frac{\frac{1}{2}\cdot%s}{\frac{1}{2}\cdot%s + \frac{1}{2}\cdot%s} = %s\).' % (frac_s(pr1), frac_s(pr1), frac_s(pr2), frac_s(v)))

note(313, 'random-variable', 'Random variables and their mean',
     r'A random variable takes numerical values with probabilities that add up to 1. Its mean (expectation) is \(E(X) = \sum x_i p_i\). If the probabilities contain an unknown \(k\), first use \(\sum p_i = 1\).',
     [r'\(\sum p_i = 1\)', r'\(E(X) = \mu = \sum x_i p_i\)'],
     r'Adding the values \(x_i\) in place of \(x_i p_i\), or forgetting to find \(k\) first.', 'Weights first, then the weighted average.')

@num('calc', 2, [r'\(E(X) = \sum x_i p_i\)', r'\(\sum x_i\)', r'\(\frac{\sum x_i}{n}\)', r'\(\sum p_i\)'], 'Multiply each value by its probability and add.')
def mean_rv(R):
    xs = sorted(R.sample(range(-2, 6), 4)); den = pick(R, [8, 10, 12])
    cuts = sorted(R.sample(range(1, den), 3)); ps = [F(b - a, den) for a, b in zip([0] + cuts, cuts + [den])]
    m = sum(xv * p for xv, p in zip(xs, ps))
    tab = r'\begin{array}{c|cccc} X & %s \\ \hline P(X) & %s \end{array}' % (' & '.join(map(str, xs)), ' & '.join(frac_s(p) for p in ps))
    return dict(q=r'Find the mean of \(X\): \[%s\]' % tab, ans=sp.Rational(m), check=(sum(ps) == 1),
                sol=r'\(E(X) = %s = %s\).' % (' + '.join(r'(%d)\left(%s\right)' % (xv, frac_s(p)) for xv, p in zip(xs, ps)), frac_s(m)))

@num('calc', 2, [r'Use \(\sum P(X = x) = 1\)', r'Set \(k\) equal to the largest probability', r'\(k = 1\)', r'Use \(E(X) = 1\)'], 'All the probabilities must add up to 1.')
def find_k(R):
    xs = list(range(1, R.randint(3, 5) + 1)); kind = pick(R, ['kx', 'kx2'])
    tot = sum(xs) if kind == 'kx' else sum(v * v for v in xs)
    return dict(q=r'\(X\) takes the values %s with \(P(X = x) = %s\). Find \(k\).' % (', '.join(map(str, xs)), 'kx' if kind == 'kx' else 'kx^2'), ans=Q(1, tot),
                sol=r'\(k(%s) = 1\), so \(k = %s\).' % (' + '.join(str(v if kind == 'kx' else v * v) for v in xs), tex(Q(1, tot))))

ar(r'If \(A\) and \(B\) are independent with \(P(A) = 0.3\) and \(P(B) = 0.4\), then \(P(A\cap B) = 0.12\).', r'For independent events \(P(A\cap B) = P(A)P(B)\).', 'a', r'\(0.3 \times 0.4 = 0.12\), straight from R.', leaf='independent')
ar('Two mutually exclusive events with non-zero probabilities are independent.', r'For mutually exclusive events, \(P(A\cap B) = 0\).', 'd', r'A is false: \(P(A)P(B) > 0 = P(A\cap B)\). R is true.', leaf='independent')
