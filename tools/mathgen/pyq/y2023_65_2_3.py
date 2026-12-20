from lib import Paper
P = Paper(2023, '65/2/3')
q, same = P.q, P.same
# Set 3 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 310, 'cross', 1, r'The angle between \(\vec a\) and \(\vec b\) is \(\dfrac\pi3\) and \(|\vec a\times\vec b|=3\sqrt3\). Then \(\vec a\cdot\vec b\) is',
  [r'\(9\)', r'\(3\)', r'\(\dfrac19\)', r'\(\dfrac13\)'], 'B',
  model=r'\(|\vec a||\vec b|\sin\dfrac\pi3=3\sqrt3\Rightarrow|\vec a||\vec b|=6\), so \(\vec a\cdot\vec b=6\cos\dfrac\pi3=3\).')
q(2, 310, 'basics', 1, r'\(A(4\hat i+2\hat j-6\hat k)\), \(B(5\hat i-3\hat j+\hat k)\) and \(C(12\hat i+4\hat j+5\hat k)\) are three consecutive vertices of parallelogram \(ABCD\). The position vector of \(D\) is',
  [r'\(-3\hat i-5\hat j-10\hat k\)', r'\(21\hat i+3\hat j\)', r'\(11\hat i+9\hat j-2\hat k\)', r'\(-11\hat i-9\hat j+2\hat k\)'], 'C',
  model=r'Diagonals bisect each other: \(\vec d=\vec a+\vec c-\vec b=11\hat i+9\hat j-2\hat k\).')
q(3, 313, 'conditional', 1, r'For events \(A\) and \(B\), \(P(A-B)=\dfrac15\) and \(P(A)=\dfrac35\). Then \(P(B|A)\) is',
  [r'\(\dfrac12\)', r'\(\dfrac35\)', r'\(\dfrac25\)', r'\(\dfrac23\)'], 'D',
  model=r'\(P(A\cap B)=P(A)-P(A-B)=\dfrac25\), so \(P(B|A)=\dfrac{2/5}{3/5}=\dfrac23\).')
q(4, 307, 'properties', 1, r'If \(\displaystyle\int_0^{2\pi}\cos^2x\,dx=k\int_0^{\pi/2}\cos^2x\,dx\), then \(k\) is',
  [r'\(4\)', r'\(2\)', r'\(1\)', r'\(0\)'], 'A',
  model=r'\(\cos^2x\) repeats every \(\dfrac\pi2\) in area: \(\displaystyle\int_0^{2\pi}=\pi\) and \(\displaystyle\int_0^{\pi/2}=\dfrac\pi4\), so \(k=4\).')
same(R('Q14'), 'Q5')
same(R('Q15'), 'Q6')
same(R('Q16'), 'Q7')
same(R('Q17'), 'Q8')
same(R('Q18'), 'Q9')
q(10, 303, 'transpose', 1, r'The number of symmetric matrices of order \(3\times3\) with each entry \(1\) or \(-1\) is',
  [r'\(512\)', r'\(64\)', r'\(8\)', r'\(4\)'], 'B',
  model=r'A symmetric \(3\times3\) matrix is fixed by its 3 diagonal and 3 upper entries: \(2^6=64\).')
