from lib import Paper
P = Paper(2026, '65/2/2')
q, same = P.q, P.same
# Set 2 of series 2: repeated questions point at the set-1 item; only changed questions are written below.

q(1, 307, 'standard', 1, r'\(\displaystyle\int\frac{dx}{1+\cos x}=\)',
  [r'\(\dfrac12\tan\dfrac x2+C\)', r'\(-\dfrac12\cot\dfrac x2+C\)', r'\(-\cot\dfrac x2+C\)', r'\(\tan\dfrac x2+C\)'], 'D',
  model=r'\(1+\cos x=2\cos^2\dfrac x2\), so the integral is \(\dfrac12\displaystyle\int\sec^2\frac x2\,dx=\tan\dfrac x2+C\).')
q(4, 309, 'separable', 1, r'The general solution of \(x\,dy-y\,dx=0\) is',
  [r'\(x^2-y^2=k\)', r'\(xy=k\)', r'\(x=ky\)', r'\(\log y+\log x=k\)'], 'C',
  model=r'\(\dfrac{dy}y=\dfrac{dx}x\) gives \(\log y=\log x+c\), so \(y\) is a constant multiple of \(x\): \(x=ky\).')
q(8, 311, 'direction', 1, r'Find the direction cosines of the line \(x=y=1-z\).',
  ['1, 1, 1', r'\(\dfrac1{\sqrt3},\dfrac1{\sqrt3},-\dfrac1{\sqrt3}\)', '0, 0, 1', r'\(\dfrac1{\sqrt3},\dfrac1{\sqrt3},\dfrac1{\sqrt3}\)'], 'B',
  model=r'Write it as \(\dfrac x1=\dfrac y1=\dfrac{z-1}{-1}\): direction ratios \(1,1,-1\). Dividing by \(\sqrt3\) gives \(\dfrac1{\sqrt3},\dfrac1{\sqrt3},-\dfrac1{\sqrt3}\).')
q(12, 301, 'relation-types', 1, r'On \(A=\{1,2,3\}\), the relation \(R=\{(1,2),(2,1),(2,2)\}\) is',
  ['reflexive only', 'reflexive and transitive', 'symmetric and transitive', 'symmetric only'], 'D',
  model=r'Not reflexive: \((1,1)\notin R\). Symmetric: \((1,2)\) and \((2,1)\) are both in. Not transitive: \((1,2),(2,1)\in R\) but \((1,1)\notin R\).')
q(15, 303, 'equality', 1, r"\(A=\begin{bmatrix}\frac12\cos x&-\sin x\\\sin x&\frac12\cos x\end{bmatrix}\) and \(A+A'=I\). Find \(x\in\left[-\dfrac\pi2,\dfrac\pi2\right]\).",
  [r'\(\dfrac\pi2\)', r'\(\dfrac\pi3\)', '0', r'\(-\dfrac\pi2\)'], 'C',
  model=r"\(A+A'=\begin{bmatrix}\cos x&0\\0&\cos x\end{bmatrix}=I\), so \(\cos x=1\) and \(x=0\).")
q(18, 305, 'implicit', 1, r'If \(e^{x+y}=3x\), find \(\dfrac{dy}{dx}\).',
  [r'\(\dfrac3{e^{x+y}}\)', r'\(\dfrac1{e^{x+y}}\)', r'\(\dfrac{1-e^{x+y}}{e^{x+y}}\)', r'\(\dfrac{3-e^{x+y}}{e^{x+y}}\)'], 'D',
  model=r'\(e^{x+y}\left(1+\dfrac{dy}{dx}\right)=3\), so \(\dfrac{dy}{dx}=\dfrac3{e^{x+y}}-1=\dfrac{3-e^{x+y}}{e^{x+y}}\).')

