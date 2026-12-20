from lib import Paper
P = Paper(2026, '65/1/3')
q, same = P.q, P.same
# Set 3 of series 1: repeated questions point at the set-1 or set-2 item; only changed questions are written below.

q(2, 311, 'line', 1, r'Find the length of the perpendicular from \((3,4,2)\) to the line \(\dfrac x0=\dfrac y0=\dfrac z1\).',
  ['2', '9', '5', r'\(\sqrt{29}\)'], 'C',
  model=r'The line is the \(z\)-axis. The foot of the perpendicular is \((0,0,2)\), so the length is \(\sqrt{3^2+4^2}=5\).')
q(5, 302, 'domain-range', 1, r'If \(\sin^{-1}x+\pi=y\), then',
  [r'\(-\dfrac\pi2\le y\le\dfrac\pi2\)', r'\(-\dfrac{3\pi}2\le y\le-\dfrac\pi2\)', r'\(\dfrac\pi2\le y\le\dfrac{3\pi}2\)', r'\(0\le y\le\pi\)'], 'C',
  model=r'\(-\dfrac\pi2\le\sin^{-1}x\le\dfrac\pi2\). Adding \(\pi\): \(\dfrac\pi2\le y\le\dfrac{3\pi}2\).')
q(6, 303, 'transpose', 1, r'\(A=[a_{ij}]_{3\times3}\) is a scalar matrix. Which statement must be true?',
  [r'\(A\) is symmetric', r'\(A\) is skew-symmetric', r'\(A\) is the identity matrix', r'\(A\) is the zero matrix'], 'A',
  model=r"A scalar matrix is \(kI\), and \((kI)'=kI\), so it is always symmetric. It is the identity only for \(k=1\), skew-symmetric or zero only for \(k=0\).")
q(10, 303, 'transpose', 1, r'\(A\) and \(B\) are symmetric matrices of the same order. Then \(AB-BA\) is',
  ['a zero matrix', 'an identity matrix', 'a symmetric matrix', 'a skew-symmetric matrix'], 'D',
  model=r"\((AB-BA)'=B'A'-A'B'=BA-AB=-(AB-BA)\).")
q(11, 306, 'absolute-extrema', 1, r'Find the least value of \(f(x)=e^{-x}\) on \([0,3]\).',
  [r'\(e^{-3}\)', '−1', '1', r'\(-e^3\)'], 'A',
  model=r'\(f\'(x)=-e^{-x}<0\), so \(f\) decreases and its least value is at the right end: \(f(3)=e^{-3}\).'.replace("f\\'", 'f^{\\prime}'))
q(16, 309, 'order-degree', 1, r"Give the order and the degree of \(\dfrac{d}{dx}(y')^3+(y')^3=1\), where \(y'=\dfrac{dy}{dx}\).",
  ['1, 3', '2, 1', '3, 1', '3, 2'], 'B',
  model=r"\(\dfrac{d}{dx}(y')^3=3(y')^2y''\), so the equation is \(3(y')^2y''+(y')^3=1\): highest derivative \(y''\), to power 1.")

q('23a', 302, 'properties', 2, r'Simplify \(\sin^{-1}\sqrt{\dfrac{1+\cos2x}{2}}\) for \(0<x<\dfrac\pi2\).',
  scheme=[(r'\(\dfrac{1+\cos2x}2=\cos^2x\), and \(\cos x>0\) here, so the root is \(\cos x\)', 1), (r'\(\sin^{-1}(\cos x)=\sin^{-1}\sin\left(\dfrac\pi2-x\right)=\dfrac\pi2-x\)', 1)],
  model=r'The expression is \(\sin^{-1}(\cos x)\). Since \(\dfrac\pi2-x\in\left(0,\dfrac\pi2\right)\), it equals \(\dfrac\pi2-x\).')
