from lib import Paper
P = Paper(2023, '65/5/3')
q, same = P.q, P.same
# Set 3 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

q(1, 301, 'relation-types', 1, r'\(R\) is the relation on \(\mathbb N\) given by \(R=\{(a,b):a=b-2,\ b>6\}\). Then',
  [r'\((8,7)\in R\)', r'\((6,8)\in R\)', r'\((3,8)\in R\)', r'\((2,4)\in R\)'], 'B',
  model=r'\((6,8)\): \(6=8-2\) and \(8>6\). The others fail \(a=b-2\) or \(b>6\).')
q(2, 303, 'transpose', 1, r'If \(A=\begin{bmatrix}5&x\\y&0\end{bmatrix}\) and \(A=A^{T}\), then',
  [r'\(x=0,\ y=5\)', r'\(x=y\)', r'\(x+y=5\)', r'\(x=5,\ y=0\)'], 'B',
  model=r'A symmetric matrix has equal off-diagonal entries: \(x=y\).')
same(R('Q2'), 'Q3')
same(R('Q3'), 'Q4')
same(R('Q5'), 'Q5')
q(6, 302, 'properties', 1, r'If \(f(x)=|\cos x|\), then \(f\left(\dfrac{3\pi}4\right)\) is',
  [r'\(1\)', r'\(-1\)', r'\(-\dfrac1{\sqrt2}\)', r'\(\dfrac1{\sqrt2}\)'], 'D',
  model=r'\(\cos\dfrac{3\pi}4=-\dfrac1{\sqrt2}\); its absolute value is \(\dfrac1{\sqrt2}\).')
same(R('Q8'), 'Q7')
same(R('Q7'), 'Q8')
q(9, 306, 'increasing', 1, r'The function \(f(x)=x^3+3x\) is increasing in',
  [r'\((-\infty,0)\)', r'\((0,\infty)\)', r'\(\mathbb R\)', r'\((0,1)\)'], 'C',
  model=r'\(f^{\prime}(x)=3x^2+3>0\) for every real \(x\).')
same(R('Q11'), 'Q10')
same(R('Q10'), 'Q11')
q(12, 309, 'order-degree', 1, r'The order and degree of \(\left(1+3\dfrac{dy}{dx}\right)^2=4\dfrac{d^3y}{dx^3}\) are',
  [r'\(1,\ \dfrac23\)', r'\(3,\ 1\)', r'\(3,\ 3\)', r'\(1,\ 2\)'], 'B',
  model=r'Highest derivative \(\dfrac{d^3y}{dx^3}\) (order 3), which appears to power 1 (degree 1).')
q(13, 310, 'dot', 1, r'If \(\vec a\cdot\hat i=\vec a\cdot(\hat i+\hat j)=\vec a\cdot(\hat i+\hat j+\hat k)=1\), then \(\vec a\) is',
  [r'\(\hat k\)', r'\(\hat i\)', r'\(\hat j\)', r'\(\hat i+\hat j+\hat k\)'], 'B',
  model=r'\(a_1=1\), \(a_1+a_2=1\), \(a_1+a_2+a_3=1\), so \(a_2=a_3=0\) and \(\vec a=\hat i\).')
same(R('Q18'), 'Q14')
same(R('Q17'), 'Q15')
same(R('Q16'), 'Q16')
same(R('Q15'), 'Q17')
same(R('Q14'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

q('21a', 305, 'continuity', 2, r'Find \(k\) so that \(f(x)=\dfrac{1-\cos x}{2x^2}\) for \(x\ne0\), \(f(0)=k\), is continuous at \(x=0\).',
  scheme=[(r'\(\displaystyle\lim_{x\to0}\frac{2\sin^2\frac x2}{2x^2}=\lim\frac14\left(\frac{\sin\frac x2}{\frac x2}\right)^2=\frac14\)', 1.5), (r'\(k=\dfrac14\)', 0.5)],
  model=r'Use \(1-\cos x=2\sin^2\frac x2\).')
q('21b', 305, 'parametric', 2, r'If \(x=a\cos t\) and \(y=b\sin t\), find \(\dfrac{d^2y}{dx^2}\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{b\cos t}{-a\sin t}=-\dfrac ba\cot t\)', 1), (r'\(\dfrac{d^2y}{dx^2}=\dfrac ba\operatorname{cosec}^2t\cdot\dfrac{dt}{dx}=-\dfrac b{a^2\sin^3t}\)', 1)],
  model=r'Differentiate \(dy/dx\) with respect to \(t\), then multiply by \(dt/dx=-\frac1{a\sin t}\).')
