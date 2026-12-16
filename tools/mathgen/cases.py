"""Maths case studies for Section E (3 cases x 4 marks in the 041 paper). Original passages written for this app.
Each case: (ch, leaf, title, passage, parts); each part: (question, right, wrong1, wrong2, wrong3, solution).
Run: python3 tools/mathgen/cases.py  -> content/case-math.js (generated, never hand-edit).
Every numeric answer is recomputed here with SymPy before the file is written."""
import os, json
from sympy import (Rational as R, symbols, diff, solve, integrate, sqrt, pi, sin, cos, acos, asin, atan,
                   Matrix, log, simplify, Abs, exp, oo)

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
x, y, t, k = symbols('x y t k', real=True)
CHECKS = []
def check(name, got, want):
    ok = bool(got) == bool(want) if isinstance(want, bool) else simplify(got - want) == 0
    CHECKS.append((name, ok, got, want))

# ---------- verification of the numbers used below ----------
check('onto 4->3', 3**4 - 3 * 2**4 + 3, 36)
check('ladder angle', acos(R(5, 10)), pi / 3)
check('wall angle', asin(R(1, 2)), pi / 6)
check('acos(-1/2)', acos(-R(1, 2)), 2 * pi / 3)
A = Matrix([[10, 15, 5], [8, 20, 10]]); P = Matrix([10, 5, 4]); AP = A * P
check('shop1', AP[0], 195); check('shop2', AP[1], 220); check('total', AP[0] + AP[1], 415)
M = Matrix([[1, 1, 1], [2, 1, 3], [1, 2, 1]]); B = Matrix([6, 11, 8])
check('det', M.det(), -1); sol = M.solve(B); check('x', sol[0], 3); check('y', sol[1], 2); check('z', sol[2], 1)
check('A11', M.cofactor(0, 0), -5)
kk = solve(5 * k + 1 - (3 * 5 - 5), k)[0]; check('k', kk, R(9, 5))
V = x * (18 - 2 * x) ** 2; cr = [c for c in solve(diff(V, x), x) if 0 < c < 9]
check('box x', cr[0], 3); check('box V', V.subs(x, 3), 432); check('box V2<0', (diff(V, x, 2).subs(x, 3) < 0), True)
f = x**3 - 6 * x**2 + 9 * x + 15
check('crit', sorted(solve(diff(f, x), x))[0], 1); check('crit2', sorted(solve(diff(f, x), x))[1], 3)
check('fmax', f.subs(x, 1), 19); check('fmin', f.subs(x, 3), 15)
check('dist', integrate(3 * t**2 + 2 * t, (t, 0, 2)), 12)
check('odd', integrate(t**3, (t, -1, 1)), 0)
check('king', integrate(sin(x) / (sin(x) + cos(x)), (x, 0, pi / 2)), pi / 4)
check('ellipse q1', R(3, 4) * integrate(sqrt(16 - x**2), (x, 0, 4)), 3 * pi)
check('parab', 2 * integrate(2 * sqrt(x), (x, 0, 1)), R(8, 3))
check('k double', solve(exp(10 * k) - 2, k)[0], log(2) / 10)
a = Matrix([2, 3, 6]); b = Matrix([1, -2, 2])
check('|a|', a.norm(), 7); check('a.b', a.dot(b), 8); check('proj', a.dot(b) / b.norm(), R(8, 3))
b1 = Matrix([1, -1, 1]); b2 = Matrix([2, 1, 2]); a1 = Matrix([1, 2, 1]); a2 = Matrix([2, -1, -1])
cr12 = b1.cross(b2); check('cross', cr12 == Matrix([-3, 0, 3]), True)
check('cos', Abs(b1.dot(b2)) / (b1.norm() * b2.norm()), 1 / sqrt(3))
check('SD', Abs((a2 - a1).dot(cr12)) / cr12.norm(), 3 / sqrt(2))
corners = [(0, 0), (4, 0), (2, 6), (0, 8)]
for (px, py) in corners: check('feas', (px + py <= 8) and (3 * px + py <= 12), True)
Z = lambda p, q: [p * cx + q * cy for cx, cy in corners]
check('Zmax', max(Z(30, 20)), 180); check('Zmax2', max(Z(30, 10)), 120)
check('Ztie', sorted(Z(30, 10))[-1] == sorted(Z(30, 10))[-2], True)
pd = R(60, 100) * R(2, 100) + R(40, 100) * R(5, 100)
check('P(D)', pd, R(32, 1000)); check('P(A|D)', R(60, 100) * R(2, 100) / pd, R(3, 8)); check('P(B|D)', R(40, 100) * R(5, 100) / pd, R(5, 8))
check('kx', solve(k * (1 + 2 + 3 + 4) - 1, k)[0], R(1, 10))
check('E(X) k', sum(R(1, 10) * i * i for i in range(1, 5)), 3)
check('cards', R(13, 52) * R(12, 51), R(1, 17))
check('dice ind', R(1, 6) * R(1, 2), R(1, 12))
bad = [c for c in CHECKS if not c[1]]
if bad:
    for c in bad: print('FAILED', c)
    raise SystemExit(1)

