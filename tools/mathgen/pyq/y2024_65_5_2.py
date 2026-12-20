from lib import Paper
P = Paper(2024, '65/5/2')
q, same = P.q, P.same
# Set 2 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

same(R('Q8'), 'Q1')
q(2, 304, 'properties', 1, r'\(A\) is a square matrix of order 2 with \(|A|=-2\). Then \(|5A^{\prime}|\) is',
  [r'\(-50\)', r'\(-10\)', r'\(10\)', r'\(50\)'], 'A',
  model=r'\(|5A^{\prime}|=5^2|A^{\prime}|=25|A|=-50\).')
same(R('Q9'), 'Q3')
same(R('Q10'), 'Q4')
q(5, 303, 'operations', 1, r'The product \(PQ\) is a diagonal matrix. If \(Q\) has order \(3\times2\), the order of \(P\) is',
  [r'\(2\times2\)', r'\(3\times3\)', r'\(2\times3\)', r'\(3\times2\)'], 'C',
  model=r'A diagonal matrix is square. \(P\) must have 3 columns to multiply \(Q\), and \(PQ\) then has as many rows as \(P\) and 2 columns, so \(P\) is \(2\times3\).')
same(R('Q1'), 'Q6')
q(7, 305, 'implicit', 1, r'If \(\sin(xy)=1\), then \(\dfrac{dy}{dx}\) is',
  [r'\(\dfrac xy\)', r'\(-\dfrac xy\)', r'\(\dfrac yx\)', r'\(-\dfrac yx\)'], 'D',
  model=r'\(\sin(xy)=1\) means \(xy\) is a constant, so \(y+x\dfrac{dy}{dx}=0\) and \(\dfrac{dy}{dx}=-\dfrac yx\).')
same(R('Q4'), 'Q8')
same(R('Q6'), 'Q9')
same(R('Q3'), 'Q10')
q(11, 307, 'substitution', 1, r'The value of \(\displaystyle\int_{\pi/4}^{\pi/2}\cot\theta\operatorname{cosec}^2\theta\,d\theta\) is',
  [r'\(\dfrac12\)', r'\(-\dfrac12\)', r'\(0\)', r'\(-\dfrac\pi8\)'], 'A',
  model=r'Put \(t=\cot\theta\), \(dt=-\operatorname{cosec}^2\theta\,d\theta\); \(t\) runs from 1 to 0: \(\displaystyle\int_0^1t\,dt=\dfrac12\).')
q(12, 307, 'standard', 1, r'\(\displaystyle\int\frac{dx}{\sqrt{9-4x^2}}\) equals',
  [r'\(\dfrac16\sin^{-1}\left(\dfrac{2x}3\right)+c\)', r'\(\dfrac12\sin^{-1}\left(\dfrac{2x}3\right)+c\)', r'\(\sin^{-1}\left(\dfrac{2x}3\right)+c\)', r'\(\dfrac32\sin^{-1}\left(\dfrac{2x}3\right)+c\)'], 'B',
  model=r'\(\sqrt{9-4x^2}=2\sqrt{\frac94-x^2}\), so the integral is \(\dfrac12\sin^{-1}\dfrac x{3/2}+c\).')
q(13, 308, 'area-curve', 1, r'The area of the region bounded by the curve \(y^2=4x\) and the line \(x=1\) is',
  [r'\(\dfrac43\)', r'\(\dfrac83\)', r'\(\dfrac{64}3\)', r'\(\dfrac{32}3\)'], 'B',
  model=r'The region is symmetric about the \(x\)-axis: \(2\displaystyle\int_0^12\sqrt x\,dx=\dfrac83\).')
q(14, 309, 'separable', 1, r'The general solution of \(\dfrac{dy}{dx}=e^{x+y}\) is',
  [r'\(e^x+e^{-y}=c\)', r'\(e^{-x}+e^{-y}=c\)', r'\(e^{x+y}=c\)', r'\(2e^{x+y}=c\)'], 'A',
  model=r'\(e^{-y}dy=e^xdx\Rightarrow-e^{-y}=e^x+k\Rightarrow e^x+e^{-y}=c\).')
