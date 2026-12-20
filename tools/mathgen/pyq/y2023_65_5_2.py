from lib import Paper
P = Paper(2023, '65/5/2')
q, same = P.q, P.same
# Set 2 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

same(R('Q2'), 'Q1')
same(R('Q1'), 'Q2')
same(R('Q4'), 'Q3')
q(4, 303, 'operations', 1, r'\(A=[a_{ij}]\) is a square matrix of order 2 with \(a_{ij}=1\) when \(i\ne j\) and \(a_{ij}=0\) when \(i=j\). Then \(A^2\) is',
  [r'\(\begin{bmatrix}1&0\\1&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&1\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&1\\1&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\0&1\end{bmatrix}\)'], 'D',
  model=r'\(A=\begin{bmatrix}0&1\\1&0\end{bmatrix}\) swaps the two rows, so \(A^2=I\).')
q(5, 304, 'value', 1, r'The value of \(\begin{vmatrix}6&0&-1\\2&1&4\\1&1&3\end{vmatrix}\) is',
  [r'\(10\)', r'\(8\)', r'\(7\)', r'\(-7\)'], 'D',
  model=r'\(6(3-4)-0+(-1)(2-1)=-6-1=-7\).')
same(R('Q7'), 'Q6')
same(R('Q6'), 'Q7')
same(R('Q9'), 'Q8')
q(9, 305, 'continuity', 1, r'The function \(f(x)=x|x|\), \(x\in\mathbb R\), is differentiable',
  [r'only at \(x=0\)', r'only at \(x=1\)', r'in \(\mathbb R\)', r'in \(\mathbb R-\{0\}\)'], 'C',
  model=r'\(f(x)=x^2\) for \(x\ge0\) and \(-x^2\) for \(x<0\); both one-sided derivatives at 0 are 0, so \(f\) is differentiable everywhere.')
same(R('Q10'), 'Q10')
q(11, 307, 'definite', 1, r'The value of \(\displaystyle\int_0^{\pi/4}\sin2x\,dx\) is',
  [r'\(0\)', r'\(1\)', r'\(\dfrac12\)', r'\(-\dfrac12\)'], 'C',
  model=r'\(\left[-\dfrac{\cos2x}2\right]_0^{\pi/4}=0+\dfrac12=\dfrac12\).')
same(R('Q12'), 'Q12')
same(R('Q13'), 'Q13')
q(14, 310, 'dot', 1, r'A unit vector \(\hat a\) makes equal acute angles with the coordinate axes. The projection of \(\hat a\) on \(\vec b=5\hat i+7\hat j-\hat k\) is',
  [r'\(\dfrac{11}{15}\)', r'\(\dfrac{11}{5\sqrt3}\)', r'\(\dfrac45\)', r'\(\dfrac3{5\sqrt3}\)'], 'A',
  model=r'\(\hat a=\dfrac1{\sqrt3}(\hat i+\hat j+\hat k)\); projection \(=\dfrac{5+7-1}{\sqrt3\cdot\sqrt{75}}=\dfrac{11}{15}\).')
same(R('Q16'), 'Q15')
same(R('Q15'), 'Q16')
same(R('Q17'), 'Q17')
q(18, 313, 'independent', 1, r'\(A\) and \(B\) are independent with \(P(A)=\dfrac13\) and \(P(B)=\dfrac14\). Then \(P(B^{\prime}|A)\) is',
  [r'\(\dfrac14\)', r'\(\dfrac18\)', r'\(\dfrac34\)', r'\(1\)'], 'C',
  model=r'\(B^{\prime}\) is independent of \(A\), so \(P(B^{\prime}|A)=P(B^{\prime})=\dfrac34\).')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

q(21, 302, 'principal-value', 2, r'Draw the graph of the principal value branch of \(f(x)=\cos^{-1}x\).',
  scheme=[(r'Domain \([-1,1]\), range \([0,\pi]\); points \((-1,\pi)\), \((0,\frac\pi2)\), \((1,0)\)', 1), (r'Correct decreasing curve drawn', 1)],
  model=r'Reflect the graph of \(\cos x\) on \([0,\pi]\) in the line \(y=x\).')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q22 (a)'), 'Q23 (a)')
