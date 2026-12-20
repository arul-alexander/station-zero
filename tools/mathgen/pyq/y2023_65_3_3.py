from lib import Paper
P = Paper(2023, '65/3/3')
q, same = P.q, P.same
# Set 3 of series 3: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

q(1, 310, 'cross', 1, r'The angle between \(\vec a\) and \(\vec b\) is \(\dfrac\pi4\) and \(|\vec a\times\vec b|=1\). Then \(\vec a\cdot\vec b\) is',
  [r'\(-1\)', r'\(1\)', r'\(\dfrac1{\sqrt2}\)', r'\(\sqrt2\)'], 'B',
  model=r'\(|\vec a||\vec b|\sin\dfrac\pi4=1\Rightarrow|\vec a||\vec b|=\sqrt2\), so \(\vec a\cdot\vec b=\sqrt2\cos\dfrac\pi4=1\).')
same(R('Q11'), 'Q2')
same(R('Q12'), 'Q3')
q(4, 311, 'line', 1, r'The line through \((2,-1,0)\) parallel to the line \(\dfrac x1=\dfrac{y-1}2=\dfrac{2-z}2\) is',
  [r'\(\dfrac{x+2}1=\dfrac{y-1}2=\dfrac z2\)', r'\(\dfrac{x-2}1=\dfrac{y-1}2=\dfrac z2\)', r'\(\dfrac{x+2}1=\dfrac{y-1}2=\dfrac z{-2}\)', r'\(\dfrac{x-2}1=\dfrac{y+1}2=\dfrac z{-2}\)'], 'D',
  model=r'\(\dfrac{2-z}2=\dfrac{z-2}{-2}\), so the direction ratios are \(1,2,-2\); pass through \((2,-1,0)\).')
q(5, 313, 'independent', 1, r'\(X\) and \(Y\) are independent events with \(P(X\cap\bar Y)=\dfrac25\) and \(P(X)=\dfrac35\). Then \(P(Y)\) is',
  [r'\(\dfrac23\)', r'\(\dfrac25\)', r'\(\dfrac13\)', r'\(\dfrac15\)'], 'C',
  model=r'\(X\) and \(\bar Y\) are also independent: \(\dfrac35P(\bar Y)=\dfrac25\Rightarrow P(\bar Y)=\dfrac23\), so \(P(Y)=\dfrac13\).')
same(R('Q15'), 'Q6')
same(R('Q16'), 'Q7')
same(R('Q17'), 'Q8')
same(R('Q18'), 'Q9')
q(10, 303, 'operations', 1, r'\(A\) and \(B\) are square matrices of the same order with \((A+B)^2=A^2+B^2\). Then',
  [r'\(AB=BA\)', r'\(AB=-BA\)', r'\(AB=O\)', r'\(BA=O\)'], 'B',
  model=r'\((A+B)^2=A^2+AB+BA+B^2\), so \(AB+BA=O\).')
same(R('Q2'), 'Q11')
same(R('Q3'), 'Q12')
same(R('Q4'), 'Q13')
same(R('Q5'), 'Q14')
same(R('Q6'), 'Q15')
q(16, 307, 'parts', 1, r'\(\displaystyle\int e^{-x}\left(\frac{x+1}{x^2}\right)dx\) is',
  [r'\(\dfrac{e^{-x}}x+C\)', r'\(\dfrac{e^x}x+C\)', r'\(\dfrac{e^x}{x^2}+C\)', r'\(-\dfrac{e^{-x}}x+C\)'], 'D',
  model=r'\(\dfrac d{dx}\left(-\dfrac{e^{-x}}x\right)=\dfrac{e^{-x}}x+\dfrac{e^{-x}}{x^2}=e^{-x}\dfrac{x+1}{x^2}\).')
q(17, 307, 'properties', 1, r'The value of \(\displaystyle\int_0^{\pi/2}\log\tan x\,dx\) is',
  [r'\(\dfrac\pi2\)', r'\(0\)', r'\(-\dfrac\pi2\)', r'\(1\)'], 'B',
  model=r'With \(x\to\dfrac\pi2-x\), \(I=\displaystyle\int_0^{\pi/2}\log\cot x\,dx=-I\), so \(I=0\).')
