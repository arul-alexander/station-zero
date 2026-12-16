"""Unit III Calculus: 305 to 309."""
from mlib import *
from mlib import _num_zero

unit('u2')
C_ = symbols('C')

def poly_t(e):
    return tex(sp.expand(e))

# ======================= 305 Continuity and Differentiability =======================
note(305, 'continuity', 'Continuity at a point',
     r'\(f\) is continuous at \(x = c\) when the left hand limit, the right hand limit and \(f(c)\) are all equal. For a piecewise function, equate the two pieces at the joining point to find an unknown constant.',
     [r'\(\lim_{x \to c^-} f(x) = \lim_{x \to c^+} f(x) = f(c)\)', r'Polynomials, \(\sin x\), \(\cos x\), \(e^x\) are continuous everywhere', r'\(\lim_{x \to c} \frac{x^2 - c^2}{x - c} = 2c\)'],
     'Checking only one side of the point, or putting the value of the wrong piece at the joining point.', 'Both sides must meet the dot.')

@num('calc', 2, [r'Equate the two pieces at the joining point: LHL = RHL = \(f(c)\)', r'Set each piece equal to zero', r'Differentiate both pieces and equate', r'Equate the two pieces at \(x = 0\)'], 'Put x = c into both pieces and set them equal.')
def cont_k(R):
    c = pick(R, [1, 2, 3, -1, -2]); a = R.randint(-4, 5); b = nz(R, -3, 3); d = R.randint(-5, 5)
    k = sp.Rational(b * c * c + d - a, c)
    k_ = symbols('k')
    sol = sp.solve(sp.Eq(k_ * c + a, b * c * c + d), k_)
    f = r'f(x) = \begin{cases} kx %s %d, & x \le %d \\ %s, & x > %d \end{cases}' % (sgn(a), abs(a), c, poly_t(b * x ** 2 + d), c)
    return dict(q=r'Find \(k\) so that \(%s\) is continuous at \(x = %d\).' % (f, c), ans=k, check=(sol == [k]),
                sol=r'LHL = \(f(%d) = %s\) and RHL = \(%s\). Equal: \(k = %s\).' % (c, tex(c * k_ + a), tex(b * c * c + d), tex(k)))

@num('calc', 2, [r'Factor and cancel: \(\frac{x^2 - c^2}{x - c} = x + c\), then take the limit', r'Put \(x = c\) straight into the fraction', r'Differentiate the denominator only', r'The limit of a fraction is always 1'], 'Factor the top, cancel (x − c), then put x = c.')
def cont_lim(R):
    c = pick(R, [1, 2, 3, 4, 5, -2, -3]); m = pick(R, [1, 2, 3])
    lim = sp.limit((x ** 2 - c ** 2) / (m * (x - c)), x, c)
    return dict(q=r'\(f(x) = \frac{x^2 - %d}{%s}\) for \(x \ne %d\), and \(f(%d) = k\). Find \(k\) if \(f\) is continuous at \(x = %d\).' % (c * c, tex(m * (x - c)), c, c, c),
                ans=lim, sol=r'\(\frac{(x - %d)(x %s %d)}{%s} \to \frac{%d}{%d}\) as \(x \to %d\), so \(k = %s\).' % (c, sgn(c), abs(c), tex(m * (x - c)), 2 * c, m, c, tex(lim)))

ar(r'\(f(x) = |x|\) is continuous at \(x = 0\).', r'\(f(x) = |x|\) is differentiable at \(x = 0\).', 'c', r'A is true: both one-sided limits and \(f(0)\) are 0. R is false: the left derivative is \(-1\) and the right derivative is \(1\).')
ar('Every differentiable function is continuous.', 'Every continuous function is differentiable.', 'c', r'A is true (NCERT theorem). R is false: \(|x|\) is continuous at 0 but not differentiable there.')

note(305, 'chain', 'Chain rule',
     r'For a function of a function, differentiate the outer function at the inner one, then multiply by the derivative of the inner function.',
     [r'\(\frac{d}{dx} f(g(x)) = f\'(g(x)) \cdot g\'(x)\)', r'\(\frac{d}{dx}\sin(u) = \cos u \frac{du}{dx}\), \(\frac{d}{dx}e^u = e^u \frac{du}{dx}\), \(\frac{d}{dx}\log u = \frac{1}{u}\frac{du}{dx}\)'],
     'Stopping after the outer derivative and dropping the factor from the inside.', 'Outside first, then times the inside derivative.')

OUTER = [('sin', sin), ('cos', cos), ('exp', exp), ('log', log), ('sqrt', sqrt), ('tan', tan)]

@mcq('calc', 2, 'Drops the derivative of the inner function', 'Differentiate the outer function, keep the inside as it is, then multiply by the derivative of the inside.', n=12)
def chain(R):
    nm, F = pick(R, OUTER)
    a, n, b = nz(R, -3, 4), pick(R, [1, 2, 3]), R.randint(1, 5)
    if nm in ('log', 'sqrt') and a < 0:
        a = -a
    if n == 1 and a == 1:
        raise Skip()
    u = a * x ** n + b
    f = F(u)
    d = sp.diff(f, x)
    outer_only = sp.diff(F(t), t).subs(t, u)
    w = pick_wrong(R, d, [outer_only, -d, outer_only * a * x ** n, d / (n if n > 1 else 2), outer_only * sp.diff(u, x) * u])
    return dict(q=r'\(\frac{d}{dx}\left[%s\right]\) equals' % tex(f), a=d, w=w,
                sol=r'Outer derivative at the inside: \(%s\). Inside derivative: \(%s\). Product: \(%s\).' % (tex(outer_only), tex(sp.diff(u, x)), tex(d)))

note(305, 'product-quotient', 'Product and quotient rules',
     'Product: first times the derivative of the second, plus second times the derivative of the first. Quotient: (bottom times derivative of top minus top times derivative of bottom) over bottom squared.',
     [r'\((uv)\' = uv\' + vu\'\)', r'\(\left(\frac{u}{v}\right)\' = \frac{vu\' - uv\'}{v^2}\)'],
     'Writing (uv)′ = u′v′, or swapping the order of subtraction in the quotient rule.', 'Low d-high minus high d-low, over low squared.')

@mcq('calc', 2, 'Multiplies the two derivatives', r'\((uv)' + "'" + r' = uv' + "'" + r' + vu' + "'" + r'\).', n=10)
def product(R):
    n = pick(R, [1, 2, 3]); g = pick(R, [sin(x), cos(x), exp(x), log(x), exp(2 * x)])
    f = x ** n * g
    d = sp.diff(f, x)
    w = pick_wrong(R, d, [sp.diff(x ** n, x) * sp.diff(g, x), x ** n * sp.diff(g, x), sp.diff(x ** n, x) * g - x ** n * sp.diff(g, x), d + sp.diff(x ** n, x) * g])
    return dict(q=r'If \(y = %s\), then \(\frac{dy}{dx}\) is' % tex(f), a=sp.expand(d), w=w, sol=r'\(u = %s,\ v = %s\): \(uv\' + vu\' = %s\).' % (tex(x ** n), tex(g), tex(sp.expand(d))))

@num('calc', 3, [r'\(\left(\frac{u}{v}\right)\' = \frac{vu\' - uv\'}{v^2}\), then substitute', r'\(\frac{u\'}{v\'}\)', r'\(\frac{uv\' - vu\'}{v^2}\)', r'\(\frac{vu\' - uv\'}{v}\)'], 'Use the quotient rule, then put in the value of x.')
def quotient_at(R):
    a, b, c, d = nz(R, -3, 4), R.randint(-4, 4), R.randint(1, 3), nz(R, -4, 4)
    if a * d - b * c == 0:
        raise Skip()
    x0 = R.randint(-2, 3)
    if c * x0 + d == 0:
        raise Skip()
    f = (a * x + b) / (c * x + d)
    v = sp.diff(f, x).subs(x, x0)
    return dict(q=r'If \(f(x) = \frac{%s}{%s}\), find \(f\'(%d)\).' % (lin(a, b), lin(c, d), x0), ans=v,
                sol=r'\(f\'(x) = \frac{(%s)(%d) - (%s)(%d)}{(%s)^2} = \frac{%d}{(%s)^2}\). At \(x = %d\): \(%s\).' % (lin(c, d), a, lin(a, b), c, lin(c, d), a * d - b * c, lin(c, d), x0, tex(v)))

note(305, 'implicit', 'Implicit differentiation',
     r'When \(y\) is not given on its own, differentiate every term with respect to \(x\), writing \(\frac{dy}{dx}\) each time you differentiate a term with \(y\). Then collect the \(\frac{dy}{dx}\) terms.',
     [r'\(\frac{d}{dx}y^2 = 2y\frac{dy}{dx}\)', r'\(\frac{d}{dx}(xy) = x\frac{dy}{dx} + y\)'],
     r'Forgetting the \(\frac{dy}{dx}\) after differentiating \(y^2\) or \(xy\).', 'Every y you touch leaves a dy/dx behind.')

