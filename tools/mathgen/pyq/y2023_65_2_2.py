from lib import Paper
P = Paper(2023, '65/2/2')
q, same = P.q, P.same
# Set 2 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 307, 'standard', 1, r'If \(\dfrac d{dx}f(x)=2x+\dfrac3x\) and \(f(1)=1\), then \(f(x)\) is',
  [r'\(x^2+3\log|x|+1\)', r'\(x^2+3\log|x|\)', r'\(2-\dfrac3{x^2}\)', r'\(x^2+3\log|x|-4\)'], 'B',
  model=r'\(f(x)=x^2+3\log|x|+C\); \(f(1)=1+0+C=1\Rightarrow C=0\).')
same(R('Q6'), 'Q2')
same(R('Q7'), 'Q3')
same(R('Q8'), 'Q4')
q(5, 310, 'basics', 1, r'In \(\triangle ABC\), \(\overrightarrow{BA}=2\vec a\) and \(\overrightarrow{BC}=3\vec b\). Then \(\overrightarrow{AC}\) is',
  [r'\(2\vec a+3\vec b\)', r'\(2\vec a-3\vec b\)', r'\(3\vec b-2\vec a\)', r'\(-2\vec a-3\vec b\)'], 'C',
  model=r'\(\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=-2\vec a+3\vec b\).')
q(6, 310, 'cross', 1, r'If \(|\vec a\times\vec b|=\sqrt3\) and \(\vec a\cdot\vec b=-3\), the angle between \(\vec a\) and \(\vec b\) is',
  [r'\(\dfrac{2\pi}3\)', r'\(\dfrac\pi6\)', r'\(\dfrac\pi3\)', r'\(\dfrac{5\pi}6\)'], 'D',
  model=r'\(\tan\theta=\dfrac{\sqrt3}{-3}=-\dfrac1{\sqrt3}\) with \(\cos\theta<0\), so \(\theta=\dfrac{5\pi}6\).')
q(7, 311, 'line', 1, r'The equation of the line through the origin making angles \(30^\circ\), \(60^\circ\) and \(90^\circ\) with the \(x\), \(y\), \(z\) axes is',
  [r'\(\dfrac{2x}{\sqrt3}=\dfrac y2=\dfrac z0\)', r'\(\dfrac{2x}{\sqrt3}=\dfrac{2y}1=\dfrac z0\)', r'\(2x=\dfrac{2y}{\sqrt3}=\dfrac z1\)', r'\(\dfrac{2x}{\sqrt3}=\dfrac{2y}1=\dfrac z1\)'], 'B',
  model=r'Direction cosines \(\dfrac{\sqrt3}2,\dfrac12,0\): \(\dfrac x{\sqrt3/2}=\dfrac y{1/2}=\dfrac z0\), i.e. \(\dfrac{2x}{\sqrt3}=\dfrac{2y}1=\dfrac z0\).')
q(8, 313, 'conditional', 1, r'If \(P(A|B)=2\times P(B|A)\) and \(P(A)+P(B)=\dfrac23\), then \(P(B)\) is',
  [r'\(\dfrac29\)', r'\(\dfrac79\)', r'\(\dfrac49\)', r'\(\dfrac59\)'], 'A',
  model=r'\(\dfrac{P(A\cap B)}{P(B)}=\dfrac{2P(A\cap B)}{P(A)}\Rightarrow P(A)=2P(B)\). Then \(3P(B)=\dfrac23\), \(P(B)=\dfrac29\).')
same(R('Q13'), 'Q9')
same(R('Q14'), 'Q10')
same(R('Q15'), 'Q11')
same(R('Q16'), 'Q12')
same(R('Q17'), 'Q13')
same(R('Q18'), 'Q14')
q(15, 303, 'operations', 1, r'\(A\) is a \(2\times3\) matrix such that both \(AB\) and \(AB^{\prime}\) are defined. The order of \(B\) is',
  [r'\(2\times2\)', r'\(2\times1\)', r'\(3\times2\)', r'\(3\times3\)'], 'D',
  model=r'\(AB\) defined: \(B\) has 3 rows. \(AB^{\prime}\) defined: \(B^{\prime}\) has 3 rows, so \(B\) has 3 columns. \(B\) is \(3\times3\).')
