from lib import Paper
P = Paper(2023, '65/4/3')
q, same = P.q, P.same
# Set 3 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 303, 'operations', 1, r'\(A\) is a \(3\times4\) matrix and \(B\) is a matrix such that both \(A^{\prime}B\) and \(AB^{\prime}\) are defined. The order of \(B\) is',
  [r'\(3\times4\)', r'\(3\times3\)', r'\(4\times4\)', r'\(4\times3\)'], 'A',
  model=r'\(A^{\prime}\) is \(4\times3\), so \(B\) has 3 rows; \(AB^{\prime}\) needs \(B^{\prime}\) to have 4 rows, so \(B\) has 4 columns.')
q(2, 304, 'value', 1, r'The triangle with vertices \((2,-6)\), \((5,4)\) and \((k,4)\) has area 35 sq units. Then \(k\) is',
  [r'\(12\)', r'\(-2\)', r'\(-12,-2\)', r'\(12,-2\)'], 'D',
  model=r'\(\dfrac12|2(4-4)+5(4+6)+k(-6-4)|=\dfrac12|50-10k|=35\Rightarrow50-10k=\pm70\), so \(k=-2\) or \(12\).')
q(3, 305, 'continuity', 1, r'If \(f(x)=2|x|+3|\sin x|+6\), the right hand derivative of \(f\) at \(x=0\) is',
  [r'\(6\)', r'\(5\)', r'\(3\)', r'\(2\)'], 'B',
  model=r'For small \(x>0\), \(f(x)=2x+3\sin x+6\), whose derivative at 0 is \(2+3=5\).')
same(R('Q1'), 'Q4')
same(R('Q4'), 'Q5')
same(R('Q2'), 'Q6')
same(R('Q14'), 'Q7')
same(R('Q15'), 'Q8')
same(R('Q9'), 'Q9')
q(10, 310, 'dot', 1, r'The sine of the angle between \(\vec a=3\hat i+\hat j+2\hat k\) and \(\vec b=\hat i+\hat j+2\hat k\) is',
  [r'\(\sqrt{\dfrac5{21}}\)', r'\(\dfrac5{\sqrt{21}}\)', r'\(\sqrt{\dfrac3{21}}\)', r'\(\dfrac4{\sqrt{21}}\)'], 'A',
  model=r'\(\cos\theta=\dfrac8{\sqrt{14}\sqrt6}=\dfrac8{\sqrt{84}}\), so \(\sin\theta=\sqrt{1-\dfrac{64}{84}}=\sqrt{\dfrac5{21}}\).')
same(R('Q11'), 'Q11')
same(R('Q8'), 'Q12')
same(R('Q12'), 'Q13')
same(R('Q16'), 'Q14')
same(R('Q7'), 'Q15')
q(16, 311, 'line', 1, r'The point \((x,y,0)\) on the \(xy\)-plane divides the segment joining \((1,2,3)\) and \((3,2,1)\) in the ratio',
  [r'\(1:2\) internally', r'\(2:1\) internally', r'\(3:1\) internally', r'\(3:1\) externally'], 'D',
  model=r'For ratio \(k:1\), \(z=\dfrac{k+3}{k+1}=0\Rightarrow k=-3\): \(3:1\) externally.')
q(17, 313, 'independent', 1, r'\(E\) and \(F\) are independent, \(P(E)=0.3\) and \(P(E\cup F)=0.5\). Then \(P(E|F)-P(F|E)\) is',
  [r'\(\dfrac17\)', r'\(\dfrac27\)', r'\(\dfrac3{35}\)', r'\(\dfrac1{70}\)'], 'D',
  model=r'\(0.3+P(F)-0.3P(F)=0.5\Rightarrow P(F)=\dfrac27\). By independence the difference is \(P(E)-P(F)=\dfrac3{10}-\dfrac27=\dfrac1{70}\).')