@mcq('calc', 3, r'Forgets the dy/dx on the y terms or flips the fraction', r'Differentiate term by term, collect the \(\frac{dy}{dx}\) terms on one side.', n=10)
def implicit(R):
    a, b, c = R.randint(1, 3), R.randint(-3, 3), R.randint(1, 3)
    if b == 0:
        raise Skip()
    form = pick(R, [1, 2])
    F = a * x ** 2 + b * x * y + c * y ** 2 if form == 1 else x ** 3 + y ** 3 - 3 * a * x * y
    d = sp.simplify(sp.idiff(F, y, x))
    Fx, Fy = sp.diff(F, x), sp.diff(F, y)
    check = same(d, -Fx / Fy)
    w = pick_wrong(R, d, [Fx / Fy, -Fy / Fx, Fy / Fx, -sp.diff(F.subs(y, 0), x) / sp.diff(F.subs(x, 0), y)])
    rhs = 7 if form == 1 else 0
    return dict(q=r'If \(%s = %d\), then \(\frac{dy}{dx}\) is' % (tex(F), rhs), a=sp.factor(d), w=[sp.factor(v) for v in w], check=check,
                sol=r'Differentiate: \(%s + (%s)\frac{dy}{dx} = 0\), so \(\frac{dy}{dx} = %s\).' % (tex(Fx), tex(Fy), tex(sp.factor(d))))

note(305, 'inverse-trig-derivative', 'Derivatives of inverse trig functions',
     'Learn the six standard results and combine them with the chain rule.',
     [r'\(\frac{d}{dx}\sin^{-1}x = \frac{1}{\sqrt{1 - x^2}}\), \(\frac{d}{dx}\cos^{-1}x = -\frac{1}{\sqrt{1 - x^2}}\)', r'\(\frac{d}{dx}\tan^{-1}x = \frac{1}{1 + x^2}\), \(\frac{d}{dx}\cot^{-1}x = -\frac{1}{1 + x^2}\)', r'\(\frac{d}{dx}\sec^{-1}x = \frac{1}{|x|\sqrt{x^2 - 1}}\)'],
     r'Forgetting the minus sign for \(\cos^{-1}\) and \(\cot^{-1}\), or the chain rule factor.', 'Co- functions get the minus.')

@mcq('calc', 2, 'Forgets the chain factor or the minus sign of the co-function', 'Write the standard derivative with the inside in place of x, then multiply by the derivative of the inside.', n=10)
def inv_trig_d(R):
    nm, F = pick(R, [('asin', asin), ('acos', acos), ('atan', atan)])
    u = pick(R, [2 * x, 3 * x, x ** 2, x / 2, sqrt(x)]) if nm == 'atan' else pick(R, [2 * x, x / 2, x ** 2, 3 * x])
    f = F(u); d = sp.diff(f, x)
    base = sp.diff(F(t), t).subs(t, u)
    w = pick_wrong(R, d, [base, -d, sp.diff(F(t), t).subs(t, x) * sp.diff(u, x), base / sp.diff(u, x)])
    return dict(q=r'\(\frac{d}{dx}\left[%s\right]\) equals' % tex(f), a=d, w=w, sol=r'Standard derivative at \(%s\) is \(%s\); times \(\frac{d}{dx}(%s) = %s\) gives \(%s\).' % (tex(u), tex(base), tex(u), tex(sp.diff(u, x)), tex(d)))

note(305, 'log-diff', 'Logarithmic differentiation',
     r'For \(y = u^v\) with \(x\) in both base and power, take logs first: \(\log y = v \log u\), then differentiate both sides. Also useful for long products and quotients.',
     [r'\(\frac{1}{y}\frac{dy}{dx} = \frac{d}{dx}(v\log u)\)', r'\(\frac{d}{dx}x^x = x^x(1 + \log x)\)'],
     r'Using the power rule on \(x^x\) (giving \(x \cdot x^{x-1}\)) or the exponential rule (giving \(x^x \log x\)). Both miss a term.',
     'Variable up and down? Take logs.')

LOGD = [
    (x ** x, x ** x * (1 + log(x)), [x * x ** (x - 1), x ** x * log(x), x ** x * (1 - log(x))]),
    (x ** sin(x), x ** sin(x) * (cos(x) * log(x) + sin(x) / x), [sin(x) * x ** (sin(x) - 1), x ** sin(x) * cos(x) * log(x), x ** sin(x) * (cos(x) * log(x) - sin(x) / x)]),
    (sin(x) ** x, sin(x) ** x * (log(sin(x)) + x * cot(x) if False else log(sin(x)) + x * cos(x) / sin(x)), [x * sin(x) ** (x - 1) * cos(x), sin(x) ** x * log(sin(x)), sin(x) ** x * (log(sin(x)) - x * cos(x) / sin(x))]),
    (x ** log(x), x ** log(x) * 2 * log(x) / x, [log(x) * x ** (log(x) - 1), x ** log(x) * log(x) ** 2, x ** log(x) * 2 * log(x)]),
    (x ** (1 / x), x ** (1 / x) * (1 - log(x)) / x ** 2, [x ** (1 / x) * (1 + log(x)) / x ** 2, (1 / x) * x ** (1 / x - 1), x ** (1 / x) * log(x) / x ** 2]),
    (x ** cos(x), x ** cos(x) * (cos(x) / x - sin(x) * log(x)), [cos(x) * x ** (cos(x) - 1), x ** cos(x) * (cos(x) / x + sin(x) * log(x)), -x ** cos(x) * sin(x) * log(x)]),
    ((log(x)) ** x, log(x) ** x * (log(log(x)) + 1 / log(x)), [x * log(x) ** (x - 1), log(x) ** x * log(log(x)), log(x) ** x * (log(log(x)) - 1 / log(x))]),
]
DISP = {0: r'x^x(1 + \log x)', 1: r'x^{\sin x}\left(\cos x \log x + \frac{\sin x}{x}\right)', 2: r'(\sin x)^x\left(\log \sin x + x\cot x\right)', 3: r'\frac{2x^{\log x}\log x}{x}', 4: r'\frac{x^{1/x}(1 - \log x)}{x^2}', 5: r'x^{\cos x}\left(\frac{\cos x}{x} - \sin x \log x\right)', 6: r'(\log x)^x\left(\log(\log x) + \frac{1}{\log x}\right)'}

@mcq('calc', 3, 'Treats a variable power like a constant power or a constant base', r'Take logs: \(\log y = v\log u\), then differentiate both sides.', n=7)
def logdiff(R):
    i = R.randrange(len(LOGD))
    f, a, ws = LOGD[i]
    check = same(sp.diff(f, x), a)
    return dict(q=r'If \(y = %s\), then \(\frac{dy}{dx}\) is' % tex(f), a=a, w=ws, check=check,
                sol=r'\(\log y = %s\). Differentiate both sides and multiply by \(y\): \(\frac{dy}{dx} = %s\).' % (tex(sp.expand_log(log(f), force=True)), DISP[i]))

note(305, 'parametric', 'Parametric differentiation',
     r'When \(x\) and \(y\) are both given in terms of a parameter \(t\), divide the two derivatives.',
     [r'\(\frac{dy}{dx} = \frac{dy/dt}{dx/dt}\)', r'\(\frac{d^2y}{dx^2} = \frac{d}{dt}\left(\frac{dy}{dx}\right) \div \frac{dx}{dt}\)'],
     r'Dividing the wrong way round, \(\frac{dx/dt}{dy/dt}\).', 'y over x, each with its own dt.')

@mcq('calc', 2, 'Divides the derivatives the wrong way round', r'\(\frac{dy}{dx} = \frac{dy/dt}{dx/dt}\).', n=10)
def parametric(R):
    a = R.randint(1, 4); b = R.randint(1, 5)
    X, Y = pick(R, [(a * t ** 2, 2 * a * t), (a * cos(t), b * sin(t)), (a * (t - sin(t)), a * (1 - cos(t))), (t + 1 / t, t - 1 / t), (a * cos(t) ** 3, a * sin(t) ** 3), (a * t ** 2, a * t ** 3)])
    d = sp.simplify(sp.diff(Y, t) / sp.diff(X, t))
    w = pick_wrong(R, d, [sp.simplify(sp.diff(X, t) / sp.diff(Y, t)), -d, sp.diff(Y, t) * sp.diff(X, t), sp.diff(Y, t)])
    return dict(q=r'If \(x = %s\) and \(y = %s\), then \(\frac{dy}{dx}\) is' % (tex(X), tex(Y)), a=d, w=w,
                sol=r'\(\frac{dx}{dt} = %s\), \(\frac{dy}{dt} = %s\), so \(\frac{dy}{dx} = %s\).' % (tex(sp.diff(X, t)), tex(sp.diff(Y, t)), tex(d)))

note(305, 'second-derivative', 'Second order derivatives',
     r'Differentiate twice. Questions often ask you to show that \(y\) satisfies a relation such as \(y\'\' + y = 0\): find \(y\'\) and \(y\'\'\) and substitute.',
     [r'\(y = A\sin x + B\cos x \Rightarrow y\'\' = -y\)', r'\(y = e^{mx} \Rightarrow y\'\' = m^2 y\)'],
     'Differentiating only once, or making a sign slip in the second step.', 'Twice, then substitute.')

@num('calc', 2, [r'Differentiate twice, then put in the value of \(x\)', r'Differentiate once and put in \(x\)', r'Square the first derivative', r'Divide \(f\) by \(x^2\)'], r'Find \(y\'\'\) first, then substitute.')
def second(R):
    a, b, c = nz(R, -3, 3), R.randint(-4, 4), R.randint(-5, 5); x0 = R.randint(-2, 2)
    f = a * x ** 3 + b * x ** 2 + c * x
    v = sp.diff(f, x, 2).subs(x, x0)
    return dict(q=r'If \(y = %s\), find \(\frac{d^2y}{dx^2}\) at \(x = %d\).' % (tex(f), x0), ans=v, sol=r'\(y\' = %s\), \(y\'\' = %s\). At \(x = %d\): \(%s\).' % (tex(sp.diff(f, x)), tex(sp.diff(f, x, 2)), x0, tex(v)))