same(R('Q22 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q23'), 'Q24')
q(25, 311, 'line', 2, r'Find the angle between the lines \(\vec r=2\hat i-5\hat j+\hat k+\lambda(3\hat i+2\hat j+6\hat k)\) and \(\vec r=7\hat i-6\hat k+\mu(\hat i+2\hat j+2\hat k)\).',
  scheme=[(r'\(\cos\theta=\dfrac{3+4+12}{7\cdot3}=\dfrac{19}{21}\)', 1.5), (r'\(\theta=\cos^{-1}\dfrac{19}{21}\)', 0.5)],
  model=r'Use only the direction vectors of the two lines.')

q(26, 304, 'value', 3, r'Using determinants, find the area of \(\triangle PQR\) with \(P(3,1)\), \(Q(9,3)\), \(R(5,7)\). Also find the equation of line \(PQ\) using determinants.',
  scheme=[(r'Area \(=\dfrac12\left|3(3-7)+9(7-1)+5(1-3)\right|=16\) sq units', 1.5), (r'\(\begin{vmatrix}x&y&1\\3&1&1\\9&3&1\end{vmatrix}=0\Rightarrow-2x+6y=0\), i.e. \(x-3y=0\)', 1.5)],
  model=r'A point \((x,y)\) lies on \(PQ\) when the triangle it forms with \(P\) and \(Q\) has zero area.')
same(R('Q27 (a)'), 'Q27 (a)')
same(R('Q27 (b) (OR)'), 'Q27 (b) (OR)')
q('28a', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_{-\pi/4}^{\pi/4}\frac{\cos2x}{1+\cos2x}\,dx\).',
  scheme=[(r'\(\dfrac{\cos2x}{1+\cos2x}=1-\dfrac1{2\cos^2x}=1-\dfrac12\sec^2x\)', 1), (r'\(\left[x-\dfrac12\tan x\right]_{-\pi/4}^{\pi/4}\)', 1), (r'\(=\dfrac\pi2-1\)', 1)],
  model=r'Write \(1+\cos2x=2\cos^2x\).')
q('28b', 307, 'substitution', 3, r'Find \(\displaystyle\int e^{x^2}(x^5+2x^3)\,dx\).',
  scheme=[(r'Put \(x^2=t\): \(\dfrac12\displaystyle\int e^t(t^2+2t)\,dt\)', 1), (r'Form \(e^t(f+f^{\prime})\) with \(f=t^2\): \(\dfrac12t^2e^t\)', 1.5), (r'\(=\dfrac12x^4e^{x^2}+C\)', 0.5)],
  model=r'After \(t=x^2\) the bracket is \(t^2\) plus its derivative.')
q(29, 308, 'area-curve', 3, r'Using integration, find the area of the minor segment of the circle \(x^2+y^2=4\) cut off by the line \(x=1\).',
  scheme=[(r'Area \(=2\displaystyle\int_1^2\sqrt{4-x^2}\,dx\)', 1), (r'\(=2\left[\dfrac x2\sqrt{4-x^2}+2\sin^{-1}\dfrac x2\right]_1^2=2\left[\pi-\dfrac{\sqrt3}2-\dfrac\pi3\right]\)', 1.5), (r'\(=\dfrac{4\pi}3-\sqrt3\) sq units', 0.5)],
  model=r'The segment is symmetric about the \(x\)-axis; double the part above it.')
same(R('Q31'), 'Q30')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')

q(32, 307, 'properties', 5, r'Evaluate \(\displaystyle\int_0^\pi\frac x{1+\sin x}\,dx\).',
  scheme=[(r'\(I=\displaystyle\int_0^\pi\frac{\pi-x}{1+\sin x}dx\Rightarrow2I=\pi\int_0^\pi\frac{dx}{1+\sin x}\)', 2), (r'\(\dfrac1{1+\sin x}=\dfrac{1-\sin x}{\cos^2x}=\sec^2x-\sec x\tan x\)', 1.5), (r'\(\displaystyle\int_0^\pi\frac{dx}{1+\sin x}=\left[\tan x-\sec x\right]_0^\pi=2\), so \(I=\pi\)', 1.5)],
  model=r'Use \(\int_0^af(x)dx=\int_0^af(a-x)dx\) to remove the \(x\), then rationalise.')
same(R('Q32 (a)'), 'Q33 (a)')
same(R('Q32 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q35 (a)'), 'Q34 (a)')
same(R('Q35 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q34'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
