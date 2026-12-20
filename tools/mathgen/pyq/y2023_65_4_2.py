from lib import Paper
P = Paper(2023, '65/4/2')
q, same = P.q, P.same
# Set 2 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 304, 'linear-system', 1, r'If \(\begin{bmatrix}1&1&1\\0&1&1\\0&0&1\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}6\\3\\2\end{bmatrix}\), then \(2x+y-z\) is',
  [r'\(1\)', r'\(2\)', r'\(3\)', r'\(5\)'], 'D',
  model=r'Back-substitute: \(z=2\), \(y=1\), \(x=3\); \(2x+y-z=6+1-2=5\).')
same(R('Q4'), 'Q2')
same(R('Q1'), 'Q3')
same(R('Q3'), 'Q4')
q(5, 304, 'value', 1, r'The value of \(\begin{vmatrix}2&7&1\\1&1&1\\10&8&1\end{vmatrix}\) is',
  [r'\(47\)', r'\(-79\)', r'\(49\)', r'\(-51\)'], 'A',
  model=r'\(2(1-8)-7(1-10)+1(8-10)=-14+63-2=47\).')
same(R('Q6'), 'Q6')
q(7, 305, 'chain', 1, r'If \(y=\log(\sin e^x)\), then \(\dfrac{dy}{dx}\) is',
  [r'\(\cot e^x\)', r'\(\operatorname{cosec}e^x\)', r'\(e^x\cot e^x\)', r'\(e^x\operatorname{cosec}e^x\)'], 'C',
  model=r'\(\dfrac{dy}{dx}=\dfrac1{\sin e^x}\cdot\cos e^x\cdot e^x=e^x\cot e^x\).')
same(R('Q8'), 'Q8')
q(9, 307, 'definite', 1, r'\(\displaystyle\int_0^4(e^{2x}+x)\,dx\) is',
  [r'\(\dfrac{15+e^8}2\)', r'\(\dfrac{16-e^8}2\)', r'\(\dfrac{e^8-15}2\)', r'\(\dfrac{-e^8-15}2\)'], 'A',
  model=r'\(\left[\dfrac{e^{2x}}2+\dfrac{x^2}2\right]_0^4=\dfrac{e^8}2+8-\dfrac12=\dfrac{e^8+15}2\).')
same(R('Q12'), 'Q10')
same(R('Q13'), 'Q11')
same(R('Q10'), 'Q12')
q(13, 309, 'separable', 1, r'The number of solutions of \(\dfrac{dy}{dx}=\dfrac{y+1}{x-1}\) with \(y(1)=2\) is',
  [r'zero', r'one', r'two', r'infinite'], 'B',
  model=r'Written as \((x-1)\,dy=(y+1)\,dx\), the solution curves are the lines \(y+1=C(x-1)\) through \((1,-1)\) and the line \(x=1\). None of the lines \(y+1=C(x-1)\) passes through \((1,2)\); only \(x=1\) does, so there is one solution curve (the board key).')
same(R('Q14'), 'Q14')
same(R('Q17'), 'Q15')
q(16, 313, 'conditional', 1, r'For events \(A\) and \(B\), \(P(A)=0.4\), \(P(B)=0.8\) and \(P(B|A)=0.6\). Then \(P(A\cup B)\) is',
  [r'\(0.24\)', r'\(0.3\)', r'\(0.48\)', r'\(0.96\)'], 'D',
  model=r'\(P(A\cap B)=0.4\times0.6=0.24\); \(P(A\cup B)=0.4+0.8-0.24=0.96\).')
