from lib import Paper
P = Paper(2026, '65/4/3')
q, same = P.q, P.same
# Set 3 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 302, 'domain-range', 1, r'A graph runs only for \(-1\le x\le1\), falling from \((-1,\pi)\) through \(\left(0,\dfrac\pi2\right)\) to \((1,0)\). It is the graph of',
  [r'\(y=\cos^{-1}x\)', r'\(y=\sec^{-1}x\)', r'\(y=\sin^{-1}x\)', r'\(y=\tan^{-1}x\)'], 'A',
  model=r'Domain \([-1,1]\), range \([0,\pi]\), decreasing, with \(\cos^{-1}0=\dfrac\pi2\): this is \(\cos^{-1}x\).')
q(2, 303, 'transpose', 1, r"\(A=[a_{ij}]\) is \(2\times2\) with \(a_{ij}=\dfrac{(i+2j)^2}3\). Find \(A'\).",
  [r'\(\begin{bmatrix}12&\frac{25}3\\\frac{16}3&3\end{bmatrix}\)', r'\(\begin{bmatrix}12&\frac{16}3\\\frac{25}3&3\end{bmatrix}\)', r'\(\begin{bmatrix}3&\frac{25}3\\\frac{16}3&12\end{bmatrix}\)', r'\(\begin{bmatrix}3&\frac{16}3\\\frac{25}3&12\end{bmatrix}\)'], 'D',
  model=r"\(a_{11}=3\), \(a_{12}=\dfrac{25}3\), \(a_{21}=\dfrac{16}3\), \(a_{22}=12\). Transposing swaps \(a_{12}\) and \(a_{21}\): \(A'=\begin{bmatrix}3&\frac{16}3\\\frac{25}3&12\end{bmatrix}\).")
same(R('Q8'), 'Q3')
same(R('Q11'), 'Q4')
same(R('Q7'), 'Q5')
q(6, 306, 'rate', 1, r'Sand is poured into a cylindrical tank of radius 10 m at \(314\ \text{m}^3/\text{h}\). How fast does the height of the sand rise? (Take \(\pi=3.14\).)',
  ['1.1 m/h', '1 m/h', r'\(\pi\) m/h', r'\(\dfrac\pi2\) m/h'], 'B',
  model=r'\(V=\pi r^2h=100\pi h\), so \(\dfrac{dV}{dt}=100\pi\dfrac{dh}{dt}\). Then \(\dfrac{dh}{dt}=\dfrac{314}{100\times3.14}=1\) m/h.')
same(R('Q3'), 'Q7')
same(R('Q4'), 'Q8')
same(R('Q5'), 'Q9')
same(R('Q9'), 'Q10')
same(R('Q10'), 'Q11')
q(12, 309, 'order-degree', 1, r'Find (order + degree) of \(y=x\dfrac{dy}{dx}+3\left[2-\left(\dfrac{dy}{dx}\right)^2\right]\).',
  ['not defined', '3', '1', '2'], 'B',
  model=r'Only the first derivative appears (order 1), and its highest power is 2 (degree 2). Sum 3.')
same(R('Q15'), 'Q13')
same(R('Q17'), 'Q14')
same(R('Q16'), 'Q15')
same(R('Q13'), 'Q16')
same(R('Q14'), 'Q17')
q(18, 313, 'independent', 1, r'An item is available in shops A, B and C with probabilities \(\dfrac45\), \(\dfrac34\) and \(\dfrac23\), independently. A buyer visits all three. Find the probability that the item is available in at least one shop.',
  [r'\(\dfrac{59}{60}\)', '1', r'\(\dfrac1{60}\)', r'\(\dfrac9{60}\)'], 'A',
  model=r'Not available anywhere: \(\dfrac15\cdot\dfrac14\cdot\dfrac13=\dfrac1{60}\). So at least one: \(\dfrac{59}{60}\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q22 (a)'), 'Q21 (a)')