same(R('Q9'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q25 (a)'), 'Q21 (a)')
same(R('Q25 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q21'), 'Q22')
q(23, 311, 'direction', 2, r'Find the direction cosines of the line \(5x-3=15y+7=3-10z\).',
  scheme=[(r'\(\dfrac{x-\frac35}{\frac15}=\dfrac{y+\frac7{15}}{\frac1{15}}=\dfrac{z-\frac3{10}}{-\frac1{10}}\): direction ratios \(6,2,-3\)', 1.5), (r'Direction cosines \(\dfrac67,\dfrac27,-\dfrac37\)', 0.5)],
  model=r'Divide each expression by the coefficient of its variable so every variable has coefficient 1.')
q(24, 306, 'rate', 2, r'Find the points on the curve \(6y=x^3+2\) at which the \(y\)-coordinate changes 8 times as fast as the \(x\)-coordinate.',
  scheme=[(r'\(6\dfrac{dy}{dt}=3x^2\dfrac{dx}{dt}\); with \(\dfrac{dy}{dt}=8\dfrac{dx}{dt}\): \(48=3x^2\Rightarrow x=\pm4\)', 1.5), (r'Points \((4,11)\) and \(\left(-4,-\dfrac{31}3\right)\)', 0.5)],
  model=r'Differentiate the curve with respect to time, then use the given ratio of rates.')
same(R('Q24 (a)'), 'Q25 (a)')
same(R('Q24 (b) (OR)'), 'Q25 (b) (OR)')

same(R('Q31 (a)'), 'Q26 (a)')
same(R('Q31 (b) (OR)'), 'Q26 (b) (OR)')
same(R('Q26 (a)'), 'Q27 (a)')
same(R('Q26 (b) (OR)'), 'Q27 (b) (OR)')
same(P.ref('65/2/1', 'Q26 (a)'), 'Q28')
same(R('Q29 (a)'), 'Q29 (a)')
same(R('Q29 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 307, 'definite', 3, r'Evaluate \(\displaystyle\int_1^4\frac{dx}{\sqrt{2x+1}-\sqrt{2x-1}}\).',
  scheme=[(r'Rationalise: \(\displaystyle\int_1^4\frac{\sqrt{2x+1}+\sqrt{2x-1}}2dx\)', 1), (r'\(=\left[\dfrac{(2x+1)^{3/2}}6+\dfrac{(2x-1)^{3/2}}6\right]_1^4\)', 1.5), (r'\(=\dfrac{26+7\sqrt7-3\sqrt3}6\)', 0.5)],
  model=r'Multiply top and bottom by \(\sqrt{2x+1}+\sqrt{2x-1}\); the denominator becomes 2.')
q(31, 312, 'corner-point', 3, r'Solve graphically: minimise \(z=x+2y\) subject to \(2x+y\ge3\), \(x+2y\ge6\), \(x,y\ge0\).',
  scheme=[(r'Unbounded feasible region drawn; corners \((0,3)\) and \((6,0)\)', 2), (r'\(z=6\) at both; \(x+2y<6\) has no common point with the region, so minimum \(z=6\) at every point of the segment joining \((0,3)\) and \((6,0)\)', 1)],
  model=r'The objective line is the constraint line \(x+2y=6\) itself, so the minimum holds along that whole edge.')

same(R('Q35 (a)'), 'Q32 (a)')
same(R('Q35 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 301, 'function-types', 5, r'Check whether \(f:\mathbb R\to\left[-\dfrac12,\dfrac12\right]\), \(f(x)=\dfrac x{1+x^2}\), is one-one and onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow(x_1-x_2)(1-x_1x_2)=0\); e.g. \(f(2)=f\left(\frac12\right)=\frac25\): not one-one', 2), (r'\(y=\dfrac x{1+x^2}\Rightarrow yx^2-x+y=0\), \(x=\dfrac{1\pm\sqrt{1-4y^2}}{2y}\) (\(y\ne0\)), real for \(|y|\le\frac12\); \(f(0)=0\)', 2.5), (r'Every \(y\in\left[-\frac12,\frac12\right]\) has a preimage: onto', 0.5)],
  model=r'For onto, solve \(f(x)=y\) for \(x\) and check the discriminant.')
same(R('Q33'), 'Q34')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
