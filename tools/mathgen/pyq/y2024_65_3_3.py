from lib import Paper
P = Paper(2024, '65/3/3')
q, same = P.q, P.same
# Set 3 of series 3: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

q(1, 304, 'properties', 1, r'The value of \(\begin{vmatrix}8&2&7\\12&3&5\\16&4&3\end{vmatrix}\) is',
  [r'\(0\)', r'\(2\)', r'\(7\)', r'\(-2\)'], 'A',
  model=r'Column 1 is 4 times column 2 (\(8=4\cdot2\), \(12=4\cdot3\), \(16=4\cdot4\)), so the determinant is 0.')
q(2, 305, 'second-derivative', 1, r'If \(y=\sin^{-1}x\), then \(\dfrac{d^2y}{dx^2}\) is',
  [r'\(\sec y\)', r'\(\sec y\tan y\)', r'\(\sec^2y\tan y\)', r'\(\tan^2y\sec y\)'], 'C',
  model=r'\(x=\sin y\Rightarrow\dfrac{dy}{dx}=\sec y\). Then \(\dfrac{d^2y}{dx^2}=\sec y\tan y\cdot\dfrac{dy}{dx}=\sec^2y\tan y\).')
same(R('Q15'), 'Q3')
same(R('Q16'), 'Q4')
same(R('Q17'), 'Q5')
same(R('Q18'), 'Q6')
same(R('Q1'), 'Q7')
q(8, 301, 'function-types', 1, r'\(f:\mathbb Z\to\mathbb Z\), \(f(x)=x^3-1\), where \(\mathbb Z\) is the set of integers, is',
  ['both one-one and onto', 'one-one but not onto', 'onto but not one-one', 'neither one-one nor onto'], 'B',
  model=r'\(x^3\) is one-one. But, for example, \(1=x^3-1\) needs \(x^3=2\), which has no integer solution, so \(f\) is not onto.')
same(R('Q3'), 'Q9')
same(R('Q4'), 'Q10')
q(11, 306, 'rate', 1, r'The rate of change of the surface area of a sphere with respect to its radius \(r\), when \(r=4\) cm, is',
  [r'\(64\pi\) cm\(^2\)/cm', r'\(48\pi\) cm\(^2\)/cm', r'\(32\pi\) cm\(^2\)/cm', r'\(16\pi\) cm\(^2\)/cm'], 'C',
  model=r'\(S=4\pi r^2\Rightarrow\dfrac{dS}{dr}=8\pi r=32\pi\) at \(r=4\).')
same(R('Q6'), 'Q12')
same(R('Q7'), 'Q13')
same(R('Q8'), 'Q14')
same(R('Q9'), 'Q15')
same(R('Q10'), 'Q16')
same(R('Q11'), 'Q17')
same(R('Q12'), 'Q18')
q(19, 310, 'dot', 1, r'Assertion (A): For any unit vector \(\vec a\), \(\vec a\cdot(-\vec a)=(-\vec a)\cdot\vec a=-1\).<br>Reason (R): The angle between \(\vec a\) and \(-\vec a\) is \(\dfrac\pi2\).',
  ans='C', ar=True,
  model=r'\(\vec a\cdot(-\vec a)=-|\vec a|^2=-1\), and the dot product is commutative, so A is true. The angle between \(\vec a\) and \(-\vec a\) is \(\pi\), not \(\dfrac\pi2\), so R is false.')
same(R('Q19'), 'Q20')

q(21, 310, 'dot', 2, r'\(\vec a\), \(\vec b\), \(\vec c\) are mutually perpendicular unit vectors. If \(\theta\) is the angle between \(\vec a\) and \(2\vec a+3\vec b+6\vec c\), find \(\cos\theta\).',
  scheme=[(r'\(\vec a\cdot(2\vec a+3\vec b+6\vec c)=2\); \(|2\vec a+3\vec b+6\vec c|=\sqrt{4+9+36}=7\)', 1.5), (r'\(\cos\theta=\dfrac27\)', 0.5)],
  model=r'Cross terms vanish because the vectors are mutually perpendicular unit vectors.')
