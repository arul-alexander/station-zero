from lib import Paper
P = Paper(2026, '65/2/3')
q, same = P.q, P.same
# Set 3 of series 2: repeated questions point at the set-1 or set-2 item; only changed questions are written below.

q(1, 311, 'direction', 1, r'Find the direction cosines of the line \(\dfrac{1-x}0=y=z\).',
  ['1, 1, 1', r'\(0,-\dfrac1{\sqrt2},-\dfrac1{\sqrt2}\)', '1, 0, 0', '0, −1, −1'], 'B',
  model=r'Write it as \(\dfrac{x-1}0=\dfrac y{-1}=\dfrac z{-1}\): direction ratios \(0,-1,-1\). Dividing by \(\sqrt2\) gives \(0,-\dfrac1{\sqrt2},-\dfrac1{\sqrt2}\).')
q(5, 301, 'relation-types', 1, r'On \(A=\{1,2,3\}\), the relation \(R=\{(1,3),(3,3),(1,1),(2,2),(3,1)\}\) is',
  ['only reflexive and symmetric', 'reflexive only', 'only reflexive and transitive', 'reflexive, symmetric and transitive'], 'D',
  model=r'All of \((1,1),(2,2),(3,3)\) are in \(R\); \((1,3)\) and \((3,1)\) are both in; every chain such as \((1,3),(3,1)\) ends at a pair already in \(R\). So \(R\) is an equivalence relation.')
q(8, 303, 'equality', 1, r"\(A=\begin{bmatrix}\tan x&\cot x\\-\cot x&\tan x\end{bmatrix}\) and \(A+A'=2I\). Find \(x\in\left[0,\dfrac\pi2\right]\).",
  ['0', r'\(\dfrac\pi3\)', r'\(\dfrac\pi4\)', r'\(\dfrac\pi2\)'], 'C',
  model=r"\(A+A'=\begin{bmatrix}2\tan x&0\\0&2\tan x\end{bmatrix}=2I\), so \(\tan x=1\) and \(x=\dfrac\pi4\).")
q(11, 305, 'implicit', 1, r'If \(x+y=xy\), find \(\dfrac{dy}{dx}\).',
  [r'\(\dfrac y{x-1}\)', r'\(\dfrac1{x-1}\)', r'\(\dfrac{y-1}{x-1}\)', r'\(\dfrac{1-y}{x-1}\)'], 'D',
  model=r'\(1+\dfrac{dy}{dx}=y+x\dfrac{dy}{dx}\), so \((1-x)\dfrac{dy}{dx}=y-1\) and \(\dfrac{dy}{dx}=\dfrac{1-y}{x-1}\).')
q(12, 307, 'substitution', 1, r'\(\displaystyle\int\frac{dx}{\sec x+\tan x}=\)',
  [r'\(\log|\sec x+\tan x|+C\)', r'\(\log|\sec x-\tan x|+C\)', r'\(\log|1+\cos x|+C\)', r'\(\log|1+\sin x|+C\)'], 'D',
  model=r'\(\dfrac1{\sec x+\tan x}=\dfrac{\cos x}{1+\sin x}\), and the numerator is the derivative of the denominator: \(\log|1+\sin x|+C\).')
q(15, 309, 'separable', 1, r'The general solution of \(x^2\,dy+y^2\,dx=0\) is',
  [r'\(x^3+y^3=k\)', r'\(\dfrac1y-\dfrac1x=k\)', r'\(\dfrac1y+\dfrac1x=k\)', r'\(\log y^2+\log x^2=k\)'], 'C',
  model=r'\(\dfrac{dy}{y^2}=-\dfrac{dx}{x^2}\) gives \(-\dfrac1y=\dfrac1x+c\), i.e. \(\dfrac1x+\dfrac1y=k\).')