@mcq('calc', 3, 'Gets the sign or the constant wrong in the relation', r'Find \(y\'\) and \(y\'\'\), then try each relation.', n=8)
def second_rel(R):
    m = pick(R, [1, 2, 3]); A, B = symbols('A B')
    kind = pick(R, ['trig', 'exp'])
    if kind == 'trig':
        Y = A * sin(m * x) + B * cos(m * x); right = r"y'' + %sy = 0" % ('' if m == 1 else m * m); vals = [(1, m * m)]
        wrong = [r"y'' - %sy = 0" % ('' if m == 1 else m * m), r"y'' + %sy = 0" % (m if m > 1 else 2), r"y' + %sy = 0" % ('' if m == 1 else m)]
        chk = same(sp.diff(Y, x, 2) + m * m * Y, 0)
    else:
        Y = A * exp(m * x) + B * exp(-m * x); right = r"y'' - %sy = 0" % ('' if m == 1 else m * m)
        wrong = [r"y'' + %sy = 0" % ('' if m == 1 else m * m), r"y'' - %sy = 0" % (m if m > 1 else 2), r"y' - %sy = 0" % ('' if m == 1 else m)]
        chk = same(sp.diff(Y, x, 2) - m * m * Y, 0)
    return dict(q=r'If \(y = %s\) for constants \(A\) and \(B\), then' % tex(Y), a=M(right), w=[M(s) for s in wrong], check=chk,
                sol=r'\(y\'\' = %s\), which is \(%s\) times \(y\).' % (tex(sp.diff(Y, x, 2)), tex(sp.simplify(sp.diff(Y, x, 2) / Y))))

# ======================= 306 Application of Derivatives =======================
note(306, 'rate', 'Rate of change',
     r'If \(y\) depends on \(x\) and \(x\) changes with time, \(\frac{dy}{dt} = \frac{dy}{dx}\cdot\frac{dx}{dt}\). Write the formula linking the two quantities, differentiate with respect to \(t\), then put in the values at that instant.',
     [r'Circle: \(A = \pi r^2 \Rightarrow \frac{dA}{dt} = 2\pi r\frac{dr}{dt}\)', r'Sphere: \(V = \frac{4}{3}\pi r^3 \Rightarrow \frac{dV}{dt} = 4\pi r^2\frac{dr}{dt}\)', r'Cube: \(V = x^3 \Rightarrow \frac{dV}{dt} = 3x^2\frac{dx}{dt}\)'],
     'Putting in the value of the radius before differentiating.', 'Differentiate first, substitute last.')

@num('calc', 2, [r'\(\frac{dV}{dt} = \frac{dV}{dx}\cdot\frac{dx}{dt}\)', r'Put the value in first, then differentiate', r'\(\frac{dV}{dt} = \frac{dx}{dt}\)', r'\(\frac{dV}{dt} = \frac{V}{t}\)'], 'Write the formula, differentiate with respect to t, then substitute.')
def rate_num(R):
    shape = pick(R, ['square', 'cube', 'cubesurf'])
    s, r = R.randint(2, 12), pick(R, [1, 2, 3, Q(1, 2)])
    if shape == 'square':
        v = 2 * s * r; q = r'The side of a square grows at \(%s\) cm/s. How fast is its area growing (in cm²/s) when the side is %d cm?' % (tex(r), s); sl = r'\(\frac{dA}{dt} = 2x\frac{dx}{dt} = 2(%d)(%s) = %s\).' % (s, tex(r), tex(v))
    elif shape == 'cube':
        v = 3 * s * s * r; q = r'The edge of a cube grows at \(%s\) cm/s. How fast is its volume growing (in cm³/s) when the edge is %d cm?' % (tex(r), s); sl = r'\(\frac{dV}{dt} = 3x^2\frac{dx}{dt} = 3(%d)^2(%s) = %s\).' % (s, tex(r), tex(v))
    else:
        v = 12 * s * r; q = r'The edge of a cube grows at \(%s\) cm/s. How fast is its surface area growing (in cm²/s) when the edge is %d cm?' % (tex(r), s); sl = r'\(S = 6x^2\), \(\frac{dS}{dt} = 12x\frac{dx}{dt} = 12(%d)(%s) = %s\).' % (s, tex(r), tex(v))
    return dict(q=q, ans=v, sol=sl)

@mcq('calc', 2, 'Substitutes the radius before differentiating, or uses the wrong formula', 'Differentiate the area or volume formula with respect to t, then substitute.', n=10)
def rate_pi(R):
    r0, dr = R.randint(2, 10), pick(R, [1, 2, 3, Q(1, 2)])
    kind = pick(R, ['circle', 'sphere', 'circum'])
    rr = symbols('r')
    if kind == 'circle':
        A = pi * rr ** 2; what = 'area of the circle'; u = 'cm²/s'
    elif kind == 'sphere':
        A = Q(4, 3) * pi * rr ** 3; what = 'volume of the sphere'; u = 'cm³/s'
    else:
        A = 2 * pi * rr; what = 'circumference'; u = 'cm/s'
    a = sp.diff(A, rr).subs(rr, r0) * dr
    w = pick_wrong(R, a, [A.subs(rr, r0) * dr, sp.diff(A, rr).subs(rr, r0), a / 2, 2 * a, a / pi])
    return dict(q=r'The radius of a %s grows at \(%s\) cm/s. How fast is the %s changing when the radius is %d cm?' % ('balloon (a sphere)' if kind == 'sphere' else 'circle', tex(dr), what, r0),
                a=a, w=w, sol=r'\(\frac{d}{dt}\left(%s\right) = %s\cdot\frac{dr}{dt}\). At \(r = %d\): \(%s\) %s.' % (tex(A), tex(sp.diff(A, rr)), r0, tex(a), u))

note(306, 'increasing', 'Increasing and decreasing functions',
     r'\(f\) is increasing where \(f\'(x) > 0\) and decreasing where \(f\'(x) < 0\). Find the points where \(f\'(x) = 0\), split the line at them, and test the sign of \(f\'\) in each interval.',
     [r'\(f\'(x) > 0\) on \((a, b)\) \(\Rightarrow\) increasing', r'\(f\'(x) < 0\) on \((a, b)\) \(\Rightarrow\) decreasing'],
     'Reading the sign of f(x) in place of the sign of f′(x).', 'Slope up, going up.')

@mcq('calc', 3, 'Reads the sign of f instead of f prime, or swaps the intervals', r'Factor \(f\'(x)\), mark its zeros on the number line, test one point in each interval.', n=10)
def incdec(R):
    p, q = sorted(R.sample(range(-3, 5), 2))
    k = pick(R, [1, 2, 3, 6])
    fp = k * (x - p) * (x - q)
    f = sp.integrate(fp, x)
    if any(c.q not in (1, 2, 3) for c in sp.Poly(f, x).coeffs() if c != 0):
        raise Skip()
    dec = r'\((%d, %d)\)' % (p, q); inc = r'\((-\infty, %d) \cup (%d, \infty)\)' % (p, q)
    ask = pick(R, ['decreasing', 'increasing'])
    right = dec if ask == 'decreasing' else inc
    other = inc if ask == 'decreasing' else dec
    w = [other, r'\((%d, \infty)\)' % q, r'\((-\infty, %d)\)' % p]
    mid = sp.Rational(p + q, 2)
    chk = (fp.subs(x, mid) < 0) and (fp.subs(x, q + 1) > 0) and (fp.subs(x, p - 1) > 0)
    return dict(q=r'\(f(x) = %s\) is strictly %s on' % (tex(sp.expand(f)), ask), a=right, w=w, check=bool(chk),
                sol=r'\(f\'(x) = %s = %s\), zero at \(x = %d, %d\). \(f\' < 0\) between them and \(f\' > 0\) outside, so \(f\) decreases on %s and increases on %s.' % (tex(sp.expand(fp)), tex(fp), p, q, dec, inc))

fixed('concept', 2, 'Confuses where a function increases with where it is positive', 'Look at the sign of the derivative on the interval.', [
    [r'\(f(x) = e^{2x}\) on \(\mathbb{R}\) is', 'strictly increasing', 'strictly decreasing', 'neither increasing nor decreasing', 'constant', r'\(f\'(x) = 2e^{2x} > 0\) for every \(x\).'],
    [r'\(f(x) = \log x\) on \((0, \infty)\) is', 'strictly increasing', 'strictly decreasing', 'increasing only for x > 1', 'decreasing for x < 1', r'\(f\'(x) = \frac{1}{x} > 0\) for \(x > 0\).'],
    [r'\(f(x) = \cos x\) on \((0, \pi)\) is', 'strictly decreasing', 'strictly increasing', 'increasing then decreasing', 'constant', r'\(f\'(x) = -\sin x < 0\) on \((0, \pi)\).'],
    [r'\(f(x) = 7 - 3x\) on \(\mathbb{R}\) is', 'strictly decreasing', 'strictly increasing', 'decreasing only for x > 0', 'neither increasing nor decreasing', r'\(f\'(x) = -3 < 0\) everywhere.'],
])
ar(r'\(f(x) = x^3\) is strictly increasing on \(\mathbb{R}\).', r'\(f\'(x) > 0\) for every \(x \in \mathbb{R}\).', 'c', r'A is true: \(x_1 < x_2 \Rightarrow x_1^3 < x_2^3\). R is false: \(f\'(0) = 0\).')

