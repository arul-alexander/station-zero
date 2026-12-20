from lib import Paper
P = Paper(2026, '65/4/2')
q, same = P.q, P.same
# Set 2 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 302, 'domain-range', 1, r'A graph is decreasing for all real \(x\), passes through \(\left(0,\dfrac\pi2\right)\), approaches \(y=\pi\) as \(x\to-\infty\) and \(y=0\) as \(x\to\infty\). It is the graph of',
  [r'\(y=\sec^{-1}x\)', r'\(y=\cot^{-1}x\)', r'\(y=\tan^{-1}x\)', r'\(y=\operatorname{cosec}^{-1}x\)'], 'B',
  model=r'\(\cot^{-1}x\) is defined for every real \(x\), decreases, takes values in \((0,\pi)\) and equals \(\dfrac\pi2\) at \(x=0\).')
q(2, 303, 'transpose', 1, r"\(A=[a_{ij}]\) is \(2\times2\) with \(a_{ij}=\dfrac{(2i-j)^2}3\). Find \(A'\).",
  [r'\(\begin{bmatrix}\frac13&3\\0&\frac43\end{bmatrix}\)', r'\(\begin{bmatrix}\frac13&0\\3&\frac43\end{bmatrix}\)', r'\(\begin{bmatrix}\frac43&3\\0&\frac13\end{bmatrix}\)', r'\(\begin{bmatrix}\frac43&0\\3&\frac13\end{bmatrix}\)'], 'A',
  model=r"\(a_{11}=\dfrac13\), \(a_{12}=0\), \(a_{21}=3\), \(a_{22}=\dfrac43\). So \(A=\begin{bmatrix}\frac13&0\\3&\frac43\end{bmatrix}\) and \(A'=\begin{bmatrix}\frac13&3\\0&\frac43\end{bmatrix}\).")
same(R('Q4'), 'Q3')
same(R('Q5'), 'Q4')
same(R('Q3'), 'Q5')
q(6, 306, 'rate', 1, r'A particle travels \(S=72t+3t^2-t^3\) in \(t\) seconds. When does it come to rest?',
  ['4 seconds', '6 seconds', '3 seconds', '0 seconds'], 'B',
  model=r'\(v=\dfrac{dS}{dt}=72+6t-3t^2=-3(t-6)(t+4)\). It is zero at \(t=6\) s.')
same(R('Q9'), 'Q7')
same(R('Q10'), 'Q8')
same(R('Q7'), 'Q9')
same(R('Q11'), 'Q10')
same(R('Q8'), 'Q11')
q(12, 309, 'order-degree', 1, r'Find (order + degree) of \(4\left(\dfrac{d^2y}{dx^2}\right)^2+3\left[1+\left(\dfrac{dy}{dx}\right)^2-y\right]=0\).',
  ['2', '3', 'not defined', '4'], 'D',
  model=r'The highest derivative is \(\dfrac{d^2y}{dx^2}\) (order 2), raised to power 2 (degree 2). Sum 4.')
same(R('Q16'), 'Q13')
same(R('Q15'), 'Q14')
same(R('Q17'), 'Q15')
same(R('Q14'), 'Q16')
same(R('Q13'), 'Q17')
q(18, 313, 'independent', 1, r'The chances of rain tomorrow in cities A, B and C are 60%, 70% and 80%, independently. Find the probability that it rains in at least one city.',
  [r'\(\dfrac3{250}\)', r'\(\dfrac{244}{250}\)', '1', r'\(\dfrac9{10}\)'], 'B',
  model=r'No rain anywhere: \(0.4\times0.3\times0.2=0.024\). At least one: \(1-0.024=0.976=\dfrac{244}{250}\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q25 (a)'), 'Q21 (a)')
same(R('Q25 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q21'), 'Q22')
q(23, 306, 'increasing', 2, r'Find where \(f(x)=\dfrac x{\log x}\), \(x\in(0,1)\cup(1,\infty)\), is increasing.',
  scheme=[(r'\(f^{\prime}(x)=\dfrac{\log x-1}{(\log x)^2}\)', 1), (r'\(f^{\prime}>0\iff\log x>1\iff x>e\): increasing on \((e,\infty)\)', 1)],
  model=r'The denominator \((\log x)^2\) is positive on the domain, so \(f\) increases exactly where \(\log x>1\), i.e. on \((e,\infty)\).')