q(21, 311, 'line', 2, r'On the line \(x=\dfrac{y-1}2=\dfrac{z-2}3\), find the point whose \(y\)-coordinate is 3 times its \(x\)-coordinate.',
  scheme=[(r'General point \((\lambda,\,1+2\lambda,\,2+3\lambda)\)', 1), (r'\(1+2\lambda=3\lambda\Rightarrow\lambda=1\): point \((1,3,5)\)', 1)],
  model=r'Setting \(y=3x\) gives \(1+2\lambda=3\lambda\), so \(\lambda=1\) and the point is \((1,3,5)\).')
q(23, 305, 'parametric', 2, r'\(x=e^{\sin^{-1}t}\) and \(y=e^{\cos^{-1}t}\). Find \(\dfrac{dy}{dx}\) at \(t=\dfrac1{\sqrt2}\).',
  scheme=[(r'\(\dfrac{dx}{dt}=\dfrac{e^{\sin^{-1}t}}{\sqrt{1-t^2}}\), \(\dfrac{dy}{dt}=-\dfrac{e^{\cos^{-1}t}}{\sqrt{1-t^2}}\), so \(\dfrac{dy}{dx}=-\dfrac yx\)', 1), (r'At \(t=\dfrac1{\sqrt2}\), \(\sin^{-1}t=\cos^{-1}t=\dfrac\pi4\), so \(x=y\) and \(\dfrac{dy}{dx}=-1\)', 1)],
  model=r'\(\dfrac{dy}{dx}=-\dfrac{e^{\cos^{-1}t}}{e^{\sin^{-1}t}}\). At \(t=\dfrac1{\sqrt2}\) both exponents are \(\dfrac\pi4\), so the value is \(-1\).')

q(27, 307, 'special', 3, r'Find \(\displaystyle\int\frac{3x-1}{\sqrt{x^2-4x}}\,dx\).',
  scheme=[(r'\(3x-1=\dfrac32(2x-4)+5\)', 1), (r'\(\dfrac32\displaystyle\int\frac{2x-4}{\sqrt{x^2-4x}}\,dx=3\sqrt{x^2-4x}\)', 1), (r'\(5\displaystyle\int\frac{dx}{\sqrt{(x-2)^2-4}}=5\log\left|x-2+\sqrt{x^2-4x}\right|\); add \(C\)', 1)],
  model=r'Answer: \(3\sqrt{x^2-4x}+5\log\left|x-2+\sqrt{x^2-4x}\right|+C\).')
q(31, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=4500x+5000y\) subject to \(x+y\le250\), \(25x+40y\le7000\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((250,0)\), \((200,50)\), \((0,175)\)', 1.5), (r'\(Z\): 0, 1125000, 1150000, 875000', 1), (r'Maximum 1150000 at \((200,50)\)', 0.5)],
  model=r'The lines meet where \(x=250-y\) and \(6250+15y=7000\): \((200,50)\). There \(Z=900000+250000=1150000\), the largest corner value.')

q('32a', 306, 'increasing', 5, r'On \(\left(0,\dfrac\pi2\right)\), find where \(f(x)=\log(\sin x+\cos x)\) is increasing and where it is decreasing.',
  scheme=[(r'\(f^{\prime}(x)=\dfrac{\cos x-\sin x}{\sin x+\cos x}\)', 2), (r'Denominator \(>0\) on the interval; \(\cos x-\sin x=0\) at \(x=\dfrac\pi4\)', 1), (r'Increasing on \(\left(0,\dfrac\pi4\right)\), decreasing on \(\left(\dfrac\pi4,\dfrac\pi2\right)\)', 2)],
  model=r'The sign of \(f^{\prime}\) is the sign of \(\cos x-\sin x\): positive before \(\dfrac\pi4\), negative after.')