q('23b', 302, 'principal-value', 2, r'Find \(\cos\left[\sin^{-1}(-1)-\tan^{-1}(-\sqrt3)\right]\).',
  scheme=[(r'\(\sin^{-1}(-1)=-\dfrac\pi2\), \(\tan^{-1}(-\sqrt3)=-\dfrac\pi3\)', 1), (r'\(\cos\left(-\dfrac\pi6\right)=\dfrac{\sqrt3}2\)', 1)],
  model=r'The angle is \(-\dfrac\pi2+\dfrac\pi3=-\dfrac\pi6\), and \(\cos\left(-\dfrac\pi6\right)=\dfrac{\sqrt3}2\).')
q(24, 310, 'cross', 2, r'Use vectors to find the area of the triangle with vertices \(A(1,2,3)\), \(B(2,-1,4)\) and \(C(4,5,-1)\).',
  scheme=[(r'\(\vec{AB}=\hat i-3\hat j+\hat k\), \(\vec{AC}=3\hat i+3\hat j-4\hat k\); \(\vec{AB}\times\vec{AC}=9\hat i+7\hat j+12\hat k\)', 1), (r'Area \(=\dfrac12\sqrt{81+49+144}=\dfrac{\sqrt{274}}2\)', 1)],
  model=r'\(\vec{AB}\times\vec{AC}=9\hat i+7\hat j+12\hat k\), of length \(\sqrt{274}\). The area is half of that: \(\dfrac{\sqrt{274}}2\) square units.')

q(26, 307, 'parts', 3, r'Evaluate \(\displaystyle\int_0^1\log(1+x^2)\,dx\).',
  scheme=[(r'By parts: \(\left[x\log(1+x^2)\right]_0^1-\displaystyle\int_0^1\frac{2x^2}{1+x^2}\,dx\)', 1), (r'\(\displaystyle\int_0^1\frac{2x^2}{1+x^2}\,dx=2\left[x-\tan^{-1}x\right]_0^1=2-\frac\pi2\)', 1), (r'Answer \(\log2-2+\dfrac\pi2\)', 1)],
  model=r'Write \(\dfrac{x^2}{1+x^2}=1-\dfrac1{1+x^2}\). The value is \(\log2-2\left(1-\dfrac\pi4\right)=\log2-2+\dfrac\pi2\).')
q('30a', 309, 'homogeneous', 3, r'Solve \((y^2-x^2)\,dx=2xy\,dy\) (general solution).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{y^2-x^2}{2xy}\), homogeneous; put \(y=vx\)', 1), (r'\(x\dfrac{dv}{dx}=-\dfrac{1+v^2}{2v}\), so \(\displaystyle\int\frac{2v\,dv}{1+v^2}=-\int\frac{dx}x\)', 1), (r'\(\log(1+v^2)=-\log|x|+C\), i.e. \(x^2+y^2=Cx\)', 1)],
  model=r'With \(y=vx\): \(v+xv_x=\dfrac{v^2-1}{2v}\), so \(xv_x=-\dfrac{1+v^2}{2v}\). Integrating, \(x(1+v^2)=C\), which is \(x^2+y^2=Cx\).')
q('30b', 309, 'separable', 3, r'Solve \((1+e^{2x})\,dy+(1+y^2)e^x\,dx=0\), given \(y(1)=0\).',
  scheme=[(r'\(\displaystyle\int\frac{dy}{1+y^2}=-\int\frac{e^x\,dx}{1+e^{2x}}\)', 1), (r'\(\tan^{-1}y=-\tan^{-1}e^x+C\)', 1), (r'\(y(1)=0\Rightarrow C=\tan^{-1}e\): \(\tan^{-1}y+\tan^{-1}e^x=\tan^{-1}e\)', 1)],
  model=r'Separate and put \(t=e^x\) on the right: \(\tan^{-1}y=-\tan^{-1}e^x+C\). At \(x=1\), \(y=0\), so \(C=\tan^{-1}e\). Answer: \(\tan^{-1}y+\tan^{-1}e^x=\tan^{-1}e\).')