same(R('Q10'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

q(21, 305, 'log-diff', 2, r'If \(xy=e^{x-y}\), show that \(\dfrac{dy}{dx}=\dfrac{y(x-1)}{x(y+1)}\).',
  scheme=[(r'Take logs: \(\log x+\log y=x-y\)', 1), (r'\(\dfrac1x+\dfrac1y\dfrac{dy}{dx}=1-\dfrac{dy}{dx}\Rightarrow\dfrac{dy}{dx}\cdot\dfrac{y+1}y=\dfrac{x-1}x\)', 1)],
  model=r'Logs turn the product and the exponential into sums.')
same(R('Q21 (a)'), 'Q22 (a)')
same(R('Q21 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q24'), 'Q23')
q(24, 306, 'rate', 2, r'Find the point on the curve \(y^2=8x\) at which the abscissa and the ordinate change at the same rate.',
  scheme=[(r'\(2y\dfrac{dy}{dt}=8\dfrac{dx}{dt}\); equal rates give \(y=4\)', 1), (r'\(x=2\): the point \((2,4)\)', 1)],
  model=r'Differentiate with respect to time and set the two rates equal.')
same(R('Q25 (a)'), 'Q25 (a)')
same(R('Q25 (b) (OR)'), 'Q25 (b) (OR)')

q(26, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{2}{(1-x)(1+x^2)}\,dx\).',
  scheme=[(r'\(\dfrac2{(1-x)(1+x^2)}=\dfrac1{1-x}+\dfrac{1+x}{1+x^2}\)', 1.5), (r'\(=-\log|1-x|+\dfrac12\log(1+x^2)+\tan^{-1}x+C\)', 1.5)],
  model=r'Write \(\dfrac A{1-x}+\dfrac{Bx+C}{1+x^2}\) and compare coefficients.')
q('27a', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_{1/3}^1\frac{(x-x^3)^{1/3}}{x^4}\,dx\).',
  scheme=[(r'\(\dfrac{(x-x^3)^{1/3}}{x^4}=\dfrac1{x^3}\left(\dfrac1{x^2}-1\right)^{1/3}\); put \(\dfrac1{x^2}-1=t\), \(\dfrac{dx}{x^3}=-\dfrac{dt}2\)', 1.5), (r'Limits \(8\to0\): \(\dfrac12\displaystyle\int_0^8t^{1/3}dt=\frac12\cdot\frac34\left[t^{4/3}\right]_0^8\)', 1), (r'\(=\dfrac38\cdot16=6\)', 0.5)],
  model=r'Take \(x^3\) out of the cube root so that \(\frac1{x^2}-1\) appears.')
q('27b', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_1^3\left(|x-1|+|x-2|\right)dx\).',
  scheme=[(r'\(\displaystyle\int_1^3(x-1)dx=2\)', 1), (r'\(\displaystyle\int_1^2(2-x)dx+\int_2^3(x-2)dx=\frac12+\frac12=1\)', 1.5), (r'Total \(=3\)', 0.5)],
  model=r'Split the second modulus at \(x=2\).')
q(28, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=5x+3y\) subject to \(3x+5y\le15\), \(5x+2y\le10\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((2,0)\), \(\left(\dfrac{20}{19},\dfrac{45}{19}\right)\), \((0,3)\)', 2), (r'\(z=0,\ 10,\ \dfrac{235}{19},\ 9\): maximum \(\dfrac{235}{19}\) at \(\left(\dfrac{20}{19},\dfrac{45}{19}\right)\)', 1)],
  model=r'Solve the two boundary lines together for the inner corner.')
same(R('Q31'), 'Q29')
same(R('Q29 (a)'), 'Q30 (a)')
same(R('Q29 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')

q('32a', 311, 'line', 5, r'Find the image of the point \((2,-1,5)\) in the line \(\dfrac{x-11}{10}=\dfrac{y+2}{-4}=\dfrac{z+8}{-11}\).',
  scheme=[(r'Foot \(M(11+10\lambda,-2-4\lambda,-8-11\lambda)\); \(\overrightarrow{PM}\perp(10,-4,-11)\)', 2), (r'\(237+237\lambda=0\Rightarrow\lambda=-1\), \(M(1,2,3)\)', 1.5), (r'\(M\) is the midpoint of \(PP^{\prime}\): image \((0,5,1)\)', 1.5)],
  model=r'Find the foot of the perpendicular first; the image is as far beyond it as the point is before it.')
q('32b', 311, 'line', 5, r'Vertices \(B\) and \(C\) of \(\triangle ABC\) lie on the line \(\dfrac{x+2}2=\dfrac{y-1}1=\dfrac z4\). \(A\) is \((1,-1,2)\) and \(BC=5\). Find the area of \(\triangle ABC\).',
  scheme=[(r'Foot \(M(2\lambda-2,\lambda+1,4\lambda)\); \(\overrightarrow{AM}\cdot(2,1,4)=0\Rightarrow\lambda=\dfrac47\)', 2), (r'\(M\left(-\dfrac67,\dfrac{11}7,\dfrac{16}7\right)\), height \(AM=\dfrac{\sqrt{497}}7\)', 2), (r'Area \(=\dfrac12\cdot5\cdot\dfrac{\sqrt{497}}7=\dfrac{5\sqrt{497}}{14}\) sq units', 1)],
  model=r'The height of the triangle is the distance from \(A\) to the line.')
same(R('Q32'), 'Q33')
same(R('Q33'), 'Q34')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