q('32b', 306, 'maxima-minima', 5, r'A rectangle of perimeter 30 cm is turned about one of its sides to sweep out a cylinder. Find the dimensions that give the largest volume.',
  scheme=[(r'Sides \(x\) (radius) and \(15-x\) (height): \(V=\pi x^2(15-x)\)', 2), (r'\(V^{\prime}=\pi(30x-3x^2)=0\Rightarrow x=10\)', 1.5), (r'\(V^{\prime\prime}=\pi(30-6x)<0\) at 10: sides 10 cm and 5 cm', 1.5)],
  model=r'Half the perimeter is 15. \(V=\pi(15x^2-x^3)\) is largest at \(x=10\): the rectangle is 10 cm by 5 cm, turned about the 5 cm side (volume \(500\pi\ \text{cm}^3\)).')
q(33, 302, 'domain-range', 5, r'Find the domain of \(q(x)=\cos^{-1}(4x^2-3)\). Then find \(x\) with \(q(x)=0\), and the range of \(3q(x)-\pi\).',
  scheme=[(r'\(-1\le4x^2-3\le1\iff\dfrac12\le x^2\le1\): domain \(\left[-1,-\dfrac1{\sqrt2}\right]\cup\left[\dfrac1{\sqrt2},1\right]\)', 2), (r'\(4x^2-3=1\Rightarrow x=\pm1\)', 1.5), (r'\(q\in[0,\pi]\), so \(3q-\pi\in[-\pi,2\pi]\)', 1.5)],
  model=r'The argument must lie in \([-1,1]\). \(\cos^{-1}u=0\) only for \(u=1\), giving \(x=\pm1\). On the domain \(4x^2-3\) covers \([-1,1]\), so \(q\) covers \([0,\pi]\) and \(3q-\pi\) covers \([-\pi,2\pi]\).')
same('MA12-Y2026-S21-Q16', 'Q2')
same('MA12-Y2026-S21-Q17', 'Q3')
same('MA13-Y2026-S21-Q18', 'Q4')
same('MA03-Y2026-S21-Q02', 'Q6')
same('MA03-Y2026-S21-Q03', 'Q7')
same('MA04-Y2026-S21-Q05', 'Q9')
same('MA04-Y2026-S21-Q06', 'Q10')
same('MA06-Y2026-S21-Q08', 'Q13')
same('MA08-Y2026-S21-Q10', 'Q14')
same('MA09-Y2026-S21-Q12', 'Q16')
same('MA10-Y2026-S21-Q13', 'Q17')
same('MA10-Y2026-S21-Q14', 'Q18')
same('MA10-Y2026-S21-Q19', 'Q19')
same('MA11-Y2026-S21-Q20', 'Q20')
same('MA01-Y2026-S21-Q21a', 'Q22 (a)')
same('MA01-Y2026-S21-Q21b', 'Q22 (b) (OR)')
same('MA06-Y2026-S21-Q23a', 'Q24 (a)')
same('MA06-Y2026-S21-Q23b', 'Q24 (b) (OR)')
same('MA10-Y2026-S21-Q24', 'Q25')
same('MA13-Y2026-S21-Q31a', 'Q26 (a)')
same('MA13-Y2026-S21-Q31b', 'Q26 (b) (OR)')
same('MA07-Y2026-S21-Q27a', 'Q28 (a)')
same('MA07-Y2026-S21-Q27b', 'Q28 (b) (OR)')
same('MA07-Y2026-S21-Q28', 'Q29')
same('MA09-Y2026-S21-Q29a', 'Q30 (a)')
same('MA09-Y2026-S21-Q29b', 'Q30 (b) (OR)')
same('MA11-Y2026-S21-Q35', 'Q34')
same('MA04-Y2026-S21-Q32a', 'Q35 (a)')
same('MA04-Y2026-S21-Q32b', 'Q35 (b) (OR)')
same('MA05-Y2026-S21-Q38', 'Q36')
same('MA13-Y2026-S21-Q36', 'Q37')
same('MA08-Y2026-S21-Q37', 'Q38')
# NEW: 1 5 8 11 12 15 21 23 27 31 32a 32b 33
P.save()