note(306, 'maxima-minima', 'Local maxima and minima',
     r'At a critical point \(f\'(c) = 0\). Second derivative test: \(f\'\'(c) < 0\) gives a local maximum, \(f\'\'(c) > 0\) a local minimum; if \(f\'\'(c) = 0\) use the first derivative test (sign change of \(f\'\)).',
     [r'\(f\'(c) = 0,\ f\'\'(c) < 0 \Rightarrow\) local max', r'\(f\'(c) = 0,\ f\'\'(c) > 0 \Rightarrow\) local min', r'First derivative test: \(f\'\) changes from + to − at a maximum'],
     'Giving the x value when the question asks for the maximum value f(c).', 'Frown at a maximum (f″ < 0), smile at a minimum.')

@num('calc', 3, [r'Solve \(f\'(x) = 0\), check \(f\'\'\) at each point, then find \(f\) there', r'Solve \(f(x) = 0\)', r'Solve \(f\'\'(x) = 0\)', r'Put \(x = 0\) in \(f\)'], 'Critical points from f′ = 0; the sign of f″ tells max from min; the value is f at that point.')
def local_ext(R):
    p = R.randint(1, 3); c = R.randint(-5, 6); k = pick(R, [1, 2])
    f = k * (x ** 3 - 3 * p * p * x) + c
    ask = pick(R, ['maximum', 'minimum'])
    xc = -p if ask == 'maximum' else p
    chk = sp.diff(f, x).subs(x, xc) == 0 and ((sp.diff(f, x, 2).subs(x, xc) < 0) == (ask == 'maximum'))
    v = f.subs(x, xc)
    return dict(q=r'Find the local %s value of \(f(x) = %s\).' % (ask, tex(sp.expand(f))), ans=v, check=bool(chk),
                sol=r'\(f\'(x) = %s = 0\) at \(x = \pm %d\). \(f\'\'(%d) = %s\), so \(x = %d\) gives the local %s, value \(f(%d) = %s\).' % (tex(sp.factor(sp.diff(f, x))), p, xc, tex(sp.diff(f, x, 2).subs(x, xc)), xc, ask, xc, tex(v)))

note(306, 'absolute-extrema', 'Absolute maximum and minimum on a closed interval',
     r'On \([a, b]\), the absolute maximum and minimum are among the values of \(f\) at the critical points inside the interval and at the end points \(a\) and \(b\). Compare them all.',
     [r'Candidates: \(f(a)\), \(f(b)\), \(f(c)\) where \(f\'(c) = 0\), \(c \in (a, b)\)'],
     'Forgetting the end points, or using a critical point that lies outside the interval.', 'Ends and turning points: line them all up.')

@num('calc', 3, [r'Compare \(f\) at the critical points in the interval and at both end points', r'Use only the critical points', r'Use only the end points', r'Solve \(f(x) = 0\)'], 'List the critical points inside the interval and the two end points; evaluate f at each.')
def abs_ext(R):
    p, q = sorted(R.sample(range(-2, 4), 2))
    f = sp.expand(2 * x ** 3 - 3 * (p + q) * x ** 2 + 6 * p * q * x + R.randint(-3, 3))
    a, b = p - R.randint(0, 2), q + R.randint(0, 2)
    cands = [a, b] + [c for c in (p, q) if a < c < b]
    vals = {c: f.subs(x, c) for c in cands}
    ask = pick(R, ['maximum', 'minimum'])
    v = max(vals.values()) if ask == 'maximum' else min(vals.values())
    crit = sp.solve(sp.diff(f, x), x)
    chk = sorted(crit) == [p, q]
    return dict(q=r'Find the absolute %s value of \(f(x) = %s\) on \([%d, %d]\).' % (ask, tex(f), a, b), ans=v, check=chk,
                sol=r'\(f\'(x) = %s\). Values: %s. The %s is \(%s\).' % (tex(6 * (x - p) * (x - q)), ', '.join(r'\(f(%d) = %s\)' % (c, tex(vals[c])) for c in sorted(vals)), ask, tex(v)))