same(R('Q16'), 'Q17')
same(R('Q15'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

q(21, 306, 'increasing', 2, r'Find the intervals in which \(f(x)=2x^3-3x\) is strictly increasing.',
  scheme=[(r'\(f^{\prime}(x)=6x^2-3=0\Rightarrow x=\pm\dfrac1{\sqrt2}\)', 1), (r'\(f^{\prime}>0\) on \(\left(-\infty,-\dfrac1{\sqrt2}\right)\cup\left(\dfrac1{\sqrt2},\infty\right)\)', 1)],
  model=r'Find where \(f^{\prime}(x)\) is positive.')
same(R('Q25 (a)'), 'Q22 (a)')
same(R('Q25 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q21 (a)'), 'Q23 (a)')
same(R('Q21 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q22'), 'Q24')
q(25, 310, 'cross', 2, r'If \(\vec a=4\hat i-\hat j+\hat k\) and \(\vec b=2\hat i-2\hat j+\hat k\), find a unit vector along \(\vec a\times\vec b\).',
  scheme=[(r'\(\vec a\times\vec b=\hat i-2\hat j-6\hat k\)', 1), (r'\(|\vec a\times\vec b|=\sqrt{41}\); unit vector \(\dfrac1{\sqrt{41}}(\hat i-2\hat j-6\hat k)\)', 1)],
  model=r'Expand the determinant for the cross product, then divide by its length.')

q(26, 307, 'standard', 3, r'Find \(\displaystyle\int\frac{x^2}{x^2+6x+12}\,dx\).',
  scheme=[(r'\(\dfrac{x^2}{x^2+6x+12}=1-\dfrac{6x+12}{x^2+6x+12}\), \(6x+12=3(2x+6)-6\)', 1), (r'\(\displaystyle\int\frac{6x+12}{x^2+6x+12}dx=3\log|x^2+6x+12|-\frac6{\sqrt3}\tan^{-1}\frac{x+3}{\sqrt3}\)', 1.5), (r'\(I=x-3\log|x^2+6x+12|+2\sqrt3\tan^{-1}\dfrac{x+3}{\sqrt3}+C\)', 0.5)],
  model=r'Divide first, then split the remaining numerator into a multiple of the derivative of the denominator plus a constant.')
q(27, 313, 'random-variable', 3, r'Two fair dice are thrown together. \(X\) is the number of sixes. Find the mean of \(X\).',
  scheme=[(r'\(X=0,1,2\): \(P=\dfrac{25}{36},\dfrac{10}{36},\dfrac1{36}\)', 2), (r'Mean \(=\dfrac{10}{36}+\dfrac2{36}=\dfrac13\)', 1)],
  model=r'Each die shows a six with probability \(\frac16\), independently.')
same(R('Q29 (a)'), 'Q28 (a)')
same(R('Q29 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q28 (a)'), 'Q30 (a)')
same(R('Q28 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=-3x-5y\) subject to \(-2x+y\le4\), \(x+y\ge3\), \(x-2y\le2\), \(x,y\ge0\).',
  scheme=[(r'Unbounded feasible region drawn; corners \((0,4)\), \((0,3)\), \(\left(\dfrac83,\dfrac13\right)\)', 2), (r'\(z=-20,\ -15,\ -\dfrac{29}3\); \(-3x-5y>-\dfrac{29}3\) has no common point with the region, so maximum \(z=-\dfrac{29}3\) at \(\left(\dfrac83,\dfrac13\right)\)', 1)],
  model=r'For an unbounded region, confirm the candidate maximum with the open half-plane test.')

q(32, 308, 'area-curve', 5, r'Using integration, find the area of the region in the first quadrant bounded by the circle \(x^2+y^2=16\), the line \(y=x\) and the \(y\)-axis.',
  scheme=[(r'Intersection \((2\sqrt2,2\sqrt2)\); sketch', 1), (r'Area \(=\displaystyle\int_0^{2\sqrt2}y\,dy+\int_{2\sqrt2}^4\sqrt{16-y^2}\,dy\)', 1.5), (r'\(=4+\left[\dfrac y2\sqrt{16-y^2}+8\sin^{-1}\dfrac y4\right]_{2\sqrt2}^4=4+4\pi-4-2\pi\)', 1.5), (r'\(=2\pi\) sq units', 1)],
  model=r'Integrate along \(y\): the region lies left of \(x=y\) up to the intersection, then left of the circle.')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q34 (a)'), 'Q34 (a)')
same(R('Q34 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q32'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