same(R('Q2'), 'Q16')
same(R('Q3'), 'Q17')
same(R('Q4'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q23'), 'Q21')
same(R('Q21 (a)'), 'Q22 (a)')
same(R('Q21 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 311, 'line', 2, r'A line is given by \(x=ay+b\), \(z=cy+d\). Find its direction ratios and a point on it.',
  scheme=[(r'\(\dfrac{x-b}a=\dfrac y1=\dfrac{z-d}c\)', 1), (r'Direction ratios \(a,1,c\); a point \((b,0,d)\)', 1)],
  model=r'Solve each equation for \(y\) to put the line in symmetric form.')
same(R('Q25 (a)'), 'Q24 (a)')
same(R('Q25 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 306, 'rate', 2, r'The circumference of a circle increases at a constant rate. Prove that the rate of change of its area is directly proportional to its radius.',
  scheme=[(r'\(C=2\pi r\), \(\dfrac{dC}{dt}=2\pi\dfrac{dr}{dt}=k\Rightarrow\dfrac{dr}{dt}=\dfrac k{2\pi}\)', 1), (r'\(A=\pi r^2\Rightarrow\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}=kr\propto r\)', 1)],
  model=r'A constant rate for the circumference fixes \(dr/dt\); then \(dA/dt\) is a constant times \(r\).')
same(R('Q28'), 'Q26')
same(R('Q29 (a)'), 'Q27 (a)')
same(R('Q29 (b) (OR)'), 'Q27 (b) (OR)')
same(R('Q30 (a)'), 'Q28 (a)')
same(R('Q30 (b) (OR)'), 'Q28 (b) (OR)')
q(29, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=x+2y\) subject to \(x+2y\ge100\), \(2x-y\le0\), \(2x+y\le200\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,50)\), \((20,40)\), \((50,100)\), \((0,200)\)', 1.5), (r'\(Z=100,\ 100,\ 250,\ 400\)', 1), (r'Maximum \(Z=400\) at \((0,200)\)', 0.5)],
  model=r'The region lies between the lines \(y=2x\) and the \(y\)-axis, above \(x+2y=100\) and below \(2x+y=200\).')
q('30a', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_{-1}^1|x^4-x|\,dx\).',
  scheme=[(r'\(x^4-x\ge0\) on \([-1,0]\), \(\le0\) on \([0,1]\)', 1), (r'\(\displaystyle\int_{-1}^0(x^4-x)dx+\int_0^1(x-x^4)dx=\frac7{10}+\frac3{10}\)', 1.5), (r'\(=1\)', 0.5)],
  model=r'Split at \(x=0\), where \(x^4-x\) changes sign inside the interval.')
q('30b', 307, 'parts', 3, r'Find \(\displaystyle\int\frac{\sin^{-1}x}{(1-x^2)^{3/2}}\,dx\).',
  scheme=[(r'Put \(x=\sin\theta\): \(\displaystyle\int\theta\sec^2\theta\,d\theta\)', 1), (r'By parts: \(\theta\tan\theta+\log|\cos\theta|+C\)', 1), (r'\(=\dfrac{x\sin^{-1}x}{\sqrt{1-x^2}}+\dfrac12\log(1-x^2)+C\)', 1)],
  model=r'The substitution \(x=\sin\theta\) leaves \(\int\theta\sec^2\theta\,d\theta\), a standard integration by parts.')
q(31, 307, 'parts', 3, r'Find \(\displaystyle\int e^x\left(\frac{1-\sin x}{1-\cos x}\right)dx\).',
  scheme=[(r'\(\dfrac{1-\sin x}{1-\cos x}=\dfrac1{2\sin^2\frac x2}-\dfrac{2\sin\frac x2\cos\frac x2}{2\sin^2\frac x2}=\dfrac12\operatorname{cosec}^2\dfrac x2-\cot\dfrac x2\)', 1.5), (r'Form \(e^x(f+f^{\prime})\) with \(f=-\cot\dfrac x2\)', 1), (r'\(=-e^x\cot\dfrac x2+C\)', 0.5)],
  model=r'Rewrite the bracket as \(f+f^{\prime}\) with \(f=-\cot\frac x2\).')
same(R('Q33 (a)'), 'Q32 (a)')
same(R('Q33 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the triangle with vertices \((-1,1)\), \((0,5)\) and \((3,2)\).',
  scheme=[(r'Sides: \(y=4x+5\), \(x+y=5\), \(4y=x+5\); sketch', 1.5), (r'Area \(=\displaystyle\int_{-1}^0\left(4x+5-\frac{x+5}4\right)dx+\int_0^3\left(5-x-\frac{x+5}4\right)dx\)', 2), (r'\(=\dfrac{15}8+\dfrac{45}8=\dfrac{15}2\) sq units', 1.5)],
  model=r'Write the equations of the three sides, then integrate the upper side minus the lower side, splitting at \(x=0\).')
same(R('Q35'), 'Q34')
same(R('Q32 (a)'), 'Q35 (a)')
same(R('Q32 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
