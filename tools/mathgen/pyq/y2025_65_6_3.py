from lib import Paper
P = Paper(2025, '65/6/3')
q, same = P.q, P.same
# Set 3 of series 6: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/6/1', pq)

same(R('Q7'), 'Q1')
q(2, 303, 'operations', 1, r'\(A=\begin{bmatrix}0&0&-5\\0&3&0\\4.3&0&0\end{bmatrix}\). Then \(A\) is a',
  ['skew-symmetric matrix', 'scalar matrix', 'diagonal matrix', 'square matrix'], 'D',
  model=r'It has a non-zero diagonal entry (so not skew-symmetric) and non-zero off-diagonal entries (so not diagonal or scalar). It is only a \(3\times3\) square matrix.')
q(3, 302, 'domain-range', 1, r'A graph shows a branch starting at \((1,0)\) and rising towards the asymptote \(y=\dfrac\pi2\), and a branch for \(x\le-1\) between \(y=\dfrac\pi2\) and \(y=\dfrac{3\pi}2\) (with further branches beyond). It depicts',
  [r'\(y=\sec^{-1}x\)', r'\(y=\sec x\)', r'\(y=\operatorname{cosec}^{-1}x\)', r'\(y=\operatorname{cosec}x\)'], 'A',
  model=r'The curve exists only for \(|x|\ge1\), takes the value 0 at \(x=1\) and never reaches \(\dfrac\pi2\): these are the branches of \(\sec^{-1}x\).')
same(R('Q5'), 'Q4')
same(R('Q1'), 'Q5')
same(R('Q4'), 'Q6')
same(R('Q8'), 'Q7')
same(R('Q6'), 'Q8')
q(9, 306, 'maxima-minima', 1, r'\(f(x)=x^x\) (\(x>0\)) has a critical point at',
  [r'\(x=e\)', r'\(x=e^{-1}\)', r'\(x=0\)', r'\(x=1\)'], 'B',
  model=r'\(f^{\prime}(x)=x^x(1+\log x)=0\Rightarrow\log x=-1\Rightarrow x=\dfrac1e\).')
same(R('Q13'), 'Q10')
same(R('Q14'), 'Q11')
q(12, 309, 'order-degree', 1, r'The order and degree of \(\left[\dfrac{d^2y}{dx^2}-1\right]^2=\dfrac{dy}{dx}\) are',
  ['2, 2', '2, not defined', '1, 2', '1, not defined'], 'A',
  model=r'The highest derivative is the second (order 2), and the equation is a polynomial in it with highest power 2 (degree 2).')