same(R('Q22 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q25 (a)'), 'Q22 (a)')
same(R('Q25 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'increasing', 2, r'Find the intervals on which \(f(x)=\dfrac x3+\dfrac3x\), \(x\ne0\), is increasing.',
  scheme=[(r'\(f^{\prime}(x)=\dfrac13-\dfrac3{x^2}=\dfrac{x^2-9}{3x^2}\)', 1), (r'\(f^{\prime}>0\iff x^2>9\): increasing on \((-\infty,-3)\) and \((3,\infty)\)', 1)],
  model=r'\(3x^2>0\) for \(x\ne0\), so the sign of \(f^{\prime}\) is the sign of \(x^2-9\). \(f\) increases for \(|x|>3\) and decreases on \((-3,0)\) and \((0,3)\).')
q(24, 310, 'basics', 2, r'In parallelogram \(PQRS\), \(\vec{PQ}=2\hat i+3\hat j+\hat k\) and \(\vec{QR}=\hat i-2\hat j+\hat k\). Find unit vectors along the diagonals \(\vec{PR}\) and \(\vec{SQ}\).',
  scheme=[(r'\(\vec{PR}=\vec{PQ}+\vec{QR}=3\hat i+\hat j+2\hat k\); unit vector \(\dfrac1{\sqrt{14}}(3\hat i+\hat j+2\hat k)\)', 1), (r'\(\vec{SQ}=\vec{PQ}-\vec{PS}=\vec{PQ}-\vec{QR}=\hat i+5\hat j\); unit vector \(\dfrac1{\sqrt{26}}(\hat i+5\hat j)\)', 1)],
  model=r'\(\vec{PS}=\vec{QR}\) in a parallelogram. So \(\vec{PR}=3\hat i+\hat j+2\hat k\) (length \(\sqrt{14}\)) and \(\vec{SQ}=\hat i+5\hat j\) (length \(\sqrt{26}\)).')
same(R('Q21'), 'Q25')

same(R('Q30 (a)'), 'Q26 (a)')
same(R('Q30 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 303, 'operations', 3, r'\(A=\begin{bmatrix}2&0&1\\2&1&3\\1&-1&0\end{bmatrix}\). Compute \(A^2-5A+4I\).',
  scheme=[(r'\(A^2=\begin{bmatrix}5&-1&2\\9&-2&5\\0&-1&-2\end{bmatrix}\)', 1.5), (r'\(A^2-5A+4I=\begin{bmatrix}-1&-1&-3\\-1&-3&-10\\-5&4&2\end{bmatrix}\)', 1.5)],
  model=r'Multiply row by column for \(A^2\), then subtract \(5A=\begin{bmatrix}10&0&5\\10&5&15\\5&-5&0\end{bmatrix}\) and add \(4I\).')
same(R('Q31'), 'Q28')
q(29, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=20x+10y\) subject to \(x+2y\le28\), \(3x+y\le24\), \(x\ge2\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((2,0)\), \((8,0)\), \((4,12)\), \((2,13)\)', 1.5), (r'\(Z\): 40, 160, 200, 170', 1), (r'Maximum 200 at \((4,12)\)', 0.5)],
  model=r'\(x+2y=28\) and \(3x+y=24\) meet at \((4,12)\). The corner values are 40, 160, 200 and 170, so the maximum is 200 at \((4,12)\).')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q28 (a)'), 'Q31 (a)')
same(R('Q28 (b) (OR)'), 'Q31 (b) (OR)')

same(R('Q32 (a)'), 'Q32 (a)')
same(R('Q32 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area bounded by \(y=5x+4\), \(y=0\), \(x=-1\) and \(x=1\).',
  scheme=[(r'Sketch: the line cuts the \(x\)-axis at \(x=-\dfrac45\); below the axis on \(\left[-1,-\dfrac45\right]\)', 1), (r'Area \(=\left|\displaystyle\int_{-1}^{-4/5}(5x+4)\,dx\right|+\int_{-4/5}^1(5x+4)\,dx\)', 1), (r'\(=\dfrac1{10}+\dfrac{81}{10}\)', 2), (r'\(=\dfrac{41}5\) square units', 1)],
  model=r'Using \(\displaystyle\int(5x+4)\,dx=\frac{(5x+4)^2}{10}\): the small triangle below the axis has area \(\dfrac1{10}\) and the part above has \(\dfrac{81}{10}\). Total \(\dfrac{82}{10}=\dfrac{41}5\).')
same(R('Q34 (a)'), 'Q34 (a)')
same(R('Q34 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 311, 'line', 5, r'Find the length of the perpendicular from \(P(1,2,3)\) to the line \(\dfrac{x-6}3=\dfrac{y-7}2=\dfrac{z-7}{-2}\), and the equation of the perpendicular through \(P\) and its foot.',
  scheme=[(r'General point \(Q(6+3\lambda,\,7+2\lambda,\,7-2\lambda)\); \(\vec{PQ}=(5+3\lambda,\,5+2\lambda,\,4-2\lambda)\)', 1), (r'\(\vec{PQ}\cdot(3,2,-2)=17+17\lambda=0\Rightarrow\lambda=-1\); foot \((3,5,9)\)', 2), (r'\(PQ=\sqrt{4+9+36}=7\)', 1), (r'Perpendicular: \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}6\)', 1)],
  model=r'With \(\lambda=-1\), the foot is \((3,5,9)\) and \(\vec{PQ}=(2,3,6)\), of length 7 units. The perpendicular line is \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}6\).')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