q(24, 310, 'basics', 2, r'\(\vec{AB}=2\hat i+3\hat j+\hat k\) and \(\vec{AC}=2\hat i+\hat j-\hat k\) are sides of \(\triangle ABC\). Find the vector along the median through \(A\).',
  scheme=[(r'Median \(\vec{AD}=\dfrac12(\vec{AB}+\vec{AC})\), \(D\) the midpoint of \(BC\)', 1), (r'\(=\dfrac12(4\hat i+4\hat j)=2\hat i+2\hat j\)', 1)],
  model=r'\(\vec{AD}=\vec{AB}+\dfrac12\vec{BC}=\dfrac12(\vec{AB}+\vec{AC})=2\hat i+2\hat j\) (length \(2\sqrt2\)).')
same(R('Q22 (a)'), 'Q25 (a)')
same(R('Q22 (b) (OR)'), 'Q25 (b) (OR)')

same(R('Q31'), 'Q26')
q(27, 303, 'operations', 3, r'\(A=\begin{bmatrix}1&2&2\\2&1&2\\2&2&1\end{bmatrix}\). Compute \(A^2-4A-5I\).',
  scheme=[(r'\(A^2=\begin{bmatrix}9&8&8\\8&9&8\\8&8&9\end{bmatrix}\)', 1.5), (r'\(A^2-4A-5I=O\) (zero matrix)', 1.5)],
  model=r'Each diagonal entry of \(A^2\) is \(1+4+4=9\), each off-diagonal entry \(2+2+4=8\). Subtracting \(4A\) and \(5I\) leaves the zero matrix.')
same(R('Q26 (a)'), 'Q28 (a)')
same(R('Q26 (b) (OR)'), 'Q28 (b) (OR)')
q(29, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=20x+10y\) subject to \(x+2y\le40\), \(3x+y\ge30\), \(4x+3y\ge60\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((15,0)\), \((40,0)\), \((4,18)\), \((6,12)\)', 1.5), (r'\(Z\): 300, 800, 260, 240', 1), (r'Minimum 240 at \((6,12)\)', 0.5)],
  model=r'\(3x+y=30\) meets \(4x+3y=60\) at \((6,12)\) and \(x+2y=40\) at \((4,18)\). The smallest corner value is \(Z=120+120=240\) at \((6,12)\).')
same(R('Q28 (a)'), 'Q30 (a)')
same(R('Q28 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')

same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area bounded by \(y=x|x|\), the \(x\)-axis and the lines \(x=-2\), \(x=2\).',
  scheme=[(r'Sketch: \(y=x^2\) for \(x\ge0\), \(y=-x^2\) for \(x<0\); the region is symmetric about the origin', 1.5), (r'Area \(=\displaystyle\int_{-2}^0x^2\,dx+\int_0^2x^2\,dx=2\int_0^2x^2\,dx\)', 2), (r'\(=2\cdot\dfrac83=\dfrac{16}3\) square units', 1.5)],
  model=r'Below the axis on \([-2,0]\) and above it on \([0,2]\), each part has area \(\displaystyle\int_0^2x^2\,dx=\frac83\). Total \(\dfrac{16}3\).')
same(R('Q32 (a)'), 'Q34 (a)')
same(R('Q32 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 311, 'line', 5, r'Find the vector and cartesian equations of the line through the point of intersection of \(\vec r=(\hat i+\hat j-\hat k)+\lambda(3\hat i-\hat j)\) and \(\vec r=(4\hat i-\hat k)+\mu(2\hat i+3\hat k)\), parallel to \(\dfrac{x-1}{-2}=\dfrac{7-y}{-3}=z\).',
  scheme=[(r'Equate: \(1+3\lambda=4+2\mu\), \(1-\lambda=0\), \(-1=-1+3\mu\)', 1), (r'\(\lambda=1\), \(\mu=0\): point \((4,0,-1)\)', 1.5), (r'Direction of the given line: \(\dfrac{x-1}{-2}=\dfrac{y-7}3=\dfrac z1\), i.e. \(-2\hat i+3\hat j+\hat k\)', 1), (r'\(\vec r=4\hat i-\hat k+t(-2\hat i+3\hat j+\hat k)\); \(\dfrac{x-4}{-2}=\dfrac y3=\dfrac{z+1}1\)', 1.5)],
  model=r'The \(y\)-coordinates give \(\lambda=1\) and the \(z\)-coordinates \(\mu=0\); both lines pass through \((4,0,-1)\). Rewriting \(7-y\) as \(-(y-7)\) gives direction ratios \(-2,3,1\).')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