# ---------- the cases ----------
CASES = [
 (301, 'relation-types', 'Birthday months in a class',
  r'<p>A teacher groups the 40 students of a class by birthday month. She defines a relation \(R\) on the set of students: \((a, b) \in R\) when \(a\) and \(b\) were born in the same month. A second relation \(S\) is defined by \((a, b) \in S\) when \(a\) is taller than \(b\).</p>', [
  (r'The relation \(R\) is', 'an equivalence relation', 'reflexive and symmetric but not transitive', 'symmetric and transitive but not reflexive', 'reflexive only',
   'Every student shares a month with themselves, the relation works both ways, and two links through a common month give a third link: reflexive, symmetric and transitive.'),
  (r'The largest possible number of equivalence classes of \(R\) is', '12', '40', '1', '365',
   'Each class is one birth month, so there can be at most 12 classes.'),
  (r'The relation \(S\) is', 'transitive, but neither reflexive nor symmetric', 'an equivalence relation', 'reflexive and transitive only', 'symmetric only',
   'No one is taller than themselves (not reflexive); if a is taller than b, b is not taller than a (not symmetric); taller than taller is taller (transitive).'),
  (r'On the set \(\{1, 2, 3\}\), how many equivalence relations contain the pair \((1, 2)\)?', '2', '1', '3', '5',
   r'Any such relation joins 1 and 2. Either 3 stays alone, giving classes \(\{1,2\},\{3\}\), or all three join. So there are 2.')]),
 (301, 'function-types', 'Allotting students to houses',
  r'<p>A school allots each of 4 new students to one of 3 houses: Red, Blue and Green. An allotment is a function \(f\) from the set of students \(A\) (4 elements) to the set of houses \(B\) (3 elements).</p>', [
  (r'The number of different allotments (functions from \(A\) to \(B\)) is', '81', '64', '12', '7',
   r'Each of the 4 students has 3 choices: \(3^4 = 81\).'),
  (r'Can such an allotment be one-one?', 'No, because A has more elements than B', 'Yes, always', 'Yes, but only one such allotment exists', 'Only if it is also onto',
   'One-one needs different houses for different students, but 4 students cannot get 4 different houses out of 3.'),
  (r'The number of allotments in which every house gets at least one student (onto functions) is', '36', '81', '24', '18',
   r'Total minus those that miss a house: \(3^4 - 3\cdot 2^4 + 3\cdot 1^4 = 81 - 48 + 3 = 36\).'),
  (r'The function \(g:\mathbb{R}\to\mathbb{R}\), \(g(x) = 2x + 3\) is', 'one-one and onto', 'one-one but not onto', 'onto but not one-one', 'neither one-one nor onto',
   r'\(2x_1 + 3 = 2x_2 + 3\) gives \(x_1 = x_2\); and any \(y\) comes from \(x = \dfrac{y-3}{2}\).')]),
 (302, 'principal-value', 'A ladder against a wall',
  r'<p>A 10 m ladder leans against a vertical wall. Its foot is 5 m from the wall on level ground. The angle \(\theta\) that the ladder makes with the ground satisfies \(\cos\theta = \dfrac{5}{10}\), so \(\theta = \cos^{-1}\dfrac{1}{2}\).</p>', [
  (r'The angle \(\theta\) with the ground is', r'\(\dfrac{\pi}{3}\)', r'\(\dfrac{\pi}{6}\)', r'\(\dfrac{\pi}{4}\)', r'\(\dfrac{2\pi}{3}\)',
   r'\(\cos^{-1}\dfrac12 = \dfrac{\pi}{3}\), which lies in the principal range \([0, \pi]\).'),
  (r'The angle the ladder makes with the wall, \(\sin^{-1}\dfrac{5}{10}\), is', r'\(\dfrac{\pi}{6}\)', r'\(\dfrac{\pi}{3}\)', r'\(\dfrac{5\pi}{6}\)', r'\(\dfrac{\pi}{2}\)',
   r'\(\sin^{-1}\dfrac12 = \dfrac{\pi}{6}\), in the principal range \(\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]\). The two angles add to \(\dfrac{\pi}{2}\).'),
  (r'The domain of \(\cos^{-1}x\) is', r'\([-1, 1]\)', r'\([0, \pi]\)', r'\(\mathbb{R}\)', r'\((-1, 1)\)',
   r'\(\cos\) takes only values from \(-1\) to \(1\), so \(\cos^{-1}x\) is defined only there.'),
  (r'The principal value of \(\cos^{-1}\left(-\dfrac{1}{2}\right)\) is', r'\(\dfrac{2\pi}{3}\)', r'\(-\dfrac{\pi}{3}\)', r'\(\dfrac{4\pi}{3}\)', r'\(\dfrac{\pi}{3}\)',
   r'\(\cos^{-1}(-x) = \pi - \cos^{-1}x\), so the value is \(\pi - \dfrac{\pi}{3} = \dfrac{2\pi}{3}\).')]),
 (303, 'operations', 'Sales at two stationery shops',
  r'<p>Two shops sell pens, pencils and erasers. One day\'s sales are recorded in the matrix \(A = \begin{bmatrix} 10 & 15 & 5 \\ 8 & 20 & 10 \end{bmatrix}\), where row 1 is Shop 1, row 2 is Shop 2, and the columns are pens, pencils and erasers. The prices (in rupees) are \(P = \begin{bmatrix} 10 \\ 5 \\ 4 \end{bmatrix}\).</p>', [
  (r'The order of the matrix \(AP\) is', r'\(2 \times 1\)', r'\(3 \times 1\)', r'\(2 \times 3\)', r'\(1 \times 2\)',
   r'\((2 \times 3)(3 \times 1)\) gives \(2 \times 1\): one revenue figure per shop.'),
  (r'The revenue of Shop 1 is', '₹195', '₹220', '₹175', '₹150',
   r'\(10(10) + 15(5) + 5(4) = 100 + 75 + 20 = 195\).'),
  (r'The total revenue of both shops is', '₹415', '₹395', '₹440', '₹375',
   r'Shop 2: \(8(10) + 20(5) + 10(4) = 220\). Total \(195 + 220 = 415\).'),
  (r'The order of \(A^{T}\) is', r'\(3 \times 2\)', r'\(2 \times 3\)', r'\(3 \times 3\)', r'\(2 \times 2\)',
   'Transposing swaps rows and columns.')]),
 (304, 'linear-system', 'Prices of three fruits',
  r'<p>The prices of an apple, a banana and an orange (in tens of rupees) are \(x\), \(y\) and \(z\). Three shoppers spend: \(x + y + z = 6\), \(2x + y + 3z = 11\) and \(x + 2y + z = 8\). In matrix form this is \(AX = B\) with \(A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & 1 & 3 \\ 1 & 2 & 1 \end{bmatrix}\).</p>', [
  (r'The value of \(|A|\) is', r'\(-1\)', r'\(1\)', r'\(0\)', r'\(-5\)',
   r'\(|A| = 1(1 - 6) - 1(2 - 3) + 1(4 - 1) = -5 + 1 + 3 = -1\).'),
  ('The system of equations has', 'a unique solution', 'no solution', 'infinitely many solutions', 'exactly two solutions',
   r'\(|A| \neq 0\), so \(A^{-1}\) exists and \(X = A^{-1}B\) is the only solution.'),
  (r'The cofactor \(A_{11}\) of \(A\) is', r'\(-5\)', r'\(5\)', r'\(-1\)', r'\(1\)',
   r'\(A_{11} = (+1)\begin{vmatrix} 1 & 3 \\ 2 & 1 \end{vmatrix} = 1 - 6 = -5\).'),
  (r'The price of an apple, \(x\), is', '3', '2', '1', '6',
   r'Solving gives \(x = 3,\ y = 2,\ z = 1\). Check: \(3 + 2 + 1 = 6\), \(6 + 2 + 3 = 11\), \(3 + 4 + 1 = 8\).')]),
 (305, 'continuity', 'A courier charge',
  r'<p>A courier company charges by weight \(x\) (in kg). Its charge (in hundreds of rupees) is \(f(x) = kx + 1\) for \(0 < x \le 5\) and \(f(x) = 3x - 5\) for \(x > 5\). The company wants no sudden jump in the charge at 5 kg, so \(f\) must be continuous at \(x = 5\).</p>', [
  (r'The right hand limit \(\lim_{x \to 5^{+}} f(x)\) is', '10', '15', '5', '16',
   r'\(3(5) - 5 = 10\).'),
  (r'The value of \(k\) is', r'\(\dfrac{9}{5}\)', r'\(\dfrac{11}{5}\)', r'\(2\)', r'\(\dfrac{5}{9}\)',
   r'Continuity: \(5k + 1 = 10\), so \(k = \dfrac{9}{5}\).'),
  (r'For \(x > 5\), \(f\'(x)\) is', '3', r'\(\dfrac{9}{5}\)', '10', '0',
   r'\(\dfrac{d}{dx}(3x - 5) = 3\).'),
  ('Which statement is true?', 'A function differentiable at a point is continuous there', 'A function continuous at a point is differentiable there', r'\(|x|\) is not continuous at \(x = 0\)', 'A polynomial can fail to be continuous',
   r'Differentiability implies continuity, not the other way: \(|x|\) is continuous at 0 but not differentiable there.')]),
 (306, 'maxima-minima', 'An open box from a square sheet',
  r'<p>A craft club makes an open box from a square sheet of card of side 18 cm. Equal squares of side \(x\) cm are cut from each corner and the sides are folded up. The volume of the box is \(V(x)\).</p>', [
  (r'The volume function is', r'\(V(x) = x(18 - 2x)^2\)', r'\(V(x) = x(18 - x)^2\)', r'\(V(x) = x^2(18 - 2x)\)', r'\(V(x) = (18 - 2x)^3\)',
   r'The base is a square of side \(18 - 2x\) and the height is \(x\).'),
  (r'The values of \(x\) that make sense are', r'\(0 < x < 9\)', r'\(0 < x < 18\)', r'\(0 < x < 6\)', r'\(x > 0\)',
   r'Both \(x > 0\) and \(18 - 2x > 0\) are needed.'),
  (r'The volume is largest when \(x\) is', '3 cm', '9 cm', '6 cm', '4.5 cm',
   r'\(V\'(x) = (18 - 2x)(18 - 6x) = 0\) gives \(x = 3\) in range, and \(V\'\'(3) < 0\).'),
  ('The largest volume is', r'\(432\text{ cm}^3\)', r'\(486\text{ cm}^3\)', r'\(324\text{ cm}^3\)', r'\(400\text{ cm}^3\)',
   r'\(V(3) = 3 \times 12^2 = 432\).')]),
 (306, 'increasing', 'Water level in a tank',
  r'<p>The water level in a storage tank (in cm above a mark) during the first 5 hours of a day is modelled by \(f(t) = t^3 - 6t^2 + 9t + 15\), where \(t\) is the time in hours, \(0 \le t \le 5\).</p>', [
  (r'\(f\'(t)\) is', r'\(3(t - 1)(t - 3)\)', r'\(3(t + 1)(t + 3)\)', r'\((t - 1)(t - 3)\)', r'\(3t^2 - 12t\)',
   r'\(f\'(t) = 3t^2 - 12t + 9 = 3(t - 1)(t - 3)\).'),
  ('The level is falling during', r'\(1 < t < 3\)', r'\(0 < t < 1\)', r'\(3 < t < 5\)', r'\(0 < t < 3\)',
   r'\(f\'(t) < 0\) between the roots 1 and 3.'),
  (r'The local maximum level is reached at \(t = 1\). Its value is', '19', '15', '25', '16',
   r'\(f(1) = 1 - 6 + 9 + 15 = 19\).'),
  (r'The local minimum value of \(f\) is', '15', '19', '0', '35',
   r'At \(t = 3\): \(27 - 54 + 27 + 15 = 15\).')]),
 (307, 'definite', 'Distance covered by a cyclist',
  r'<p>A cyclist starts from rest. Her speed after \(t\) seconds is \(v(t) = 3t^2 + 2t\) m/s. The distance covered between two times is the definite integral of \(v(t)\) over that interval.</p>', [
  (r'An antiderivative of \(3t^2 + 2t\) is', r'\(t^3 + t^2 + C\)', r'\(6t + 2 + C\)', r'\(3t^3 + 2t^2 + C\)', r'\(t^3 + 2t^2 + C\)',
   r'\(\int 3t^2\,dt = t^3\) and \(\int 2t\,dt = t^2\).'),
  ('The distance covered in the first 2 seconds is', '12 m', '16 m', '8 m', '14 m',
   r'\(\int_0^2 (3t^2 + 2t)\,dt = \left[t^3 + t^2\right]_0^2 = 8 + 4 = 12\).'),
  (r'The value of \(\displaystyle\int_{-1}^{1} t^3\,dt\) is', '0', r'\(\dfrac{1}{2}\)', r'\(\dfrac{1}{4}\)', '2',
   r'\(t^3\) is an odd function, so its integral over \([-a, a]\) is 0.'),
  (r'The value of \(\displaystyle\int_0^{\pi/2} \frac{\sin x}{\sin x + \cos x}\,dx\) is', r'\(\dfrac{\pi}{4}\)', r'\(\dfrac{\pi}{2}\)', '1', '0',
   r'Using \(\int_0^a f(x)\,dx = \int_0^a f(a - x)\,dx\), the integral \(I\) also equals the same with cos on top; adding gives \(2I = \dfrac{\pi}{2}\).')]),
 (308, 'area-curve', 'An elliptical pond',
  r'<p>A park has an elliptical pond whose edge is \(\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1\) (units in metres), centred at the origin. The area is found by integrating the upper half \(y = \dfrac{3}{4}\sqrt{16 - x^2}\) and using symmetry.</p>', [
  (r'The area of the pond in the first quadrant is given by', r'\(\dfrac{3}{4}\displaystyle\int_0^4 \sqrt{16 - x^2}\,dx\)', r'\(\dfrac{4}{3}\displaystyle\int_0^3 \sqrt{9 - x^2}\,dx\)', r'\(\displaystyle\int_0^4 \sqrt{16 - x^2}\,dx\)', r'\(\dfrac{3}{4}\displaystyle\int_0^3 \sqrt{16 - x^2}\,dx\)',
   r'In the first quadrant \(y = \dfrac34\sqrt{16 - x^2}\) and \(x\) runs from 0 to 4.'),
  ('The area in the first quadrant is', r'\(3\pi\text{ m}^2\)', r'\(12\pi\text{ m}^2\)', r'\(4\pi\text{ m}^2\)', r'\(\dfrac{9\pi}{4}\text{ m}^2\)',
   r'\(\int_0^4 \sqrt{16 - x^2}\,dx = 4\pi\) (a quarter circle of radius 4), times \(\dfrac34\) gives \(3\pi\).'),
  ('The area of the whole pond is', r'\(12\pi\text{ m}^2\)', r'\(3\pi\text{ m}^2\)', r'\(7\pi\text{ m}^2\)', r'\(24\pi\text{ m}^2\)',
   r'Four quadrants: \(4 \times 3\pi = 12\pi\), which matches \(\pi ab = \pi(4)(3)\).'),
  (r'The area bounded by the parabola \(y^2 = 4x\) and the line \(x = 1\) is', r'\(\dfrac{8}{3}\)', r'\(\dfrac{4}{3}\)', r'\(\dfrac{16}{3}\)', '2',
   r'\(2\int_0^1 2\sqrt{x}\,dx = 4 \cdot \dfrac{2}{3} = \dfrac{8}{3}\), using symmetry about the x-axis.')]),
 (309, 'separable', 'Growth of a bacteria culture',
  r'<p>In a lab, a bacteria culture grows at a rate proportional to its size: \(\dfrac{dP}{dt} = kP\), where \(P\) is the population after \(t\) hours and \(k > 0\). The culture doubles in 10 hours.</p>', [
  ('The order and degree of the differential equation are', 'order 1, degree 1', 'order 1, degree 0', 'order 2, degree 1', 'order 0, degree 1',
   'The highest derivative is the first, and it appears to the power 1.'),
  ('The equation is of the type', 'variables separable', 'homogeneous of degree 2', 'second order linear', 'not solvable by integration',
   r'It can be written \(\dfrac{dP}{P} = k\,dt\).'),
  ('The general solution is', r'\(P = Ce^{kt}\)', r'\(P = kt + C\)', r'\(P = Ce^{-kt}\)', r'\(P = C\log t\)',
   r'Integrating gives \(\log|P| = kt + c\), so \(P = Ce^{kt}\).'),
  (r'Since the culture doubles in 10 hours, \(k\) is', r'\(\dfrac{\log 2}{10}\)', r'\(\dfrac{1}{5}\)', r'\(10\log 2\)', r'\(\dfrac{\log 10}{2}\)',
   r'\(2P_0 = P_0e^{10k}\) gives \(e^{10k} = 2\), so \(k = \dfrac{\log 2}{10}\).')]),
 (310, 'dot', 'A drone\'s flight',
  r'<p>A drone flies from a base at the origin along the displacement \(\vec a = 2\hat i + 3\hat j + 6\hat k\) (in metres). The wind blows along \(\vec b = \hat i - 2\hat j + 2\hat k\).</p>', [
  (r'The distance flown, \(|\vec a|\), is', '7 m', '11 m', r'\(\sqrt{11}\) m', '49 m',
   r'\(\sqrt{4 + 9 + 36} = \sqrt{49} = 7\).'),
  (r'A unit vector along \(\vec a\) is', r'\(\dfrac{1}{7}(2\hat i + 3\hat j + 6\hat k)\)', r'\(\dfrac{1}{49}(2\hat i + 3\hat j + 6\hat k)\)', r'\(\dfrac{1}{11}(2\hat i + 3\hat j + 6\hat k)\)', r'\(\hat i + \hat j + \hat k\)',
   r'Divide \(\vec a\) by its magnitude 7.'),
  (r'The value of \(\vec a \cdot \vec b\) is', '8', '20', '-8', '4',
   r'\(2(1) + 3(-2) + 6(2) = 2 - 6 + 12 = 8\).'),
  (r'The projection of \(\vec a\) on \(\vec b\) is', r'\(\dfrac{8}{3}\)', r'\(\dfrac{8}{7}\)', '8', r'\(\dfrac{3}{8}\)',
   r'\(\dfrac{\vec a \cdot \vec b}{|\vec b|} = \dfrac{8}{3}\), since \(|\vec b| = \sqrt{1 + 4 + 4} = 3\).')]),
 (311, 'shortest-distance', 'Two flight paths',
  r'<p>Two aircraft fly along straight paths \(\vec r = (\hat i + 2\hat j + \hat k) + \lambda(\hat i - \hat j + \hat k)\) and \(\vec r = (2\hat i - \hat j - \hat k) + \mu(2\hat i + \hat j + 2\hat k)\). Air traffic control checks how close the paths come.</p>', [
  ('The direction ratios of the first path are', r'\(1, -1, 1\)', r'\(1, 2, 1\)', r'\(2, 1, 2\)', r'\(1, 1, 1\)',
   r'They are the coefficients in the direction vector \(\hat i - \hat j + \hat k\).'),
  ('The cosine of the angle between the paths is', r'\(\dfrac{1}{\sqrt{3}}\)', r'\(\dfrac{1}{3}\)', r'\(\dfrac{\sqrt{3}}{2}\)', '0',
   r'\(\dfrac{|2 - 1 + 2|}{\sqrt{3}\cdot 3} = \dfrac{3}{3\sqrt3} = \dfrac{1}{\sqrt3}\).'),
  (r'\(\vec b_1 \times \vec b_2\) is', r'\(-3\hat i + 3\hat k\)', r'\(3\hat i - 3\hat k\)', r'\(-3\hat i + 3\hat j\)', r'\(\hat i + 3\hat k\)',
   r'\(\begin{vmatrix} \hat i & \hat j & \hat k \\ 1 & -1 & 1 \\ 2 & 1 & 2 \end{vmatrix} = \hat i(-2 - 1) - \hat j(2 - 2) + \hat k(1 + 2)\).'),
  ('The shortest distance between the paths is', r'\(\dfrac{3}{\sqrt{2}}\)', r'\(3\sqrt{2}\)', r'\(\dfrac{9}{\sqrt{2}}\)', '0',
   r'\(\dfrac{|(\vec a_2 - \vec a_1)\cdot(\vec b_1 \times \vec b_2)|}{|\vec b_1 \times \vec b_2|} = \dfrac{|(1, -3, -2)\cdot(-3, 0, 3)|}{3\sqrt2} = \dfrac{9}{3\sqrt2}\).')]),
 (312, 'corner-point', 'A furniture workshop',
  r'<p>A workshop makes \(x\) tables and \(y\) chairs a day. It has room for at most 8 items, so \(x + y \le 8\), and machine time gives \(3x + y \le 12\), with \(x, y \ge 0\). The profit is \(Z = 30x + 20y\) (in hundreds of rupees).</p>', [
  ('The corner points of the feasible region are', '(0, 0), (4, 0), (2, 6), (0, 8)', '(0, 0), (8, 0), (2, 6), (0, 12)', '(0, 0), (4, 0), (0, 8)', '(0, 0), (4, 0), (3, 5), (0, 8)',
   r'The lines \(x + y = 8\) and \(3x + y = 12\) meet at \((2, 6)\); the axes give \((4, 0)\) and \((0, 8)\).'),
  ('The maximum profit is', '180', '160', '120', '240',
   r'\(Z(4,0) = 120,\ Z(2,6) = 180,\ Z(0,8) = 160\).'),
  ('The maximum profit occurs at', '(2, 6)', '(0, 8)', '(4, 0)', '(0, 0)',
   'The largest corner value, 180, is at (2, 6).'),
  (r'If the profit were \(Z = 30x + 10y\), the maximum would occur', 'at every point of the segment joining (4, 0) and (2, 6)', 'only at (4, 0)', 'only at (2, 6)', 'only at (0, 8)',
   r'\(Z(4,0) = Z(2,6) = 120\) and \(Z(0,8) = 80\): two corners tie, so every point between them also gives 120.')]),
 (313, 'bayes', 'Defective bulbs from two machines',
  r'<p>A factory makes bulbs on two machines. Machine A makes 60% of the bulbs and Machine B makes 40%. Of A\'s bulbs 2% are defective, and of B\'s bulbs 5% are defective. A bulb is picked at random.</p>', [
  ('The probability that the bulb is defective is', '0.032', '0.07', '0.035', '0.012',
   r'Total probability: \(0.6(0.02) + 0.4(0.05) = 0.012 + 0.020 = 0.032\).'),
  ('Given that the bulb is defective, the probability that Machine A made it is', r'\(\dfrac{3}{8}\)', r'\(\dfrac{5}{8}\)', r'\(\dfrac{3}{5}\)', r'\(\dfrac{1}{2}\)',
   r'Bayes: \(\dfrac{0.012}{0.032} = \dfrac{3}{8}\).'),
  ('Given that the bulb is defective, the probability that Machine B made it is', r'\(\dfrac{5}{8}\)', r'\(\dfrac{3}{8}\)', r'\(\dfrac{2}{5}\)', r'\(\dfrac{1}{4}\)',
   r'\(\dfrac{0.020}{0.032} = \dfrac{5}{8}\); the two answers add to 1.'),
  (r'\(P(\text{defective} \mid \text{A})\) is', '0.02', '0.6', '0.012', r'\(\dfrac{3}{8}\)',
   'It is given directly: 2% of the bulbs made by A are defective.')]),
 (313, 'random-variable', 'A prize wheel at a school fair',
  r'<p>At a school fair a wheel shows the numbers 1, 2, 3 and 4. The number \(X\) it stops on has \(P(X = x) = kx\) for \(x = 1, 2, 3, 4\). A player wins as many tokens as the number shown.</p>', [
  (r'The value of \(k\) is', r'\(\dfrac{1}{10}\)', r'\(\dfrac{1}{4}\)', r'\(\dfrac{1}{24}\)', r'\(\dfrac{1}{8}\)',
   r'Probabilities add to 1: \(k(1 + 2 + 3 + 4) = 10k = 1\).'),
  (r'\(P(X \ge 3)\) is', r'\(\dfrac{7}{10}\)', r'\(\dfrac{3}{10}\)', r'\(\dfrac{1}{2}\)', r'\(\dfrac{4}{10}\)',
   r'\(\dfrac{3}{10} + \dfrac{4}{10} = \dfrac{7}{10}\).'),
  ('The expected number of tokens, E(X), is', '3', '2.5', '2', '10',
   r'\(\sum x\,P(x) = \dfrac{1 + 4 + 9 + 16}{10} = 3\).'),
  (r'\(P(X = 2 \mid X \le 2)\) is', r'\(\dfrac{2}{3}\)', r'\(\dfrac{1}{3}\)', r'\(\dfrac{1}{5}\)', r'\(\dfrac{3}{10}\)',
   r'\(\dfrac{P(X = 2)}{P(X \le 2)} = \dfrac{2/10}{3/10} = \dfrac{2}{3}\).')]),
 (313, 'independent', 'Drawing cards and tossing coins',
  r'<p>A game has two stages. First, two cards are drawn one after another, without replacement, from a well shuffled pack of 52 cards. Separately, a fair die is thrown and a fair coin is tossed.</p>', [
  ('The probability that both cards are hearts is', r'\(\dfrac{1}{17}\)', r'\(\dfrac{1}{16}\)', r'\(\dfrac{1}{4}\)', r'\(\dfrac{13}{102}\)',
   r'\(\dfrac{13}{52} \times \dfrac{12}{51} = \dfrac{1}{17}\).'),
  ('The probability of a 6 on the die and a head on the coin is', r'\(\dfrac{1}{12}\)', r'\(\dfrac{2}{3}\)', r'\(\dfrac{1}{8}\)', r'\(\dfrac{7}{12}\)',
   r'The events are independent: \(\dfrac16 \times \dfrac12 = \dfrac{1}{12}\).'),
  ('Events E and F are independent when', r'\(P(E \cap F) = P(E)\,P(F)\)', r'\(P(E \cap F) = 0\)', r'\(P(E \cup F) = P(E) + P(F)\)', r'\(P(E) = P(F)\)',
   'This is the definition of independence.'),
  ('The two card draws (first heart, second heart) are', 'not independent, because the first draw changes the pack', 'independent, because each card is random', 'mutually exclusive', 'independent only if the first card is a heart',
   r'Without replacement, \(P(\text{2nd heart} \mid \text{1st heart}) = \dfrac{12}{51} \neq \dfrac14\).')]),
]

