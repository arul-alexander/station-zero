from lib import Paper
P = Paper(2024, '65/4/2')
q, same = P.q, P.same
# Set 2 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

same(R('Q15'), 'Q1')
same(R('Q16'), 'Q2')
same(R('Q17'), 'Q3')
q(4, 304, 'value', 1, r'For \(A=[a_{ij}]=\begin{bmatrix}2&-1&5\\1&3&2\\5&0&4\end{bmatrix}\), \(c_{ij}\) is the cofactor of \(a_{ij}\). The value of \(a_{21}c_{11}+a_{22}c_{12}+a_{23}c_{13}\) is',
  [r'\(-57\)', r'\(0\)', r'\(9\)', r'\(57\)'], 'B',
  model=r'Elements of row 2 multiplied by the cofactors of row 1 always add up to 0.')
q(5, 303, 'operations', 1, r'If \(A=\begin{bmatrix}1&3\\3&4\end{bmatrix}\) and \(A^2-kA-5I=O\), then \(k\) is',
  [r'\(3\)', r'\(5\)', r'\(7\)', r'\(9\)'], 'B',
  model=r'\(A^2=\begin{bmatrix}10&15\\15&25\end{bmatrix}\). Comparing the (1,2) entries: \(15-3k=0\Rightarrow k=5\); the diagonal checks: \(10-5-5=0\), \(25-20-5=0\).')
q(6, 305, 'implicit', 1, r'If \(e^{x^2y}=c\), then \(\dfrac{dy}{dx}\) is',
  [r'\(\dfrac{xe^{x^2y}}{2y}\)', r'\(\dfrac{-2y}x\)', r'\(\dfrac{2y}x\)', r'\(\dfrac x{2y}\)'], 'B',
  model=r'Take logs: \(x^2y=\log c\). Then \(2xy+x^2\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac{2y}x\).')
q(7, 305, 'continuity', 1, r'The value of \(c\) that makes \(f(x)=x^2-c^2\) for \(x<4\) and \(f(x)=cx+20\) for \(x\ge4\) continuous for all real \(x\) is',
  [r'\(-2\)', r'\(-1\)', r'\(0\)', r'\(2\)'], 'A',
  model=r'At \(x=4\): \(16-c^2=4c+20\Rightarrow c^2+4c+4=0\Rightarrow c=-2\).')
q(8, 307, 'definite', 1, r'The value of \(\displaystyle\int_{-1}^1|x|\,dx\) is',
  [r'\(-2\)', r'\(-1\)', r'\(1\)', r'\(2\)'], 'C',
  model=r'\(|x|\) is even: \(2\displaystyle\int_0^1x\,dx=1\).')
q(9, 309, 'order-degree', 1, r'How many arbitrary constants are there in the particular solution of \(\log\left(\dfrac{dy}{dx}\right)=3x+4y\), \(y(0)=0\)?',
  [r'\(2\)', r'\(1\)', r'\(0\)', r'\(3\)'], 'C',
  model=r'A particular solution has every constant fixed by the given condition, so it has none.')
same(R('Q1'), 'Q10')
same(R('Q3'), 'Q11')
same(R('Q2'), 'Q12')
same(R('Q10'), 'Q13')
q(14, 310, 'dot', 1, r'A vector perpendicular to the line \(\vec r=\hat i+\hat j-\hat k+\lambda(3\hat i-\hat j)\) is',
  [r'\(5\hat i+\hat j+6\hat k\)', r'\(\hat i+3\hat j+5\hat k\)', r'\(2\hat i-2\hat j\)', r'\(9\hat i-3\hat j\)'], 'B',
  model=r'The line is parallel to \(3\hat i-\hat j\). Only \((1,3,5)\cdot(3,-1,0)=3-3=0\).')