same(R('Q16'), 'Q15')
same(R('Q17'), 'Q16')
same(R('Q18'), 'Q17')
same(R('Q15'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

q(21, 302, 'principal-value', 2, r'If \(a=\sin^{-1}\left(\dfrac{\sqrt2}2\right)+\cos^{-1}\left(-\dfrac12\right)\) and \(b=\tan^{-1}(\sqrt3)-\cot^{-1}\left(-\dfrac1{\sqrt3}\right)\), find \(a+b\).',
  scheme=[(r'\(a=\dfrac\pi4+\dfrac{2\pi}3=\dfrac{11\pi}{12}\)', 0.5), (r'\(b=\dfrac\pi3-\dfrac{2\pi}3=-\dfrac\pi3\)', 1), (r'\(a+b=\dfrac{11\pi}{12}-\dfrac{4\pi}{12}=\dfrac{7\pi}{12}\)', 0.5)],
  model=r'Principal values: \(\cos^{-1}(-\frac12)=\frac{2\pi}3\) and \(\cot^{-1}(-\frac1{\sqrt3})=\frac{2\pi}3\) (range \((0,\pi)\)).')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'rate', 2, r'Sand pours from a pipe at 15 cm³/min and forms a cone whose height is always one-third of the radius of its base. How fast is the height increasing when the height is 4 cm?',
  scheme=[(r'\(r=3h\Rightarrow V=\dfrac13\pi(3h)^2h=3\pi h^3\)', 1), (r'\(\dfrac{dV}{dt}=9\pi h^2\dfrac{dh}{dt}\Rightarrow15=144\pi\dfrac{dh}{dt}\Rightarrow\dfrac{dh}{dt}=\dfrac5{48\pi}\) cm/min', 1)],
  model=r'Write the volume in terms of \(h\) alone, then differentiate with respect to time.')
same(R('Q25'), 'Q24')
same(R('Q22 (a)'), 'Q25 (a)')
same(R('Q22 (b) (OR)'), 'Q25 (b) (OR)')
same(R('Q29 (a)'), 'Q26 (a)')
same(R('Q29 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 305, 'continuity', 3, r'Find \(a\) and \(b\) so that \(f(x)=ax+b\) for \(x>-1\) and \(f(x)=bx^2-3\) for \(x\le-1\) is differentiable for all \(x\).',
  scheme=[(r'Continuity at \(-1\): \(-a+b=b-3\Rightarrow a=3\)', 1), (r'Differentiability: RHD \(=a\), LHD \(=2b(-1)=-2b\Rightarrow a=-2b\)', 1.5), (r'\(a=3,\ b=-\dfrac32\)', 0.5)],
  model=r'Away from \(-1\) both pieces are polynomials. At \(-1\) match the values and the slopes.')
same(R('Q26 (a)'), 'Q28 (a)')
same(R('Q26 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q28 (a)'), 'Q29 (a)')
same(R('Q28 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 310, 'cross', 3, r'Given \(\vec a=2\hat i-\hat j+\hat k\), \(\vec b=3\hat i-\hat k\) and \(\vec c=2\hat i+\hat j-2\hat k\), find a vector \(\vec d\) perpendicular to both \(\vec a\) and \(\vec b\) with \(\vec c\cdot\vec d=3\).',
  scheme=[(r'\(\vec a\times\vec b=\hat i+5\hat j+3\hat k\), so \(\vec d=\lambda(\hat i+5\hat j+3\hat k)\)', 1.5), (r'\(\vec c\cdot\vec d=\lambda(2+5-6)=\lambda=3\)', 1), (r'\(\vec d=3\hat i+15\hat j+9\hat k\)', 0.5)],
  model=r'A vector perpendicular to both is parallel to \(\vec a\times\vec b\); the dot-product condition fixes the multiple.')
q(31, 313, 'bayes', 3, r'Bag I has 3 red and 4 black balls; Bag II has 5 red and 2 black balls. Two balls are moved at random from Bag I to Bag II, and then one ball is drawn from Bag II. Find the probability that it is red.',
  scheme=[(r'Transfers: both red \(\dfrac3{21}\), one of each \(\dfrac{12}{21}\), both black \(\dfrac6{21}\)', 1), (r'Then \(P(\text{red})=\dfrac7{9},\ \dfrac69,\ \dfrac59\) respectively', 1), (r'\(P=\dfrac{3\cdot7+12\cdot6+6\cdot5}{21\cdot9}=\dfrac{123}{189}=\dfrac{41}{63}\)', 1)],
  model=r'Total probability over the three possible transfers; Bag II has 9 balls after the move.')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q32 (a)'), 'Q33 (a)')
same(R('Q32 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q33'), 'Q34')
q(35, 312, 'corner-point', 5, r'Solve graphically: maximise \(Z=300x+600y\) subject to \(x+2y\le12\), \(2x+y\le12\), \(x+\dfrac54y\ge5\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((5,0)\), \((6,0)\), \((4,4)\), \((0,6)\), \((0,4)\)', 2), (r'\(Z=1500,\ 1800,\ 3600,\ 3600,\ 2400\)', 2), (r'Maximum \(Z=3600\) at \((4,4)\) and \((0,6)\), so at every point of the segment joining them', 1)],
  model=r'The objective is parallel to \(x+2y=12\), so the maximum is reached along that whole edge.')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