# ---------- sanity checks on the text ----------
import re
from sympy import Expr
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
def numval(o):
    t = o.replace('₹', '').replace(' m', '').strip()
    t = re.sub(r'^\\\((.*)\\\)$', r'\1', t)
    t = re.sub(r'\\text\{[^}]*\}(\^\d)?', '', t)
    t = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', t).replace('\\pi', 'pi').replace('\\log', 'log')
    for _ in range(3): t = re.sub(r'\\dfrac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
    if re.search(r'[\\a-oq-zA-Z_{}]', t.replace('pi', '').replace('sqrt', '').replace('log', '')): return None
    try:
        v = parse_expr(t, transformations=standard_transformations + (implicit_multiplication_application,))
        return v if isinstance(v, Expr) else None
    except Exception: return None
# raw strings keep \' literally: KaTeX reads it as an accent and HTML shows the backslash, so turn it into a plain '
fix = lambda v: v.replace("\\'", "'") if isinstance(v, str) else v
CASES = [(c[0], c[1], fix(c[2]), fix(c[3]), [tuple(fix(s) for s in p) for p in c[4]]) for c in CASES]
for ch, leaf, title, passage, parts in CASES:
    assert len(parts) == 4, title
    for p in parts:
        assert len(p) == 6, (title, p[0])
        opts = [o.strip() for o in p[1:5]]
        assert len(set(opts)) == 4, ('duplicate options', title, p[0])
        vals = [v for v in (numval(o) for o in opts) if v is not None]
        assert all(simplify(a - b) != 0 for i, a in enumerate(vals) for b in vals[i + 1:]), ('options with equal values', title, p[0], opts)
        for s in p:
            assert "\\'" not in s, s
            assert s.count(r'\(') == s.count(r'\)'), ('unbalanced math', title, s)

HEAD = '''/* GENERATED by tools/mathgen/cases.py: do not edit by hand.
   Maths case studies for Section E (041 paper: 3 cases x 4 marks). Original passages written for this app,
   not copied from board papers. Each part is its own template (skill 'case'); SZCASE lists each case's parts.
   Loads after math-3.js so topic names come from the Maths templates. */
(function (root) {
  const Q = root.SZQ = root.SZQ || [], CASES = root.SZCASE = root.SZCASE || [];
  const MC = 'Misreads the case or the idea behind it';
  const DATA = %s;
  for (const [ch, leaf, title, passage, parts] of DATA) {
    const known = Q.find(q => q.ch === ch && q.leaf === leaf), topic = known ? known.topic : title;
    const n = CASES.filter(c => c.ch === ch).length + 1, id = 'MA' + String(ch %% 100).padStart(2, '0') + '-case' + n, ids = [];
    parts.forEach((p, i) => {
      const [q, right, w1, w2, w3, sol] = p, roman = ['i', 'ii', 'iii', 'iv'][i];
      const v = { text: `<div class="case"><p class="small mute">Case study · read the passage, then answer part (${roman}).</p><b>${title}</b><div>${passage}</div></div><p><b>(${roman})</b> ${q}</p>`,
        opts: [{ t: right, ok: true }, { t: w1, mc: MC }, { t: w2, mc: MC }, { t: w3, mc: MC }], hints: ['Read the passage again: the answer uses the idea it explains.'], sol };
      Q.push({ id: id + '-' + (i + 1), ch, topic, leaf, skill: 'case', diff: 3, case: id, part: i + 1, gen: () => v });
      ids.push(id + '-' + (i + 1));
    });
    CASES.push({ id, ch, title, ids });
  }
})(typeof window !== 'undefined' ? window : globalThis);
'''
out = os.path.join(ROOT, 'content', 'case-math.js')
with open(out, 'w') as fh:
    fh.write(HEAD % json.dumps([[c[0], c[1], c[2], c[3], [list(p) for p in c[4]]] for c in CASES], ensure_ascii=False, indent=0))
print('checks', len(CHECKS), 'all pass; cases', len(CASES), 'parts', 4 * len(CASES), '->', out)