q(23, 311, 'line', 2, r'Find the foot of the perpendicular from the origin to the line \(\dfrac x1=\dfrac{y+1}{-1}=\dfrac{z-3}{-2}\).',
  scheme=[(r'General point \(P(\lambda,-1-\lambda,3-2\lambda)\); \(\vec{OP}\cdot(\hat i-\hat j-2\hat k)=0\)', 1), (r'\(6\lambda-5=0\Rightarrow\lambda=\dfrac56\); foot \(\left(\dfrac56,-\dfrac{11}6,\dfrac43\right)\)', 1)],
  model=r'\(\lambda+(1+\lambda)-2(3-2\lambda)=6\lambda-5=0\), so \(\lambda=\dfrac56\) and the foot is \(\left(\dfrac56,-\dfrac{11}6,\dfrac43\right)\).')
q(25, 305, 'parametric', 2, r'\(x=\sin t-\cos t\) and \(y=\sin t\cos t\). Find \(\dfrac{dy}{dx}\) at \(t=\dfrac\pi4\).',
  scheme=[(r'\(\dfrac{dx}{dt}=\cos t+\sin t\), \(\dfrac{dy}{dt}=\cos^2t-\sin^2t=\cos2t\)', 1), (r'At \(t=\dfrac\pi4\): \(\dfrac{dy}{dx}=\dfrac{\cos\frac\pi2}{\sqrt2}=0\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac{\cos2t}{\cos t+\sin t}=\cos t-\sin t\), which is 0 at \(t=\dfrac\pi4\).')

q(28, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=8000x+12000y\) subject to \(3x+4y\le60\), \(x+3y\le30\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((20,0)\), \((12,6)\), \((0,10)\)', 1.5), (r'\(Z\): 0, 160000, 168000, 120000', 1), (r'Maximum 168000 at \((12,6)\)', 0.5)],
  model=r'The two lines meet where \(x=30-3y\) and \(90-5y=60\): \((12,6)\). Testing the corners, \(Z=8000(12)+12000(6)=168000\) is the largest.')
q(30, 307, 'special', 3, r'Find \(\displaystyle\int\frac{2x+1}{\sqrt{6x+x^2}}\,dx\).',
  scheme=[(r'\(2x+1=(2x+6)-5\)', 1), (r'\(\displaystyle\int\frac{2x+6}{\sqrt{x^2+6x}}\,dx=2\sqrt{x^2+6x}\)', 1), (r'\(-5\displaystyle\int\frac{dx}{\sqrt{(x+3)^2-9}}=-5\log\left|x+3+\sqrt{x^2+6x}\right|\); add \(C\)', 1)],
  model=r'Split the numerator as the derivative of \(x^2+6x\) minus 5. Answer: \(2\sqrt{x^2+6x}-5\log\left|x+3+\sqrt{x^2+6x}\right|+C\).')

q(32, 302, 'domain-range', 5, r'Find the domain of \(p(x)=\sin^{-1}(1-2x^2)\). Then find \(x\) with \(p(x)=\dfrac\pi6\), and the range of \(2p(x)+\dfrac\pi2\).',
  scheme=[(r'\(-1\le1-2x^2\le1\iff0\le x^2\le1\): domain \([-1,1]\)', 2), (r'\(1-2x^2=\dfrac12\Rightarrow x=\pm\dfrac12\)', 1.5), (r'\(p\in\left[-\dfrac\pi2,\dfrac\pi2\right]\), so \(2p+\dfrac\pi2\in\left[-\dfrac\pi2,\dfrac{3\pi}2\right]\)', 1.5)],
  model=r'The argument of \(\sin^{-1}\) must lie in \([-1,1]\), giving \(x\in[-1,1]\). \(\sin\dfrac\pi6=\dfrac12\), so \(x^2=\dfrac14\). As \(x\) runs over the domain, \(1-2x^2\) covers \([-1,1]\), so the range is \(\left[-\dfrac\pi2,\dfrac{3\pi}2\right]\).')
q('35a', 306, 'increasing', 5, r'On \((0,\pi)\), find where \(f(x)=\tan^{-1}(\sin x-\cos x)\) is increasing and where it is decreasing.',
  scheme=[(r'\(f\'(x)=\dfrac{\cos x+\sin x}{1+(\sin x-\cos x)^2}\)'.replace("f\\'", 'f^{\\prime}'), 2), (r'Denominator \(>0\); \(\cos x+\sin x=\sqrt2\sin\left(x+\dfrac\pi4\right)=0\) at \(x=\dfrac{3\pi}4\)', 1), (r'Increasing on \(\left(0,\dfrac{3\pi}4\right)\), decreasing on \(\left(\dfrac{3\pi}4,\pi\right)\)', 2)],
  model=r'The sign of the derivative is the sign of \(\sin x+\cos x=\sqrt2\sin\left(x+\dfrac\pi4\right)\): positive for \(x<\dfrac{3\pi}4\), negative after.')
q('35b', 306, 'maxima-minima', 5, r'A rectangle of perimeter 24 cm is turned about one of its sides to sweep out a cylinder. Find the dimensions that give the largest volume.',
  scheme=[(r'Sides \(x\) (radius) and \(12-x\) (height): \(V=\pi x^2(12-x)\)', 2), (r'\(V\'=\pi(24x-3x^2)=0\Rightarrow x=8\)'.replace("V\\'", 'V^{\\prime}'), 1.5), (r'\(V\'\'=\pi(24-6x)<0\) at 8: radius side 8 cm, other side 4 cm'.replace("V\\'\\'", "V^{\\prime\\prime}"), 1.5)],
  model=r'Half the perimeter is 12. With radius \(x\) and height \(12-x\), \(V=\pi(12x^2-x^3)\) is largest at \(x=8\): the rectangle is 8 cm by 4 cm, turned about the 4 cm side (volume \(256\pi\ \text{cm}^3\)).')
same('MA06-Y2026-S21-Q08', 'Q2')
same('MA08-Y2026-S21-Q10', 'Q3')
same('MA09-Y2026-S21-Q12', 'Q5')
same('MA10-Y2026-S21-Q13', 'Q6')
same('MA10-Y2026-S21-Q14', 'Q7')
same('MA12-Y2026-S21-Q16', 'Q9')
same('MA12-Y2026-S21-Q17', 'Q10')
same('MA13-Y2026-S21-Q18', 'Q11')
same('MA03-Y2026-S21-Q02', 'Q13')
same('MA03-Y2026-S21-Q03', 'Q14')
same('MA04-Y2026-S21-Q05', 'Q16')
same('MA04-Y2026-S21-Q06', 'Q17')
same('MA11-Y2026-S21-Q20', 'Q19')
same('MA10-Y2026-S21-Q19', 'Q20')
same('MA06-Y2026-S21-Q23a', 'Q21 (a)')
same('MA06-Y2026-S21-Q23b', 'Q21 (b) (OR)')
same('MA10-Y2026-S21-Q24', 'Q22')
same('MA01-Y2026-S21-Q21a', 'Q24 (a)')
same('MA01-Y2026-S21-Q21b', 'Q24 (b) (OR)')
same('MA07-Y2026-S21-Q28', 'Q26')
same('MA09-Y2026-S21-Q29a', 'Q27 (a)')
same('MA09-Y2026-S21-Q29b', 'Q27 (b) (OR)')
same('MA13-Y2026-S21-Q31a', 'Q29 (a)')
same('MA13-Y2026-S21-Q31b', 'Q29 (b) (OR)')
same('MA07-Y2026-S21-Q27a', 'Q31 (a)')
same('MA07-Y2026-S21-Q27b', 'Q31 (b) (OR)')
same('MA11-Y2026-S21-Q35', 'Q33')
same('MA04-Y2026-S21-Q32a', 'Q34 (a)')
same('MA04-Y2026-S21-Q32b', 'Q34 (b) (OR)')
same('MA08-Y2026-S21-Q37', 'Q36')
same('MA05-Y2026-S21-Q38', 'Q37')
same('MA13-Y2026-S21-Q36', 'Q38')
# NEW: 1 4 8 12 15 18 23 25 28 30 32 35a 35b
P.save()