same(R('Q2'), 'Q11')
same(R('Q3'), 'Q12')
same(R('Q4'), 'Q13')
same(R('Q5'), 'Q14')
same(R('Q6'), 'Q15')
same(R('Q7'), 'Q16')
same(R('Q8'), 'Q17')
q(18, 311, 'line', 1, r'The line through \((1,2,3)\) that is equally inclined to the coordinate axes is',
  [r'\(\dfrac x1=\dfrac y2=\dfrac z3\)', r'\(\dfrac x1=\dfrac y1=\dfrac z1\)', r'\(\dfrac{x-1}1=\dfrac{y-1}2=\dfrac{z-1}3\)', r'\(\dfrac{x-1}1=\dfrac{y-2}1=\dfrac{z-3}1\)'], 'D',
  model=r'Equal inclination gives direction ratios \(1,1,1\); the line must also pass through \((1,2,3)\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

q(21, 310, 'basics', 2, r'Points \(A\), \(B\), \(C\) have position vectors \(2\hat i\), \(\hat j\) and \(2\hat k\). Show that \(\triangle ABC\) is isosceles.',
  scheme=[(r'\(\overrightarrow{AB}=-2\hat i+\hat j\), \(\overrightarrow{BC}=-\hat j+2\hat k\), \(\overrightarrow{CA}=2\hat i-2\hat k\)', 1), (r'\(|\overrightarrow{AB}|=|\overrightarrow{BC}|=\sqrt5\), \(|\overrightarrow{CA}|=2\sqrt2\): isosceles', 1)],
  model=r'Find the three side vectors and compare their lengths.')
same(R('Q21 (a)'), 'Q22 (a)')
same(R('Q21 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'rate', 2, r'The equal sides of an isosceles triangle with a fixed base of 10 cm increase at 4 cm/s. How fast is the area increasing when all three sides are equal?',
  scheme=[(r'Equal side \(x\): height \(\sqrt{x^2-25}\), \(A=5\sqrt{x^2-25}\)', 1), (r'\(\dfrac{dA}{dt}=\dfrac{5x}{\sqrt{x^2-25}}\cdot4\); at \(x=10\): \(\dfrac{200}{\sqrt{75}}=\dfrac{40\sqrt3}3\) cm\(^2\)/s', 1)],
  model=r'Write the area in terms of the equal side \(x\), differentiate with respect to time and put \(x=10\).')
same(R('Q24'), 'Q24')
same(R('Q25 (a)'), 'Q25 (a)')
same(R('Q25 (b) (OR)'), 'Q25 (b) (OR)')

q(26, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=3x+3.5y\) subject to \(x+2y\ge240\), \(3x+1.5y\ge270\), \(1.5x+2y\le310\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((40,100)\), \((140,50)\), \((20,140)\)', 1.5), (r'\(Z=470,\ 595,\ 550\)', 1), (r'Maximum \(Z=595\) at \((140,50)\)', 0.5)],
  model=r'The bounded region is a triangle; check \(Z\) at its three corners.')
q('27a', 307, 'standard', 3, r'Find \(\displaystyle\int\frac{x+2}{\sqrt{x^2-4x-5}}\,dx\).',
  scheme=[(r'\(x+2=\dfrac12(2x-4)+4\)', 1), (r'\(\displaystyle\frac12\int\frac{2x-4}{\sqrt{x^2-4x-5}}dx=\sqrt{x^2-4x-5}\)', 1), (r'\(\displaystyle4\int\frac{dx}{\sqrt{(x-2)^2-9}}=4\log\left|x-2+\sqrt{x^2-4x-5}\right|\); add \(C\)', 1)],
  model=r'Write the numerator as a multiple of the derivative of the quadratic plus a constant.')
q('27b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-a}^af(x)\,dx\), where \(f(x)=\dfrac{9^x}{1+9^x}\).',
  scheme=[(r'\(I=\displaystyle\int_{-a}^a\frac{9^{-x}}{1+9^{-x}}dx=\int_{-a}^a\frac1{1+9^x}dx\)', 1.5), (r'\(2I=\displaystyle\int_{-a}^a1\,dx=2a\Rightarrow I=a\)', 1.5)],
  model=r'Replace \(x\) by \(-x\) and add the two forms of the integral.')
same(R('Q27'), 'Q28')
same(R('Q28'), 'Q29')
same(R('Q29 (a)'), 'Q30 (a)')
same(R('Q29 (b) (OR)'), 'Q30 (b) (OR)')
q('31a', 313, 'random-variable', 3, r'Two numbers are chosen at random, without replacement, from the first six even natural numbers. \(X\) is the larger of the two. Find the probability distribution of \(X\).',
  scheme=[(r'15 equally likely pairs; \(X\in\{4,6,8,10,12\}\)', 1), (r'\(P(X=4)=\dfrac1{15}\), \(P(6)=\dfrac2{15}\), \(P(8)=\dfrac3{15}\), \(P(10)=\dfrac4{15}\), \(P(12)=\dfrac5{15}\)', 2)],
  model=r'The larger number is \(2k\) for exactly \(k-1\) of the 15 pairs.')
q('31b', 313, 'independent', 3, r'A fair coin and a fair die are tossed. \(A\): head on the coin; \(B\): 3 on the die. Are \(A\) and \(B\) independent?',
  scheme=[(r'Sample space has 12 outcomes; \(P(A)=\dfrac12\), \(P(B)=\dfrac16\)', 1.5), (r'\(P(A\cap B)=\dfrac1{12}=P(A)P(B)\): independent', 1.5)],
  model=r'Compare \(P(A\cap B)\) with \(P(A)P(B)\).')

same(R('Q35'), 'Q32')
same(R('Q32 (a)'), 'Q33 (a)')
same(R('Q32 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q33 (a)'), 'Q34 (a)')
same(R('Q33 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 308, 'area-curve', 5, r'Using integration, find the area of the smaller region bounded by the ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{16}=1\) and the line \(\dfrac x5+\dfrac y4=1\).',
  scheme=[(r'Sketch; intersections \((5,0)\) and \((0,4)\)', 1), (r'Area \(=\displaystyle\int_0^5\frac45\sqrt{25-x^2}\,dx-\int_0^5\frac45(5-x)\,dx\)', 2), (r'\(=5\pi-10\) sq units', 2)],
  model=r'Quarter-ellipse area minus the triangle under the chord.')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