@num('application', 3, [r'Write the quantity in one variable, set its derivative to zero, check with \(f\'\'\)', r'Make the two numbers as different as possible', r'Set the quantity itself to zero', r'Use the end points only'], 'Use the condition to write the product or area in one variable, then maximise.')
def optimise(R):
    kind = pick(R, ['sum', 'perim', 'sum2'])
    if kind == 'sum':
        S = 2 * R.randint(4, 15)
        xx = sp.solve(sp.diff(x * (S - x), x), x)[0]
        return dict(q=r'Two positive numbers have sum %d. Find the largest possible value of their product.' % S, ans=xx * (S - xx), sol=r'\(P = x(%d - x)\), \(P\' = %d - 2x = 0\) at \(x = %d\); \(P\'\' = -2 < 0\). Max \(P = %d\).' % (S, S, S // 2, (S // 2) ** 2))
    if kind == 'perim':
        P = 4 * R.randint(3, 12)
        xx = sp.solve(sp.diff(x * (P / 2 - x), x), x)[0]
        return dict(q=r'A rectangle has perimeter %d cm. Find its largest possible area in cm².' % P, ans=xx * (P / 2 - xx), sol=r'Sides \(x\) and \(%d - x\): \(A = x(%d - x)\), \(A\' = 0\) at \(x = %d\), a square. Max area \(%d\).' % (P // 2, P // 2, P // 4, (P // 4) ** 2))
    S = 3 * R.randint(2, 8)
    # maximise x^2 y with x + y = S
    f = x ** 2 * (S - x); xx = [r for r in sp.solve(sp.diff(f, x), x) if r > 0][0]
    return dict(q=r'Two positive numbers \(x\) and \(y\) have sum %d. Find the largest value of \(x^2 y\).' % S, ans=f.subs(x, xx),
                sol=r'\(f = x^2(%d - x)\), \(f\' = x(%d - 3x) = 0\) at \(x = %s\); \(f\'\' < 0\) there. Max \(= %s\).' % (S, 2 * S, tex(xx), tex(f.subs(x, xx))))

fixed('concept', 2, 'Misreads the second derivative test', r'Max: \(f\'(c) = 0\) and \(f\'\'(c) < 0\). Min: \(f\'(c) = 0\) and \(f\'\'(c) > 0\).', [
    [r'If \(f\'(c) = 0\) and \(f\'\'(c) < 0\), then at \(x = c\), \(f\) has', 'a local maximum', 'a local minimum', 'a point of inflection only', 'no turning point', 'The graph bends down (frowns) at c, so c is a local maximum.'],
    [r'If \(f\'(c) = 0\) and \(f\'\'(c) = 0\), the second derivative test', 'fails; use the first derivative test', 'shows a local maximum', 'shows a local minimum', r'shows that \(f\) is constant', r'With \(f\'\'(c) = 0\) the test gives no answer; check the sign change of \(f\'\) instead.'],
    [r'The function \(f(x) = x^3\) at \(x = 0\) has', 'neither a maximum nor a minimum', 'a local maximum', 'a local minimum', 'an absolute minimum', r'\(f\'(x) = 3x^2\) does not change sign at 0: it is a point of inflection.'],
])

# ======================= 307 Integrals =======================
note(307, 'standard', 'Standard integrals',
     r'Integration reverses differentiation. Learn the standard forms and always add the constant \(C\) to an indefinite integral.',
     [r'\(\int x^n dx = \frac{x^{n+1}}{n + 1} + C\ (n \ne -1)\)', r'\(\int \frac{1}{x}dx = \log|x| + C\)', r'\(\int e^x dx = e^x + C\)', r'\(\int \sin x\,dx = -\cos x + C\), \(\int \sec^2 x\,dx = \tan x + C\)'],
     r'Writing \(\frac{x^{n+1}}{n}\), or using the power rule for \(\frac{1}{x}\).', 'Up one in the power, divide by the new power.')

@mcq('calc', 1, 'Uses the old power in the denominator or forgets log for 1/x', 'Integrate term by term with the standard forms.', n=10, mode='anti')
def std(R):
    a, n, b, c = nz(R, -3, 4), pick(R, [2, 3, 4]), nz(R, -3, 3), pick(R, [0, 1, 2])
    g = pick(R, [exp(x), sin(x), cos(x), 1 / x, sp.sec(x) ** 2])
    f = a * x ** n + b * g + c
    F = sp.integrate(f, x)
    w = pick_wrong(R, F, [a * x ** (n + 1) / n + b * sp.integrate(g, x) + c * x, a * x ** (n + 1) / (n + 1) - b * sp.integrate(g, x) + c * x, sp.diff(f, x), a * n * x ** (n - 1) + b * sp.integrate(g, x)], mode='anti')
    return dict(q=r'\(\int \left(%s\right) dx\) equals' % tex(f), a=F, w=w, check=same(sp.diff(F, x), f), sol=r'Term by term: \(%s + C\). Check by differentiating.' % abslog(tex(F)))

note(307, 'substitution', 'Integration by substitution',
     r'When the integrand contains a function and its derivative, put \(t\) = that function. Then \(dt = g\'(x)dx\) and the integral becomes a standard form in \(t\).',
     [r'\(\int f(g(x))g\'(x)dx = \int f(t)dt\), \(t = g(x)\)', r'\(\int \frac{f\'(x)}{f(x)}dx = \log|f(x)| + C\)', r'\(\int \tan x\,dx = \log|\sec x| + C\)'],
     'Changing the variable but leaving dx in place of dt.', 'Spot the derivative sitting outside.')

@mcq('calc', 2, 'Substitutes but forgets to divide by the constant from dt', r'Choose \(t\) as the inside function; find \(dt\) and rewrite the whole integral in \(t\).', n=10, mode='anti')
def subst(R):
    k = R.randint(1, 4); m = pick(R, [1, 2, 3]); b = R.randint(1, 5)
    kind = pick(R, ['cosx2', 'expx2', 'fprime', 'powsin', 'sqrt'])
    if kind == 'cosx2':
        f = k * x * cos(m * x ** 2); F = Q(k, 2 * m) * sin(m * x ** 2); ws = [k * sin(m * x ** 2), Q(k, m) * sin(m * x ** 2), -Q(k, 2 * m) * sin(m * x ** 2)]
    elif kind == 'expx2':
        f = k * x * exp(m * x ** 2); F = Q(k, 2 * m) * exp(m * x ** 2); ws = [k * exp(m * x ** 2), k * x ** 2 * exp(m * x ** 2) / 2, Q(k, m) * exp(m * x ** 2)]
    elif kind == 'fprime':
        u = x ** 2 + b; f = 2 * k * x / u; F = k * log(u); ws = [k / u, 2 * k * log(u), k * log(u) / (2 * x)]
    elif kind == 'powsin':
        n = pick(R, [2, 3, 4]); f = k * sin(x) ** n * cos(x); F = Q(k, n + 1) * sin(x) ** (n + 1); ws = [Q(k, n + 1) * cos(x) ** (n + 1), -Q(k, n + 1) * sin(x) ** (n + 1), Q(k, n) * sin(x) ** (n + 1)]
    else:
        u = x ** 2 + b; f = k * x / sqrt(u); F = k * sqrt(u); ws = [2 * k * sqrt(u), k * sqrt(u) / 2, Q(k, 2) * log(u)]
    w = pick_wrong(R, F, ws, mode='anti')
    return dict(q=r'\(\int %s\,dx\) equals' % tex(f), a=F, w=w, check=same(sp.diff(F, x), f), sol=r'Put \(t\) = the inside function; \(dt\) matches the rest up to a constant. Result: \(%s + C\).' % abslog(tex(F)))

note(307, 'parts', 'Integration by parts',
     r'\(\int u\,v\,dx = u\int v\,dx - \int\left(u\'\int v\,dx\right)dx\). Choose \(u\) by ILATE: Inverse trig, Log, Algebraic, Trig, Exponential.',
     [r'\(\int u v\,dx = u\int v\,dx - \int u\' \left(\int v\,dx\right) dx\)', r'\(\int e^x(f(x) + f\'(x))dx = e^x f(x) + C\)', r'\(\int \log x\,dx = x\log x - x + C\)'],
     'Choosing the exponential or trig factor as u, which makes the new integral harder.', 'ILATE picks u.')

@mcq('calc', 3, 'Picks the wrong u or drops the minus sign of the second term', r'ILATE: take the algebraic or log factor as \(u\).', n=10, mode='anti')
def parts(R):
    a = pick(R, [1, 2, 3]); kind = pick(R, ['xexp', 'xcos', 'xsin', 'xlog', 'log', 'x2log'])
    if kind == 'xexp':
        f = x * exp(a * x)
    elif kind == 'xcos':
        f = x * cos(a * x)
    elif kind == 'xsin':
        f = x * sin(a * x)
    elif kind == 'xlog':
        f = x * log(x)
    elif kind == 'log':
        f = log(x)
    else:
        f = x ** 2 * log(x)
    F = sp.expand(sp.integrate(f, x))
    terms = sp.Add.make_args(F)
    if len(terms) < 2:
        raise Skip()
    flip = terms[0] - sum(terms[1:])
    w = pick_wrong(R, F, [flip, -F, terms[0], sp.diff(f, x) * x, F + 2 * terms[-1]], mode='anti')
    return dict(q=r'\(\int %s\,dx\) equals' % tex(f), a=F, w=w, check=same(sp.diff(F, x), f), sol=r'By parts with ILATE: \(%s + C\). Differentiate to check.' % abslog(tex(F)))

@mcq('calc', 3, 'Does not spot the e^x(f + f′) pattern', r'Look for \(e^x(f(x) + f\'(x))\): the answer is \(e^x f(x) + C\).', n=6, mode='anti')
def exff(R):
    g = pick(R, [sin(x), 1 / x, tan(x), log(x), x ** 2, 1 / (1 + x), sp.atan(x)])
    f = exp(x) * (g + sp.diff(g, x)); F = exp(x) * g
    w = pick_wrong(R, F, [exp(x) * sp.diff(g, x), -exp(x) * g, exp(x) * (g + sp.diff(g, x)), exp(x) * sp.integrate(g, x) if g not in (sp.atan(x),) else exp(x) * x], mode='anti')
    return dict(q=r'\(\int %s\,dx\) equals' % tex(f), a=F, w=w, check=same(sp.diff(F, x), f), sol=r'Here \(f(x) = %s\) and \(f\'(x) = %s\), so the integral is \(e^x f(x) + C = %s + C\).' % (tex(g), tex(sp.diff(g, x)), tex(F)))

note(307, 'partial-fractions', 'Partial fractions',
     r'Split a proper rational function into simple fractions, then integrate each one to a log. For distinct linear factors: \(\frac{px + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}\).',
     [r'\(\int \frac{dx}{(x - a)(x - b)} = \frac{1}{a - b}\log\left|\frac{x - a}{x - b}\right| + C\)', r'Cover up rule: \(A\) = value of the rest at \(x = a\)'],
     'Losing the factor 1/(a − b), or the sign of B.', 'Cover one factor, put in its root.')

@mcq('calc', 3, 'Loses the constant factor or the sign of the second fraction', 'Split into partial fractions with the cover-up rule, then integrate each to a log.', n=10, mode='anti')
def pf(R):
    a, b = R.sample([-3, -2, -1, 1, 2, 3, 4], 2)
    p = R.randint(0, 3); q = R.randint(-4, 4)
    if p == 0 and q == 0:
        raise Skip()
    f = (p * x + q) / ((x - a) * (x - b))
    A = sp.Rational(p * a + q, a - b); B = sp.Rational(p * b + q, b - a)
    if A == 0 or B == 0:
        raise Skip()
    F = A * log(x - a) + B * log(x - b)
    w = pick_wrong(R, F, [A * log(x - a) - B * log(x - b), B * log(x - a) + A * log(x - b), (p * a + q) * log(x - a) + (p * b + q) * log(x - b), -F], mode='anti')
    return dict(q=r'\(\int \frac{%s}{(%s)(%s)}\,dx\) equals' % (tex(p * x + q), tex(x - a), tex(x - b)), a=F, w=w, check=same(sp.diff(F, x), f),
                sol=r'\(\frac{%s}{(%s)(%s)} = \frac{%s}{%s} + \frac{%s}{%s}\). Integrate: \(%s + C\).' % (tex(p * x + q), tex(x - a), tex(x - b), tex(A), tex(x - a), tex(B), tex(x - b), abslog(tex(F))))

note(307, 'special', 'Special integrals',
     'Standard results for quadratics; complete the square to reach them.',
     [r'\(\int \frac{dx}{x^2 + a^2} = \frac{1}{a}\tan^{-1}\frac{x}{a} + C\)', r'\(\int \frac{dx}{x^2 - a^2} = \frac{1}{2a}\log\left|\frac{x - a}{x + a}\right| + C\)', r'\(\int \frac{dx}{\sqrt{a^2 - x^2}} = \sin^{-1}\frac{x}{a} + C\)', r'\(\int \frac{dx}{\sqrt{x^2 + a^2}} = \log\left|x + \sqrt{x^2 + a^2}\right| + C\)'],
     r'Writing \(\tan^{-1}\frac{x}{a}\) without the factor \(\frac{1}{a}\).', 'Plus with no root: tan inverse. Minus under a root: sin inverse.')

@mcq('calc', 2, 'Mixes up the special forms or drops the 1/a factor', 'Match the integrand to one of the standard quadratic forms.', n=12, mode='anti')
def special(R):
    a = pick(R, [2, 3, 4, 5]); kind = pick(R, ['atan', 'asin', 'diff', 'shift'])
    if kind == 'atan':
        f = 1 / (x ** 2 + a * a); F = sp.atan(x / a) / a; ws = [sp.atan(x / a), sp.asin(x / a), log((x - a) / (x + a)) / (2 * a)]
    elif kind == 'asin':
        f = 1 / sqrt(a * a - x ** 2); F = sp.asin(x / a); ws = [sp.asin(x / a) / a, sp.atan(x / a) / a, sp.acos(x / a) + x]
    elif kind == 'diff':
        f = 1 / (x ** 2 - a * a); F = log((x - a) / (x + a)) / (2 * a); ws = [log((x + a) / (x - a)) / (2 * a), sp.atan(x / a) / a, log((x - a) / (x + a)) / a]
    else:
        h = pick(R, [1, 2, -1]); f = 1 / ((x + h) ** 2 + a * a); F = sp.atan((x + h) / a) / a; ws = [sp.atan(x / a) / a, sp.atan((x + h) / a), sp.atan((x - h) / a) / a]
    w = pick_wrong(R, F, ws, mode='anti')
    qf = tex(f) if kind != 'shift' else r'\frac{1}{%s}' % tex(sp.expand((x + h) ** 2 + a * a))
    return dict(q=r'\(\int %s\,dx\) equals' % qf, a=F, w=w, check=same(sp.diff(F, x), f), sol=r'Standard form%s: \(%s + C\).' % ('' if kind != 'shift' else r' after completing the square, \(%s\)' % tex((x + h) ** 2 + a * a), abslog(tex(F))))

note(307, 'definite', 'Definite integrals',
     r'\(\int_a^b f(x)dx = F(b) - F(a)\) where \(F\) is any antiderivative. No \(+ C\). With a substitution, change the limits too.',
     [r'\(\int_a^b f(x)dx = F(b) - F(a)\)', r'\(\int_a^b f = -\int_b^a f\)', r'\(\int_a^b f = \int_a^c f + \int_c^b f\)'],
     'Subtracting in the wrong order, F(a) − F(b).', 'Top minus bottom.')

@num('calc', 2, [r'Find \(F\) with \(F\' = f\), then \(F(b) - F(a)\)', r'\(f(b) - f(a)\)', r'\(F(a) - F(b)\)', r'\((b - a) f(b)\)'], 'Integrate, then top limit minus bottom limit.')
def defpoly(R):
    a, b = sorted(R.sample(range(-2, 4), 2)); c2, c1, c0 = R.randint(-2, 3), R.randint(-4, 4), R.randint(-3, 3)
    f = c2 * x ** 2 + c1 * x + c0
    if f == 0 or c2 == 0:
        raise Skip()
    v = sp.integrate(f, (x, a, b)); F = sp.integrate(f, x)
    return dict(q=r'Evaluate \(\int_{%d}^{%d} \left(%s\right) dx\).' % (a, b, tex(f)), ans=v, sol=r'\(F(x) = %s\); \(F(%d) - F(%d) = %s\).' % (tex(F), b, a, tex(v)))

@num('calc', 3, [r'Split at the point where the expression inside \(|\ |\) is zero', r'Drop the modulus and integrate', r'Square the integrand', r'Take the modulus of the final answer only'], r'Where is the inside zero? Split there; on each part write \(|\ |\) without the bars, with the right sign.')
def defabs(R):
    c = R.randint(1, 3); b = R.randint(c + 1, c + 3); a = R.randint(c - 3, c - 1)
    v = sp.integrate(sp.Abs(x - c), (x, a, b))
    chk = v == sp.Rational((c - a) ** 2 + (b - c) ** 2, 2)
    return dict(q=r'Evaluate \(\int_{%d}^{%d} |x - %d|\,dx\).' % (a, b, c), ans=v, check=chk,
                sol=r'Split at \(x = %d\): \(\int_{%d}^{%d}(%d - x)dx + \int_{%d}^{%d}(x - %d)dx = %s + %s = %s\).' % (c, a, c, c, c, b, c, tex(Q((c - a) ** 2, 2)), tex(Q((b - c) ** 2, 2)), tex(v)))

note(307, 'properties', 'Properties of definite integrals',
     r'Two properties do most of the work: \(\int_0^a f(x)dx = \int_0^a f(a - x)dx\), and on \([-a, a]\) an odd function integrates to 0 while an even one gives twice the integral from 0 to \(a\).',
     [r'\(\int_0^a f(x)dx = \int_0^a f(a - x)dx\)', r'\(\int_{-a}^a f = 0\) if \(f\) is odd; \(= 2\int_0^a f\) if \(f\) is even', r'\(\int_0^{2a} f = 2\int_0^a f\) if \(f(2a - x) = f(x)\)'],
     r'Using the odd function rule on an interval that is not symmetric about 0.', 'Add the integral to its mirror image.')

@mcq('calc', 3, 'Tries to integrate directly instead of using the property', r'Write \(I\) with \(x\) replaced by \(a - x\), add the two forms of \(I\).', n=8)
def king(R):
    kind = pick(R, ['root', 'trig', 'trig2'])
    if kind == 'root':
        a = pick(R, [2, 3, 4, 5, 6, 8])
        f = sqrt(x) / (sqrt(x) + sqrt(a - x)); lims = (0, a); ans = Q(a, 2); qs = r'\int_0^{%d} \frac{\sqrt{x}}{\sqrt{x} + \sqrt{%d - x}}\,dx' % (a, a)
    elif kind == 'trig':
        n = pick(R, [1, 2, 3, 4]); f = sin(x) ** n / (sin(x) ** n + cos(x) ** n); lims = (0, pi / 2); ans = pi / 4
        qs = r'\int_0^{\pi/2} \frac{\sin^{%d} x}{\sin^{%d} x + \cos^{%d} x}\,dx' % (n, n, n) if n > 1 else r'\int_0^{\pi/2} \frac{\sin x}{\sin x + \cos x}\,dx'
    else:
        n = pick(R, [Q(1, 2), Q(3, 2), Q(1, 3)]); f = sin(x) ** n / (sin(x) ** n + cos(x) ** n); lims = (0, pi / 2); ans = pi / 4
        qs = r'\int_0^{\pi/2} \frac{\sin^{%s} x}{\sin^{%s} x + \cos^{%s} x}\,dx' % ((tex(n),) * 3)
    val = sp.Integral(f, (x,) + lims).evalf(20)
    chk = abs(float(val) - float(ans)) < 1e-8
    a_ = ans
    w = pick_wrong(R, a_, [2 * a_, a_ / 2, a_ * 0 + (lims[1] if kind == 'root' else pi / 2), Integer(1) if kind != 'root' else Integer(0), Integer(0)])
    return dict(q=r'\(%s\) equals' % qs, a=a_, w=w, check=chk, sol=r'With \(x \to %s - x\) the integrand becomes the other part of the fraction. Adding, \(2I = \int 1\,dx = %s\), so \(I = %s\).' % (tex(lims[1]), tex(lims[1]), tex(a_)))

@num('calc', 2, [r'Odd part integrates to 0 on \([-a, a]\); even part gives \(2\int_0^a\)', r'Integrate every term from \(0\) to \(a\)', r'All terms give 0 on a symmetric interval', r'Double every term'], 'Split into odd and even parts.')
def oddeven(R):
    a = R.randint(1, 3); c3, c1, c2, c0 = nz(R, -4, 4), R.randint(-3, 3), R.randint(-2, 3), R.randint(-3, 3)
    g = pick(R, [sin(x), x ** 5, sp.tan(x) if a == 1 else x ** 3])
    f = c3 * x ** 3 + c1 * g + c2 * x ** 2 + c0
    v = sp.integrate(f, (x, -a, a))
    return dict(q=r'Evaluate \(\int_{-%d}^{%d} \left(%s\right) dx\).' % (a, a, tex(f)), ans=v,
                sol=r'The odd terms give 0. The even part: \(2\int_0^{%d}(%s)dx = %s\).' % (a, tex(c2 * x ** 2 + c0), tex(v)))

ar(r'\(\int_{-1}^{1} x^3\,dx = 0\).', r'If \(f\) is an odd function, \(\int_{-a}^{a} f(x)\,dx = 0\).', 'a', r'\(x^3\) is odd, so R gives A directly.')
ar(r'\(\int e^x(\sin x + \cos x)\,dx = e^x \sin x + C\).', r'\(\frac{d}{dx}\left(e^x f(x)\right) = e^x\left(f(x) + f\'(x)\right)\).', 'a', r'With \(f = \sin x\), R shows the derivative of \(e^x\sin x\) is the integrand, so R explains A.', leaf='parts')

# ======================= 308 Application of Integrals =======================
note(308, 'area-curve', 'Area under a curve',
     r'The area between \(y = f(x) \ge 0\), the \(x\)-axis and the lines \(x = a\), \(x = b\) is \(\int_a^b f(x)dx\). For a region against the \(y\)-axis use \(\int_c^d x\,dy\). Draw the region and shade it first.',
     [r'\(A = \int_a^b y\,dx\)', r'\(A = \int_c^d x\,dy\)', r'Below the axis: take \(\left|\int f\,dx\right|\)'],
     'Adding a negative integral for a region below the x-axis.', 'Sketch, shade, then integrate.')

@num('calc', 2, [r'\(A = \int_a^b y\,dx\) with \(y\) from the curve', r'\(A = \int_a^b x\,dy\)', r'\(A = y(b) - y(a)\)', r'\(A = \pi\int_a^b y^2 dx\)'], 'Shade the region, then integrate y with respect to x between the lines.')
def area_poly(R):
    k = pick(R, [1, 2, 3]); a, b = sorted(R.sample(range(0, 4), 2))
    f = k * x ** 2 if R.random() < 0.6 else k * x ** 3
    v = sp.integrate(f, (x, a, b))
    return dict(q=r'Find the area of the region bounded by \(y = %s\), the \(x\)-axis and the lines \(x = %d\) and \(x = %d\).' % (tex(f), a, b), ans=v,
                sol=r'\(A = \int_{%d}^{%d} %s\,dx = %s\) square units.' % (a, b, tex(f), tex(v)))

@num('calc', 3, [r'Use symmetry: \(A = 2\int_0^a 2\sqrt{ax}\,dx\)', r'\(A = \int_0^a 2\sqrt{ax}\,dx\) only', r'\(A = \int_0^a 4ax\,dx\)', r'\(A = \pi a^2\)'], 'The region is symmetric about the x-axis: double the upper half.')
def area_lr(R):
    a = pick(R, [1, 2, 3, Q(1, 2), Q(3, 2)])
    v = 2 * sp.integrate(2 * sqrt(a * x), (x, 0, a))
    chk = sp.simplify(v - Q(8, 3) * a * a) == 0
    return dict(q=r'Find the area of the region bounded by the parabola \(y^2 = %s\) and its latus rectum \(x = %s\).' % (tex(4 * a * x), tex(a)), ans=v, check=chk,
                sol=r'\(A = 2\int_0^{%s} 2\sqrt{%s}\,dx = %s\) square units (in general \(\frac{8}{3}a^2\)).' % (tex(a), tex(a * x), tex(v)))

@mcq('calc', 2, 'Uses the circle formula for the ellipse or forgets the quarter', r'Area of the ellipse is \(\pi ab\); the part in one quadrant is a quarter of it.', n=10)
def area_ellipse(R):
    a, b = R.sample([2, 3, 4, 5], 2); kind = pick(R, ['full', 'quarter', 'circle-half'])
    if kind == 'full':
        A = pi * a * b; q = r'The area enclosed by the ellipse \(\frac{x^2}{%d} + \frac{y^2}{%d} = 1\) is' % (a * a, b * b); ws = [pi * a * a * b * b, pi * (a + b), 4 * a * b]
    elif kind == 'quarter':
        A = pi * a * b / 4; q = r'The area of the region in the first quadrant enclosed by \(\frac{x^2}{%d} + \frac{y^2}{%d} = 1\) and the axes is' % (a * a, b * b); ws = [pi * a * b, pi * a * b / 2, a * b / 4]
    else:
        A = pi * a * a / 2; q = r'The area bounded by \(y = \sqrt{%d - x^2}\) and the \(x\)-axis is' % (a * a); ws = [pi * a * a, pi * a * a / 4, pi * a]
    w = pick_wrong(R, A, ws)
    chk = True
    if kind == 'quarter':
        chk = abs(float(sp.Integral(b * sqrt(1 - x ** 2 / a ** 2), (x, 0, a)).evalf()) - float(A)) < 1e-8
    return dict(q=q, a=A, w=w, check=chk, sol=r'Area \(= %s\) square units.' % tex(A))

@num('calc', 3, [r'\(A = \int_c^d x\,dy\) with \(x = \sqrt{y}\)', r'\(A = \int_c^d y\,dx\)', r'\(A = \int_c^d y^2\,dy\)', r'\(A = d - c\)'], 'The region lies against the y-axis: integrate x with respect to y.')
def area_y(R):
    c, d = sorted(R.sample([0, 1, 4, 9, 16], 2))
    v = sp.integrate(sqrt(y), (y, c, d))
    return dict(q=r'Find the area of the region in the first quadrant bounded by \(y = x^2\), the \(y\)-axis and the lines \(y = %d\) and \(y = %d\).' % (c, d), ans=v,
                sol=r'\(x = \sqrt{y}\). \(A = \int_{%d}^{%d}\sqrt{y}\,dy = \frac{2}{3}\left[y^{3/2}\right]_{%d}^{%d} = %s\).' % (c, d, c, d, tex(v)))

ar(r'The area bounded by \(y = \sin x\) and the \(x\)-axis from \(x = 0\) to \(x = 2\pi\) is 0.', r'\(\int_0^{2\pi} \sin x\,dx = 0\).', 'd', r'A is false: the area is \(2 + 2 = 4\); the part below the axis counts as positive area. R is true.')

# ======================= 309 Differential Equations =======================
note(309, 'order-degree', 'Order and degree',
     r'The <b>order</b> is the order of the highest derivative. The <b>degree</b> is the power of that highest derivative once the equation is a polynomial in the derivatives; it is not defined otherwise (for example with \(\sin y\') \).',
     [r'Order = highest derivative present', r'Degree = its power (polynomial in derivatives only)', r'General solution of an order \(n\) equation has \(n\) arbitrary constants'],
     'Taking the highest power in the equation as the degree, whatever derivative carries it.', 'Order: how high. Degree: how strong.')

@mcq('concept', 1, 'Takes the highest power of any derivative as the degree', 'Find the highest derivative first; its power is the degree.', n=12)
def order_deg(R):
    hi = pick(R, [1, 2, 3]); p = pick(R, [1, 2, 3]); lo_p = pick(R, [2, 3, 4])
    D = {1: r"\frac{dy}{dx}", 2: r"\frac{d^2y}{dx^2}", 3: r"\frac{d^3y}{dx^3}"}
    lowtxt = r'\left(\frac{dy}{dx}\right)^{%d}' % lo_p if hi > 1 else ''
    trans = pick(R, [False, False, True]) and hi > 1
    hitxt = (r'\left(%s\right)^{%d}' % (D[hi], p)) if p > 1 else D[hi]
    if trans:
        eq = hitxt + r' + \sin\left(\frac{dy}{dx}\right) = 0' if R.random() < 0.5 else hitxt + r' + e^{\frac{dy}{dx}} = 0'
        right = 'order %d, degree not defined' % hi
        ws = ['order %d, degree %d' % (hi, p), 'order 1, degree %d' % p, 'order %d, degree 1' % hi]
        sol = r'Highest derivative: order %d. A derivative appears inside \(\sin\) or \(e\), so the equation is not a polynomial in the derivatives: degree not defined.' % hi
    else:
        eq = hitxt + (' + ' + lowtxt if lowtxt else '') + ' + y = %s' % pick(R, ['0', 'x', r'\sin x'])
        right = 'order %d, degree %d' % (hi, p)
        ws = ['order %d, degree %d' % (hi, max(p, lo_p) if lo_p != p else p + 1), 'order %d, degree %d' % (p, hi) if p != hi else 'order %d, degree %d' % (hi + 1, p), 'order %d, degree not defined' % hi]
        sol = r'Highest derivative \(%s\): order %d. Its power is %d: degree %d. The power of a lower derivative does not matter.' % (D[hi], hi, p, p)
    if len({right} | set(ws)) < 4:
        raise Skip()
    return dict(q=r'The order and degree of \(%s\) are' % eq, a=right, w=ws, sol=sol)

fixed('concept', 1, 'Mixes up general and particular solutions', 'Count the arbitrary constants.', [
    [r'The number of arbitrary constants in the general solution of a differential equation of order 3 is', '3', '0', '1', '4', 'A general solution has as many arbitrary constants as the order.'],
    ['The number of arbitrary constants in a particular solution of a differential equation of order 2 is', '0', '2', '1', '3', 'A particular solution has all constants fixed by the given conditions.'],
    [r'\(y = Ce^{2x}\) is the general solution of', r"\(y' = 2y\)", r"\(y' = y\)", r"\(y'' = 2y\)", r"\(y' = 2x\)", r'\(y\' = 2Ce^{2x} = 2y\), with one constant for a first order equation.'],
])

note(309, 'separable', 'Variables separable',
     r'If \(\frac{dy}{dx} = f(x)g(y)\), separate: \(\frac{dy}{g(y)} = f(x)dx\), integrate both sides, and add one constant.',
     [r'\(\int \frac{dy}{g(y)} = \int f(x)dx + C\)', r'\(\frac{dy}{dx} = ky \Rightarrow y = Ce^{kx}\)'],
     'Adding a constant on both sides, or forgetting it.', 'All the y with dy, all the x with dx.')

def implicit_ok(F, rhs):
    """F(x, y) = C solves y' = rhs if F_x + F_y * rhs = 0."""
    return _num_zero(sp.diff(F, x) + sp.diff(F, y) * rhs)

@mcq('calc', 2, 'Separates the variables wrongly or integrates one side incorrectly', r'Bring every \(y\) to the \(dy\) side and every \(x\) to the \(dx\) side, then integrate.', n=8)
def separable(R):
    k = R.randint(1, 3)
    rows = [
        (exp(x - y), exp(y) - exp(x), r'e^y = e^x + C', [r'e^{-y} = e^x + C', r'e^y = e^{-x} + C', r'y = e^x + C']),
        ((1 + y ** 2) / (1 + x ** 2), sp.atan(y) - sp.atan(x), r'\tan^{-1}y = \tan^{-1}x + C', [r'\tan^{-1}y = x + C', r'y = \tan^{-1}x + C', r'\log(1 + y^2) = \log(1 + x^2) + C']),
        (k * x * y, log(y) - k * x ** 2 / 2, r'\log|y| = %s + C' % tex(k * x ** 2 / 2), [r'y = %s + C' % tex(k * x ** 2 / 2), r'\log|y| = %s + C' % tex(k * x ** 2), r'\log|y| = %s + C' % tex(k * x)]),
        (x / y, y ** 2 - x ** 2, r'y^2 = x^2 + C', [r'y^2 = -x^2 + C', r'y = x + C', r'\log|y| = \log|x| + C']),
        (-x / y, y ** 2 + x ** 2, r'x^2 + y^2 = C', [r'y^2 - x^2 = C', r'y = -x + C', r'xy = C']),
        (y / x, log(y) - log(x), r'y = Cx', [r'y = x + C', r'y = \frac{C}{x}', r'y^2 = Cx']),
        (sp.sec(y) ** 2 * 0 + (1 + y) * 0 + exp(x) * (1 + y ** 2) * 0 + y * sp.cos(x), log(y) - sp.sin(x), r'\log|y| = \sin x + C', [r'\log|y| = -\sin x + C', r'y = \sin x + C', r'\log|y| = \cos x + C']),
    ]
    rhs, F, right, ws = pick(R, rows)
    return dict(q=r'The general solution of \(\frac{dy}{dx} = %s\) is' % tex(rhs), a=M(right), w=[M(s) for s in ws], check=implicit_ok(F, rhs),
                sol=r'Separate the variables and integrate both sides: \(%s\).' % right)

note(309, 'homogeneous', 'Homogeneous equations',
     r'\(\frac{dy}{dx} = F\left(\frac{y}{x}\right)\) is homogeneous (degree 0). Put \(y = vx\), so \(\frac{dy}{dx} = v + x\frac{dv}{dx}\); the equation becomes separable in \(v\) and \(x\).',
     [r'\(y = vx,\ \frac{dy}{dx} = v + x\frac{dv}{dx}\)', r'\(f(\lambda x, \lambda y) = \lambda^n f(x, y)\): homogeneous of degree \(n\)'],
     r'Writing \(\frac{dy}{dx} = \frac{dv}{dx}\) after putting \(y = vx\).', 'y = vx turns it separable.')

fixed('concept', 2, 'Cannot test for a homogeneous function', r'Replace \(x\) by \(\lambda x\) and \(y\) by \(\lambda y\); see if \(\lambda\) factors out completely.', [
    [r'Which of these is a homogeneous function of degree 0?', r'\(\frac{x^2 + y^2}{xy}\)', r'\(x^2 + y\)', r'\(\sin x + \cos y\)', r'\(x + y + 1\)', r'\(\frac{\lambda^2(x^2 + y^2)}{\lambda^2 xy}\): the \(\lambda\) cancels, degree 0.'],
    [r'To solve the homogeneous equation \(\frac{dy}{dx} = \frac{x + y}{x}\), substitute', r'\(y = vx\)', r'\(y = v + x\)', r'\(x = vy^2\)', r'\(y = e^v\)', r'For \(\frac{dy}{dx} = F\left(\frac{y}{x}\right)\) the standard substitution is \(y = vx\).'],
    [r'The function \(f(x, y) = x^3 + 2x^2y + y^3\) is homogeneous of degree', '3', '2', '1', '0', r'Every term has total degree 3, so \(f(\lambda x, \lambda y) = \lambda^3 f(x, y)\).'],
])

@mcq('calc', 3, 'Makes a slip after putting y = vx', r'Put \(y = vx\), separate \(v\) and \(x\), integrate, then put back \(v = \frac{y}{x}\).', n=6)
def homog(R):
    rows = [
        ((x + y) / x, y - x * log(x), r'y = x\log|x| + Cx', [r'y = \log|x| + C', r'y = x\log|x| + C', r'y = x^2 + Cx']),
        ((x ** 2 + y ** 2) / (2 * x * y), None, r'x^2 - y^2 = Cx', [r'x^2 + y^2 = Cx', r'y^2 = Cx', r'x^2 - y^2 = C']),
        ((y - x) / x, y + x * log(x), r'y = -x\log|x| + Cx', [r'y = x\log|x| + Cx', r'y = -\log|x| + C', r'y = Cx - x']),
        (y / x + sp.tan(y / x), None, r'\sin\frac{y}{x} = Cx', [r'\sin\frac{y}{x} = C', r'\tan\frac{y}{x} = Cx', r'\cos\frac{y}{x} = Cx']),
    ]
    rhs, F, right, ws = pick(R, rows)
    C = symbols('C', positive=True)
    if F is None:
        # check explicit families numerically: pick C and solve the relation for y on a branch
        if right.startswith('x^2'):
            Y = sqrt(x ** 2 - C * x)
        else:
            Y = x * sp.asin(C * x)
        chk = _num_zero((sp.diff(Y, x) - rhs.subs(y, Y)).subs(C, Q(1, 5)))
    else:
        chk = implicit_ok(F / x, rhs) if False else _num_zero((sp.diff(sp.solve(sp.Eq(F, C * x), y)[0], x) - rhs.subs(y, sp.solve(sp.Eq(F, C * x), y)[0])))
    return dict(q=r'The general solution of \(\frac{dy}{dx} = %s\) is' % tex(rhs), a=M(right), w=[M(s) for s in ws], check=chk,
                sol=r'Put \(y = vx\): \(v + x\frac{dv}{dx} = F(v)\). Separate, integrate and put \(v = \frac{y}{x}\) back: \(%s\).' % right)

note(309, 'linear', 'Linear differential equations',
     r'\(\frac{dy}{dx} + Py = Q\) (\(P, Q\) functions of \(x\)). Integrating factor \(\text{IF} = e^{\int P\,dx}\). Solution: \(y \cdot \text{IF} = \int Q \cdot \text{IF}\,dx + C\).',
     [r'\(\text{IF} = e^{\int P\,dx}\)', r'\(y\,(\text{IF}) = \int Q\,(\text{IF})\,dx + C\)', r'\(e^{\log f(x)} = f(x)\)'],
     r'Taking \(P\) with the wrong sign, or forgetting to bring the equation to the form \(\frac{dy}{dx} + Py = Q\) first.', 'IF: e to the integral of P.')

PS = [(1 / x, x), (2 / x, x ** 2), (-1 / x, 1 / x), (3 / x, x ** 3), (sp.tan(x), sp.sec(x)), (-sp.tan(x), cos(x)), (sp.cot(x), sin(x)), (Integer(2), exp(2 * x)), (2 * x, exp(x ** 2)), (Integer(-1), exp(-x))]

@mcq('calc', 2, 'Gets the sign of P wrong or forgets the exponential', r'\(\text{IF} = e^{\int P\,dx}\), and \(e^{\log f} = f\).', n=10)
def ifactor(R):
    P, IF = pick(R, PS)
    Qx = pick(R, [x, x ** 2, sin(x), exp(x), Integer(1)])
    chk = same(sp.simplify(exp(sp.integrate(P, x))), IF)
    ws = pick_wrong(R, IF, [1 / IF, sp.integrate(P, x), exp(-sp.integrate(P, x)) * 0 + IF * x if IF != x else x ** 2 * 3, P, exp(P)])
    return dict(q=r'The integrating factor of \(\frac{dy}{dx} + %s\,y = %s\) is' % (tex(P) if P != 1 else '', tex(Qx)), a=IF, w=ws, check=chk,
                sol=r'\(\int P\,dx = %s\), so \(\text{IF} = e^{%s} = %s\).' % (tex(sp.integrate(P, x)), tex(sp.integrate(P, x)), tex(IF)))

@mcq('calc', 4, 'Forgets to multiply Q by the integrating factor before integrating', r'Find the IF, then \(y\cdot\text{IF} = \int Q\cdot\text{IF}\,dx + C\).', n=10)
def linsol(R):
    k = pick(R, [1, 2, 3]); m = pick(R, [0, 1, 2])
    Cc = symbols('C')
    Yr = x ** (m + 1) / (m + k + 1) + Cc * x ** (-k)
    rhs_ok = _num_zero(sp.diff(Yr, x) + k / x * Yr - x ** m)
    w = [x ** (m + 1) / (m + 1) + Cc * x ** (-k), x ** (m + 1) / (m + k + 1) + Cc * x ** k, x ** (m + 2) / (m + k + 2) + Cc]
    for v in w:
        if _num_zero(sp.diff(v, x) + k / x * v - x ** m):
            raise Skip()
    return dict(q=r'The general solution of \(\frac{dy}{dx} + %s y = %s\) \((x > 0)\) is' % (tex(Q(k, 1) / x), tex(x ** m) if m else '1'), a=M(sp.Eq(y, Yr)), w=[M(sp.Eq(y, v)) for v in w], check=rhs_ok,
                sol=r'\(\text{IF} = x^{%d}\). \(y\,x^{%d} = \int x^{%d}\,dx = \frac{x^{%d}}{%d} + C\), so \(%s\).' % (k, k, m + k, m + k + 1, m + k + 1, tex(sp.Eq(y, Yr))))

@num('calc', 2, [r'Integrate, then use the given condition to find \(C\)', r'Put the condition in before integrating', r'Ignore the constant', r'Differentiate both sides'], 'Find the general solution, then fix C with the initial value.')
def particular(R):
    a, n, b, c = nz(R, -3, 4), pick(R, [1, 2, 3]), R.randint(-4, 5), R.randint(1, 3)
    Cc = symbols('C')
    Y = sp.integrate(a * x ** n, x) + Cc
    Cv = sp.solve(sp.Eq(Y.subs(x, 0), b), Cc)[0]
    v = Y.subs(Cc, Cv).subs(x, c)
    return dict(q=r'If \(\frac{dy}{dx} = %s\) and \(y = %d\) when \(x = 0\), find \(y\) when \(x = %d\).' % (tex(a * x ** n), b, c), ans=v,
                sol=r'\(y = %s + C\); \(y(0) = %d\) gives \(C = %d\). At \(x = %d\): \(y = %s\).' % (tex(sp.integrate(a * x ** n, x)), b, Cv, c, tex(v)))

ar(r'The degree of \(\left(\frac{dy}{dx}\right)^2 + y = x\) is 2.', r'The degree is the power of the highest order derivative when the equation is a polynomial in its derivatives.', 'a', 'The highest derivative is dy/dx and it appears squared; R is the definition that gives A.', leaf='order-degree')