q(32, 311, 'shortest-distance', 5, r'Show that the line \(AB\) through \(A(0,4,1)\), \(B(2,3,-1)\) and the line \(CD\) through \(C(4,5,0)\), \(D(2,6,2)\) are parallel, and find the distance between them.',
  scheme=[(r'\(\vec{AB}=2\hat i-\hat j-2\hat k\), \(\vec{CD}=-2\hat i+\hat j+2\hat k=-\vec{AB}\): parallel', 2), (r'\(\vec{AC}=4\hat i+\hat j-\hat k\), \(\vec{AC}\times\vec b=-3\hat i+6\hat j-6\hat k\)', 2), (r'Distance \(=\dfrac{|\vec{AC}\times\vec b|}{|\vec b|}=\dfrac93=3\)', 1)],
  model=r'The direction vectors are negatives of each other, so the lines are parallel (\(C\) is not on \(AB\)). With \(\vec b=2\hat i-\hat j-2\hat k\): \(|\vec{AC}\times\vec b|=9\), \(|\vec b|=3\), so the distance is 3 units.')
q(35, 305, 'second-derivative', 5, r'\(x=a(\sin t-t\cos t)\) and \(y=b(\cos t+t\sin t)\). Find \(\dfrac{dy}{dx}\) and \(\dfrac{d^2y}{dx^2}\).',
  scheme=[(r'\(\dfrac{dx}{dt}=at\sin t\), \(\dfrac{dy}{dt}=bt\cos t\)', 2), (r'\(\dfrac{dy}{dx}=\dfrac ba\cot t\)', 1), (r'\(\dfrac{d^2y}{dx^2}=-\dfrac ba\operatorname{cosec}^2t\cdot\dfrac1{at\sin t}=-\dfrac{b}{a^2t\sin^3t}\)', 2)],
  model=r'\(\dfrac{dx}{dt}=a(\cos t-\cos t+t\sin t)=at\sin t\) and \(\dfrac{dy}{dt}=b(-\sin t+\sin t+t\cos t)=bt\cos t\). So \(\dfrac{dy}{dx}=\dfrac ba\cot t\) and \(\dfrac{d^2y}{dx^2}=\dfrac{-\frac ba\operatorname{cosec}^2t}{at\sin t}=-\dfrac b{a^2t\sin^3t}\).')
same('MA10-Y2026-Q15', 'Q1')
same('MA12-Y2026-Q17', 'Q3')
same('MA12-Y2026-Q18', 'Q4')
same('MA03-Y2026-Q03', 'Q7')
same('MA04-Y2026-Q04', 'Q8')
same('MA04-Y2026-Q05', 'Q9')
same('MA07-Y2026-Q08', 'Q12')
same('MA07-Y2026-Q09', 'Q13')
same('MA08-Y2026-Q10', 'Q14')
same('MA09-Y2026-Q11', 'Q15')
same('MA10-Y2026-Q13', 'Q17')
same('MA10-Y2026-Q14', 'Q18')
same('MA13-Y2026-Q19', 'Q19')
same('MA11-Y2026-Q20', 'Q20')
same('MA02-Y2026-Q25a', 'Q21 (a)')
same('MA02-Y2026-Q25b', 'Q21 (b) (OR)')
same('MA05-Y2026-Q21a', 'Q22 (a)')
same('MA05-Y2026-Q21b', 'Q22 (b) (OR)')
same('MA10-Y2026-Q24', 'Q25')
same('MA13-Y2026-Q31a', 'Q27 (a)')
same('MA13-Y2026-Q31b', 'Q27 (b) (OR)')
same('MA07-Y2026-Q27a', 'Q28 (a)')
same('MA07-Y2026-Q27b', 'Q28 (b) (OR)')
same('MA07-Y2026-Q28', 'Q29')
same('MA12-Y2026-Q30', 'Q31')
same('MA01-Y2026-Q32a', 'Q33 (a)')
same('MA01-Y2026-Q32b', 'Q33 (b) (OR)')
same('MA04-Y2026-Q33a', 'Q34 (a)')
same('MA04-Y2026-Q33b', 'Q34 (b) (OR)')
same('MA08-Y2026-Q38', 'Q36')
same('MA06-Y2026-Q36', 'Q37')
same('MA13-Y2026-Q37', 'Q38')
# NEW: 2 5 6 10 11 16 23a 23b 24 26 30a 30b 32 35
P.save()