q(22, 302, 'principal-value', 2, r'Find the value of \(\tan^{-1}\left[2\cos\left(2\sin^{-1}\dfrac12\right)\right]+\tan^{-1}1\).',
  scheme=[(r'\(\sin^{-1}\dfrac12=\dfrac\pi6\), \(2\cos\dfrac\pi3=1\)', 1), (r'\(\tan^{-1}1+\tan^{-1}1=\dfrac\pi4+\dfrac\pi4=\dfrac\pi2\)', 1)],
  model=r'Work from the inside out using principal values.')
same(R('Q25'), 'Q23')
same(R('Q23'), 'Q24')
same(R('Q24 (a)'), 'Q25 (a)')
same(R('Q24 (b) (OR)'), 'Q25 (b) (OR)')

q(26, 304, 'properties', 3, r'Show that \(\begin{vmatrix}x&\sin\theta&\cos\theta\\-\sin\theta&-x&1\\\cos\theta&1&x\end{vmatrix}\) is independent of \(\theta\).',
  scheme=[(r'Expand along \(R_1\): \(x(-x^2-1)-\sin\theta(-x\sin\theta-\cos\theta)+\cos\theta(-\sin\theta+x\cos\theta)\)', 1.5), (r'\(=-x^3-x+x(\sin^2\theta+\cos^2\theta)\)', 1), (r'\(=-x^3\), free of \(\theta\)', 0.5)],
  model=r'Expand and use \(\sin^2\theta+\cos^2\theta=1\).')
q(27, 308, 'area-curve', 3, r'Using integration, find the area of the region bounded by \(y=mx\) (\(m>0\)), \(x=1\), \(x=2\) and the \(x\)-axis.',
  scheme=[(r'Sketch; area \(=\displaystyle\int_1^2mx\,dx\)', 1.5), (r'\(=m\left[\dfrac{x^2}2\right]_1^2=\dfrac{3m}2\) sq units', 1.5)],
  model=r'The line lies above the \(x\)-axis for \(x>0\) because \(m>0\).')
q('28a', 311, 'line', 3, r'Find the foot of the perpendicular from \((5,7,3)\) to the line \(\dfrac{x-15}3=\dfrac{y-29}8=\dfrac{z-5}{-5}\).',
  scheme=[(r'\(M(15+3\lambda,29+8\lambda,5-5\lambda)\); \(\overrightarrow{PM}=(10+3\lambda,22+8\lambda,2-5\lambda)\)', 1), (r'\(\overrightarrow{PM}\cdot(3,8,-5)=0\Rightarrow196+98\lambda=0\), \(\lambda=-2\)', 1.5), (r'Foot \((9,13,15)\)', 0.5)],
  model=r'Write a general point of the line and make \(\overrightarrow{PM}\) perpendicular to the line.')
q('28b', 310, 'cross', 3, r'If \(\vec a=\hat i+\hat j+\hat k\) and \(\vec b=\hat i+2\hat j+3\hat k\), find a unit vector perpendicular to both \(\vec a+\vec b\) and \(\vec a-\vec b\).',
  scheme=[(r'\(\vec a+\vec b=2\hat i+3\hat j+4\hat k\), \(\vec a-\vec b=-\hat j-2\hat k\)', 1), (r'Cross product \(=-2\hat i+4\hat j-2\hat k\), length \(2\sqrt6\)', 1.5), (r'Unit vector \(\pm\dfrac1{\sqrt6}(-\hat i+2\hat j-\hat k)\)', 0.5)],
  model=r'A vector perpendicular to two vectors is along their cross product.')
same(R('Q31'), 'Q29')
same(R('Q27 (a)'), 'Q30 (a)')
same(R('Q27 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q28 (a)'), 'Q31 (a)')
same(R('Q28 (b) (OR)'), 'Q31 (b) (OR)')

q(32, 312, 'corner-point', 5, r'Solve graphically: minimise \(Z=60x+80y\) subject to \(3x+4y\ge8\), \(5x+2y\ge11\), \(x,y\ge0\).',
  scheme=[(r'Unbounded feasible region drawn; corners \(\left(\dfrac83,0\right)\), \(\left(2,\dfrac12\right)\), \(\left(0,\dfrac{11}2\right)\)', 2.5), (r'\(Z=160,\ 160,\ 440\)', 1), (r'\(60x+80y<160\) has no common point with the region: minimum \(Z=160\) at every point of the segment joining \(\left(\dfrac83,0\right)\) and \(\left(2,\dfrac12\right)\)', 1.5)],
  model=r'\(Z=20(3x+4y)\), so it is constant along the edge \(3x+4y=8\).')
same(R('Q32 (a)'), 'Q33 (a)')
same(R('Q32 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q33'), 'Q34')
same(R('Q35 (a)'), 'Q35 (a)')
same(R('Q35 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q36'), 'Q36')
same(R('Q37'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
