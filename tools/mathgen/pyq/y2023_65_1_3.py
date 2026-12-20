from lib import Paper
P = Paper(2023, '65/1/3')
q, same = P.q, P.same
# Set 3 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

same(R('Q10'), 'Q1')
q(2, 311, 'direction', 1, r'The direction ratios of a line parallel to the \(z\)-axis are',
  [r'\(\langle1,1,0\rangle\)', r'\(\langle1,1,1\rangle\)', r'\(\langle0,0,0\rangle\)', r'\(\langle0,0,1\rangle\)'], 'D',
  model=r'A line parallel to the \(z\)-axis has direction \(\hat k\): \(\langle0,0,1\rangle\).')
q(3, 313, 'independent', 1, r'Ashima hits a target 2 times out of 3. She tries to hit the target twice. The probability that she misses exactly once is',
  [r'\(\dfrac23\)', r'\(\dfrac13\)', r'\(\dfrac49\)', r'\(\dfrac19\)'], 'C',
  model=r'Hit then miss or miss then hit: \(2\cdot\dfrac23\cdot\dfrac13=\dfrac49\).')
q(4, 305, 'continuity', 1, r'The function \(f(x)=|x|-x\) is',
  [r'continuous but not differentiable at \(x=0\)', r'continuous and differentiable at \(x=0\)', r'neither continuous nor differentiable at \(x=0\)', r'differentiable but not continuous at \(x=0\)'], 'A',
  model=r'\(f\) is \(0\) for \(x\ge0\) and \(-2x\) for \(x<0\): continuous, with one-sided slopes \(0\) and \(-2\) at \(0\).')
same(R('Q14'), 'Q5')
same(R('Q15'), 'Q6')
same(R('Q16'), 'Q7')
same(R('Q17'), 'Q8')
same(R('Q18'), 'Q9')
same(R('Q1'), 'Q10')
q(11, 304, 'value', 1, r'If \(\begin{bmatrix}x&2\\3&x-1\end{bmatrix}\) is singular, the product of all possible values of \(x\) is',
  [r'\(6\)', r'\(-6\)', r'\(0\)', r'\(-7\)'], 'B',
  model=r'\(x(x-1)-6=0\Rightarrow x^2-x-6=0\); the product of the roots is \(-6\).')
same(R('Q3'), 'Q12')
same(R('Q4'), 'Q13')
q(14, 307, 'standard', 1, r'A primitive of \(\dfrac2{1+\cos2x}\) is',
  [r'\(\sec^2x\)', r'\(2\sec^2x\tan x\)', r'\(\tan x\)', r'\(-\cot x\)'], 'C',
  model=r'\(1+\cos2x=2\cos^2x\), so the integrand is \(\sec^2x\), whose primitive is \(\tan x\).')
same(R('Q6'), 'Q15')
same(R('Q7'), 'Q16')
same(R('Q8'), 'Q17')
q(18, 310, 'dot', 1, r'For what value of \(\lambda\) is the projection of \(\hat i+\lambda\hat j\) on \(\hat i-\hat j\) equal to \(\sqrt2\)?',
  [r'\(-1\)', r'\(1\)', r'\(0\)', r'\(3\)'], 'A',
  model=r'Projection \(=\dfrac{1-\lambda}{\sqrt2}=\sqrt2\Rightarrow\lambda=-1\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

q(21, 306, 'maxima-minima', 2, r'The product of two positive numbers is 9. Find the numbers so that the sum of their squares is minimum.',
  scheme=[(r'\(y=\dfrac9x\), \(S=x^2+\dfrac{81}{x^2}\); \(S^{\prime}=2x-\dfrac{162}{x^3}=0\Rightarrow x^4=81\Rightarrow x=3\)', 1), (r'\(S^{\prime\prime}=2+\dfrac{486}{x^4}>0\): minimum; numbers \(3\) and \(3\)', 1)],
  model=r'Write the sum in one variable and use the second derivative test.')
same(R('Q21 (a)'), 'Q22 (a)')
same(R('Q21 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q22'), 'Q23')
same(R('Q23 (a)'), 'Q24 (a)')
same(R('Q23 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 305, 'parametric', 2, r'If \(x=\sqrt{a^{\tan^{-1}t}}\) and \(y=\sqrt{a^{\cot^{-1}t}}\), show that \(x\dfrac{dy}{dx}+y=0\).',
  scheme=[(r'\(xy=\sqrt{a^{\tan^{-1}t+\cot^{-1}t}}=\sqrt{a^{\pi/2}}\), a constant', 1), (r'Differentiate \(xy=\) constant: \(x\dfrac{dy}{dx}+y=0\)', 1)],
  model=r'Since \(\tan^{-1}t+\cot^{-1}t=\dfrac\pi2\), the product \(xy\) is constant.')
same(R('Q31 (a)'), 'Q26 (a)')
same(R('Q31 (b) (OR)'), 'Q26 (b) (OR)')
same(R('Q26'), 'Q27')
q(28, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^2}{(x^2+4)(x^2+9)}\,dx\).',
  scheme=[(r'Put \(x^2=y\): \(\dfrac y{(y+4)(y+9)}=-\dfrac45\cdot\dfrac1{y+4}+\dfrac95\cdot\dfrac1{y+9}\)', 1.5), (r'\(=-\dfrac25\tan^{-1}\dfrac x2+\dfrac35\tan^{-1}\dfrac x3+C\)', 1.5)],
  model=r'Treat \(x^2\) as one variable for the partial fractions, then integrate each part as an inverse tangent.')