q(22, 302, 'principal-value', 2, r'Evaluate \(\cot^2\left\{\operatorname{cosec}^{-1}3\right\}+\sin^2\left\{\cos^{-1}\left(\dfrac13\right)\right\}\).',
  scheme=[(r'\(\cot^2\theta=\operatorname{cosec}^2\theta-1=9-1=8\)', 1), (r'\(\sin^2\phi=1-\cos^2\phi=1-\dfrac19=\dfrac89\); total \(=\dfrac{80}9\)', 1)],
  model=r'Use \(\cot^2=\operatorname{cosec}^2-1\) and \(\sin^2=1-\cos^2\).')
same(R('Q22 (a)'), 'Q23 (a)')
same(R('Q22 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q23 (a)'), 'Q24 (a)')
same(R('Q23 (b) (OR)'), 'Q24 (b) (OR)')
same(R('Q24'), 'Q25')
q(26, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=x+y\) subject to \(2x+5y\le100\), \(8x+5y\le200\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((25,0)\), \(\left(\dfrac{50}3,\dfrac{40}3\right)\), \((0,20)\)', 1.5), (r'\(z=0,\ 25,\ 30,\ 20\)', 1), (r'Maximum \(z=30\) at \(\left(\dfrac{50}3,\dfrac{40}3\right)\)', 0.5)],
  model=r'The two lines meet where \(6x=100\), i.e. \(x=\dfrac{50}3\), \(y=\dfrac{40}3\); that corner gives the largest \(z\).')
same(R('Q31'), 'Q27')
same(R('Q26 (a)'), 'Q28 (a)')
same(R('Q26 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{\sqrt x}{(x+1)(x-1)}\,dx\).',
  scheme=[(r'Put \(x=t^2\), \(dx=2t\,dt\): \(\displaystyle\int\frac{2t^2}{(t^2+1)(t^2-1)}dt\)', 1), (r'\(\dfrac{2t^2}{(t^2+1)(t^2-1)}=\dfrac1{t^2-1}+\dfrac1{t^2+1}\)', 1), (r'\(=\dfrac12\log\left|\dfrac{\sqrt x-1}{\sqrt x+1}\right|+\tan^{-1}\sqrt x+C\)', 1)],
  model=r'Remove the root with \(x=t^2\); the result splits into a log part and an inverse tangent part.')
same(R('Q29 (a)'), 'Q31 (a)')
same(R('Q29 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q35 (a)'), 'Q32 (a)')
same(R('Q35 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 301, 'function-types', 5, r'Let \(A=\mathbb R-\{3\}\) and \(B=\mathbb R-\{a\}\). Find \(a\) such that \(f:A\to B\), \(f(x)=\dfrac{x-2}{x-3}\), is onto. Also check whether \(f\) is one-one.',
  scheme=[(r'\(y=\dfrac{x-2}{x-3}\Rightarrow x=\dfrac{3y-2}{y-1}\), defined for \(y\ne1\)', 2), (r'This \(x\ne3\) and \(f(x)=y\): every \(y\ne1\) is attained, so \(a=1\)', 1), (r'\(f(x_1)=f(x_2)\Rightarrow(x_1-2)(x_2-3)=(x_2-2)(x_1-3)\Rightarrow x_1=x_2\): one-one', 2)],
  model=r'Solve \(y=f(x)\) for \(x\); the only value of \(y\) with no pre-image is 1, so \(B=\mathbb R-\{1\}\). The function is also one-one.')
same(R('Q33 (a)'), 'Q34 (a)')
same(R('Q33 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 308, 'area-curve', 5, r'Using integration, find the area of the region enclosed by the curve \(y=\sqrt{4-x^2}\), the lines \(x=-1\), \(x=1\) and the \(x\)-axis.',
  scheme=[(r'Sketch: upper half of the circle \(x^2+y^2=4\) between \(x=-1\) and \(x=1\)', 1), (r'Area \(=\displaystyle\int_{-1}^1\sqrt{4-x^2}\,dx=\left[\frac x2\sqrt{4-x^2}+2\sin^{-1}\frac x2\right]_{-1}^1\)', 2), (r'\(=2\left(\dfrac{\sqrt3}2+\dfrac\pi3\right)=\sqrt3+\dfrac{2\pi}3\) sq units', 2)],
  model=r'Use the standard result for \(\int\sqrt{a^2-x^2}\,dx\) with \(a=2\).')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