same(R('Q12'), 'Q15')
same(R('Q13'), 'Q16')
same(R('Q11'), 'Q17')
same(R('Q18'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q24'), 'Q21')
same(R('Q21 (a)'), 'Q22 (a)')
same(R('Q21 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'increasing', 2, r'Show that \(f(x)=\dfrac{4\sin x}{2+\cos x}-x\) is an increasing function of \(x\) on \(\left[0,\dfrac\pi2\right]\).',
  scheme=[(r'\(f^{\prime}(x)=\dfrac{4\cos x(2+\cos x)+4\sin^2x}{(2+\cos x)^2}-1=\dfrac{8\cos x+4}{(2+\cos x)^2}-1\)', 1), (r'\(=\dfrac{\cos x(4-\cos x)}{(2+\cos x)^2}\ge0\) on \(\left[0,\dfrac\pi2\right]\), so \(f\) is increasing', 1)],
  model=r'Simplify the derivative to \(\dfrac{\cos x(4-\cos x)}{(2+\cos x)^2}\); both factors are non-negative on the interval.')
same(R('Q22 (a)'), 'Q24 (a)')
same(R('Q22 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 307, 'properties', 2, r'Evaluate \(\displaystyle\int_{-1/2}^{1/2}\cos x\log\left(\frac{1+x}{1-x}\right)dx\).',
  scheme=[(r'\(f(-x)=\cos x\log\dfrac{1-x}{1+x}=-f(x)\): odd function', 1.5), (r'Integral over \(\left[-\dfrac12,\dfrac12\right]\) is \(0\)', 0.5)],
  model=r'\(\cos x\) is even and \(\log\frac{1+x}{1-x}\) is odd, so the integrand is odd.')
q(26, 305, 'log-diff', 3, r'Given \(x^y+y^x=a^b\), where \(a\) and \(b\) are positive constants, find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(u=x^y\): \(\dfrac{du}{dx}=x^y\left(\dfrac yx+\log x\,\dfrac{dy}{dx}\right)\)', 1), (r'\(v=y^x\): \(\dfrac{dv}{dx}=y^x\left(\log y+\dfrac xy\dfrac{dy}{dx}\right)\)', 1), (r'\(\dfrac{du}{dx}+\dfrac{dv}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac{yx^{y-1}+y^x\log y}{x^y\log x+xy^{x-1}}\)', 1)],
  model=r'Differentiate each power by logarithms; the right side is a constant, so the sum of derivatives is 0.')
same(R('Q29 (a)'), 'Q27 (a)')
same(R('Q29 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{2x+3}{x^2(x+3)}\,dx\).',
  scheme=[(r'\(\dfrac{2x+3}{x^2(x+3)}=\dfrac Ax+\dfrac B{x^2}+\dfrac C{x+3}\): \(A=\dfrac13\), \(B=1\), \(C=-\dfrac13\)', 1.5), (r'\(=\dfrac13\log|x|-\dfrac1x-\dfrac13\log|x+3|+C\)', 1.5)],
  model=r'Repeated factor \(x^2\) needs both \(\frac Ax\) and \(\frac B{x^2}\).')
same(R('Q31 (a)'), 'Q29 (a)')
same(R('Q31 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=x+3y\) subject to \(x+2y\le200\), \(x+y\le150\), \(y\le75\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((150,0)\), \((100,50)\), \((50,75)\), \((0,75)\)', 1.5), (r'\(Z=0,\ 150,\ 250,\ 275,\ 225\)', 1), (r'Maximum \(Z=275\) at \((50,75)\)', 0.5)],
  model=r'\(x+2y=200\) meets \(y=75\) at \((50,75)\) and \(x+y=150\) at \((100,50)\). The largest corner value is 275.')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q33 (a)'), 'Q32 (a)')
same(R('Q33 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 304, 'linear-system', 5, r'Use the product \(\begin{bmatrix}1&2&-3\\3&2&-2\\2&-1&1\end{bmatrix}\begin{bmatrix}0&1&2\\-7&7&-7\\-7&5&-4\end{bmatrix}\) to solve \(x+2y-3z=6\), \(3x+2y-2z=3\), \(2x-y+z=2\).',
  scheme=[(r'Product \(=7I\), so \(A^{-1}=\dfrac17\begin{bmatrix}0&1&2\\-7&7&-7\\-7&5&-4\end{bmatrix}\) for \(A=\begin{bmatrix}1&2&-3\\3&2&-2\\2&-1&1\end{bmatrix}\)', 2), (r'\(X=A^{-1}B=\dfrac17\begin{bmatrix}0+3+4\\-42+21-14\\-42+15-8\end{bmatrix}\)', 2), (r'\(x=1,\ y=-5,\ z=-5\)', 1)],
  model=r'\(AB=7I\) means \(A^{-1}=\frac17B\); the system is \(AX=\begin{bmatrix}6\\3\\2\end{bmatrix}\).')
same(R('Q32 (a)'), 'Q35 (a)')
same(R('Q32 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