q('29a', 309, 'linear', 3, r'Find the general solution of \(\dfrac{dy}{dx}-\dfrac{2y}x=\sin\dfrac1x\).',
  scheme=[(r'I.F. \(=e^{-\int\frac2xdx}=\dfrac1{x^2}\)', 1), (r'\(\dfrac y{x^2}=\displaystyle\int\frac1{x^2}\sin\frac1x\,dx\); with \(t=\dfrac1x\): \(=-\int\sin t\,dt=\cos\frac1x\)', 1.5), (r'\(y=x^2\cos\dfrac1x+Cx^2\)', 0.5)],
  model=r'Linear equation with integrating factor \(x^{-2}\); the remaining integral is a direct substitution \(t=1/x\).')
q('29b', 309, 'separable', 3, r'Find the particular solution of \(\dfrac{dy}{dx}=\sin(x+y)+\sin(x-y)\), given \(y=0\) when \(x=\dfrac\pi4\).',
  scheme=[(r'\(\sin(x+y)+\sin(x-y)=2\sin x\cos y\Rightarrow\sec y\,dy=2\sin x\,dx\)', 1), (r'\(\log|\sec y+\tan y|=-2\cos x+C\)', 1), (r'\(x=\dfrac\pi4,\ y=0\Rightarrow C=\sqrt2\): \(\log|\sec y+\tan y|=\sqrt2-2\cos x\)', 1)],
  model=r'Combine the sines into a product; the variables then separate.')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=600x+400y\) subject to \(x+2y\le12\), \(2x+y\le12\), \(x+1.25y\ge5\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((5,0)\), \((6,0)\), \((4,4)\), \((0,6)\), \((0,4)\)', 1.5), (r'\(z=3000,\ 3600,\ 4000,\ 2400,\ 1600\)', 1), (r'Maximum \(z=4000\) at \((4,4)\)', 0.5)],
  model=r'The two upper constraints meet at \((4,4)\), which gives the largest value.')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q33 (a)'), 'Q32 (a)')
same(R('Q33 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q34 (a)'), 'Q33 (a)')
same(R('Q34 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 308, 'area-curve', 5, r'Using integration, find the area of the region bounded by the lines \(y=4x+5\), \(x+y=5\) and \(4y=x+5\).',
  scheme=[(r'Vertices \((-1,1)\), \((0,5)\), \((3,2)\); sketch', 1.5), (r'Area \(=\displaystyle\int_{-1}^0\left(4x+5-\frac{x+5}4\right)dx+\int_0^3\left(5-x-\frac{x+5}4\right)dx\)', 2), (r'\(=\dfrac{15}8+\dfrac{45}8=\dfrac{15}2\) sq units', 1.5)],
  model=r'Find the three vertices, then integrate the top line minus the bottom line, splitting at \(x=0\) where the top line changes.')
same(R('Q32'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