same(R('Q10'), 'Q13')
same(R('Q15'), 'Q14')
same(R('Q17'), 'Q15')
same(R('Q11'), 'Q16')
same(R('Q16'), 'Q17')
q(18, 313, 'independent', 1, r'A meeting is held only if members \(A\), \(B\) and \(C\) all attend. The probabilities that \(A\), \(B\), \(C\) do not turn up are 0.10, 0.20 and 0.05 (independently). The probability that the meeting is cancelled is',
  ['0.35', '0.316', '0.001', '0.65'], 'B',
  model=r'\(P(\text{all attend})=0.9\times0.8\times0.95=0.684\), so \(P(\text{cancelled})=1-0.684=0.316\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
same(R('Q24 (a)'), 'Q21 (a)')
same(R('Q24 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q21'), 'Q22')
q(23, 306, 'increasing', 2, r'Find the intervals on which \(f(x)=x+\dfrac1x\), \(x\ne0\), is increasing.',
  scheme=[(r"\(f^{\prime}(x)=1-\dfrac1{x^2}=\dfrac{(x-1)(x+1)}{x^2}\)", 1), (r"\(f^{\prime}>0\iff|x|>1\): increasing on \((-\infty,-1)\cup(1,\infty)\)", 1)],
  model=r"The sign of \(f^{\prime}\) is the sign of \(x^2-1\), positive for \(|x|>1\).")
same(R('Q22 (a)'), 'Q24 (a)')
same(R('Q22 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 311, 'angle', 2, r'Find the angle between the lines \(\dfrac{x-5}2=\dfrac{y+3}1=\dfrac{z-1}{-3}\) and \(\dfrac x3=\dfrac{y-1}2=\dfrac{z+5}{-1}\).',
  scheme=[(r'\(\cos\theta=\dfrac{|2\cdot3+1\cdot2+(-3)(-1)|}{\sqrt{14}\sqrt{14}}=\dfrac{11}{14}\)', 1.5), (r'\(\theta=\cos^{-1}\dfrac{11}{14}\)', 0.5)],
  model=r'Use the direction ratios \((2,1,-3)\) and \((3,2,-1)\): both have length \(\sqrt{14}\) and their dot product is 11.')
q(26, 303, 'operations', 3, r'Find \(x\) if \(\begin{bmatrix}1&x&1\end{bmatrix}\begin{bmatrix}1&3&2\\2&5&1\\15&3&2\end{bmatrix}\begin{bmatrix}1\\2\\x\end{bmatrix}=O\).',
  scheme=[(r'First product: \(\begin{bmatrix}16+2x&6+5x&4+x\end{bmatrix}\)', 1), (r'Then \(16+2x+2(6+5x)+x(4+x)=x^2+16x+28\)', 1), (r'\(x^2+16x+28=0\Rightarrow x=-2\) or \(x=-14\)', 1)],
  model=r'Multiply left to right to get a \(1\times1\) matrix \([x^2+16x+28]\), and set it to 0.')
same(R('Q30 (a)'), 'Q27 (a)')
same(R('Q30 (b) (OR)'), 'Q27 (b) (OR)')
same(R('Q29'), 'Q28')
same(R('Q28 (a)'), 'Q29 (a)')
same(R('Q28 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q27 (a)'), 'Q30 (a)')
same(R('Q27 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 313, 'bayes', 3, r'Bag I has 4 white and 5 black balls; Bag II has 6 white and 7 black balls. A ball is drawn at random from Bag I and moved to Bag II, and then a ball is drawn from Bag II. Find the probability that it is white.',
  scheme=[(r'Moved ball white (\(\tfrac49\)): Bag II has 7 W, 7 B, so \(P(W)=\tfrac7{14}\)', 1), (r'Moved ball black (\(\tfrac59\)): Bag II has 6 W, 8 B, so \(P(W)=\tfrac6{14}\)', 1), (r'\(P(W)=\dfrac49\cdot\dfrac12+\dfrac59\cdot\dfrac37=\dfrac{29}{63}\)', 1)],
  model=r'Total probability over the colour of the moved ball: \(\dfrac29+\dfrac{15}{63}=\dfrac{29}{63}\).')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the part of the ellipse \(\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1\) between the lines \(x=-\dfrac a2\) and \(x=\dfrac a2\).',
  scheme=[(r'Area \(=4\cdot\dfrac ba\displaystyle\int_0^{a/2}\sqrt{a^2-x^2}\,dx\) (symmetry)', 1.5), (r'\(=\dfrac{4b}a\left[\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}2\sin^{-1}\dfrac xa\right]_0^{a/2}\)', 1.5), (r'\(=\dfrac{4b}a\left(\dfrac{\sqrt3a^2}8+\dfrac{\pi a^2}{12}\right)=ab\left(\dfrac\pi3+\dfrac{\sqrt3}2\right)\)', 2)],
  model=r'Four symmetric pieces; the standard integral at \(x=\dfrac a2\) gives \(\dfrac{\sqrt3a^2}8+\dfrac{\pi a^2}{12}\).')
same(R('Q32 (a)'), 'Q34 (a)')
same(R('Q32 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 311, 'line', 5, r'Show that the line through \(A(0,-1,-1)\) and \(B(4,5,1)\) intersects the line through \(C(3,9,4)\) and \(D(-4,4,4)\).',
  scheme=[(r'\(AB:\ (4t,\,-1+6t,\,-1+2t)\); \(CD:\ (3-7s,\,9-5s,\,4)\)', 2), (r'\(z\): \(-1+2t=4\Rightarrow t=\dfrac52\); \(x\): \(10=3-7s\Rightarrow s=-1\)', 1.5), (r'\(y\): \(-1+15=14=9+5\) holds, so the lines meet at \((10,14,4)\)', 1.5)],
  model=r'Two of the coordinate equations fix \(t\) and \(s\); the third is then satisfied, so the lines intersect at \((10,14,4)\).')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
