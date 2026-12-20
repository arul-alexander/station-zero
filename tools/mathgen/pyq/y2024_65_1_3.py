from lib import Paper
P = Paper(2024, '65/1/3')
q, same = P.q, P.same
# Set 3 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

q(1, 305, 'parametric', 1, r'If \(x=at\) and \(y=\dfrac at\), then \(\dfrac{dy}{dx}\) is',
  [r'\(t^2\)', r'\(-t^2\)', r'\(\dfrac1{t^2}\)', r'\(-\dfrac1{t^2}\)'], 'D',
  model=r'\(\dfrac{dy}{dt}=-\dfrac a{t^2}\), \(\dfrac{dx}{dt}=a\), so \(\dfrac{dy}{dx}=-\dfrac1{t^2}\).')
q(2, 309, 'separable', 1, r'The solution of \(\dfrac{dy}{dx}=\dfrac1{\log y}\) is',
  [r'\(\log y=x+c\)', r'\(y\log y-y=x+c\)', r'\(\log y-y=x+c\)', r'\(y\log y+y=x+c\)'], 'B',
  model=r'Separate: \(\log y\,dy=dx\). By parts, \(\int\log y\,dy=y\log y-y\), so \(y\log y-y=x+c\).')
same(R('Q15'), 'Q3')
same(R('Q16'), 'Q4')
same(R('Q17'), 'Q5')
q(6, 303, 'transpose', 1, r'Matrices \(A\) and \(B\) have orders \(1\times3\) and \(3\times1\). The order of \(A^{\prime}B^{\prime}\) is',
  [r'\(1\times1\)', r'\(3\times1\)', r'\(1\times3\)', r'\(3\times3\)'], 'D',
  model=r'\(A^{\prime}\) is \(3\times1\) and \(B^{\prime}\) is \(1\times3\), so \(A^{\prime}B^{\prime}\) is \(3\times3\).')
q(7, 301, 'relation-types', 1, r'On a set of people, \(R=\{(x,y):x\text{ is 5 cm shorter than }y\}\). Then \(R\) is',
  ['reflexive only', 'reflexive and transitive', 'symmetric and transitive', 'neither transitive, nor symmetric, nor reflexive'], 'D',
  model=r'No one is 5 cm shorter than themselves; if \(x\) is 5 cm shorter than \(y\), \(y\) is 5 cm taller; and \(x\) is then 10 cm shorter than \(z\), not 5. None of the three properties holds.')
same(R('Q2'), 'Q8')
same(R('Q3'), 'Q9')
same(R('Q4'), 'Q10')
same(R('Q5'), 'Q11')
q(12, 307, 'properties', 1, r'If \(f\) is an odd function, then \(\displaystyle\int_{-\pi/2}^{\pi/2}f(x)\cos^3x\,dx\) equals',
  [r'\(2\displaystyle\int_0^{\pi/2}f(x)\cos^3x\,dx\)', r'\(0\)', r'\(2\displaystyle\int_0^{\pi/2}f(x)\,dx\)', r'\(2\displaystyle\int_0^{\pi/2}\cos^3x\,dx\)'], 'B',
  model=r'\(\cos^3x\) is even, so \(f(x)\cos^3x\) is odd; an odd function integrates to 0 over \([-a,a]\).')
same(R('Q7'), 'Q13')
same(R('Q8'), 'Q14')
same(R('Q9'), 'Q15')
same(R('Q10'), 'Q16')
same(R('Q11'), 'Q17')
same(R('Q12'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q25'), 'Q21')
q('22a', 305, 'continuity', 2, r'Check whether \(f(x)=[x]\) (greatest integer function) is differentiable at \(x=-3\).',
  scheme=[(r'\(\displaystyle\lim_{x\to-3^-}[x]=-4\), \(\displaystyle\lim_{x\to-3^+}[x]=-3\): not continuous at \(-3\)', 1), (r'A function not continuous at a point is not differentiable there (or: LHD \(=\displaystyle\lim_{h\to0^-}\frac{-4+3}{h}\) does not exist)', 1)],
  model=r'\([x]\) jumps at every integer, so it is not even continuous at \(-3\), hence not differentiable.')
q('22b', 305, 'implicit', 2, r'If \(x^{1/3}+y^{1/3}=1\), find \(\dfrac{dy}{dx}\) at \(\left(\dfrac18,\dfrac18\right)\).',
  scheme=[(r'\(\dfrac13x^{-2/3}+\dfrac13y^{-2/3}\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\left(\dfrac yx\right)^{2/3}\)', 1.5), (r'At \(\left(\dfrac18,\dfrac18\right)\): \(\dfrac{dy}{dx}=-1\)', 0.5)],
  model=r'Differentiate implicitly; at a point with \(x=y\) the slope is \(-1\).')
q(23, 306, 'maxima-minima', 2, r'Find the local maximum and local minimum values (whichever exist) of \(f(x)=4x^2+\dfrac1x\), \(x\ne0\).',
  scheme=[(r'\(f^{\prime}(x)=8x-\dfrac1{x^2}=0\Rightarrow x^3=\dfrac18\Rightarrow x=\dfrac12\)', 1), (r'\(f^{\prime\prime}(x)=8+\dfrac2{x^3}>0\) at \(\dfrac12\): local minimum \(f\left(\dfrac12\right)=3\); no local maximum', 1)],
  model=r'Only one critical point, \(x=\tfrac12\), and it is a minimum with value 3.')
same(R('Q23 (a)'), 'Q24 (a)')
same(R('Q23 (b) (OR)'), 'Q24 (b) (OR)')
same(R('Q24'), 'Q25')
q(26, 312, 'corner-point', 3, r'Solve graphically: minimise \(z=5x-2y\) subject to \(x+2y\le120\), \(x+y\ge60\), \(x-2y\ge0\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((60,0)\), \((120,0)\), \((60,30)\), \((40,20)\)', 1.5), (r'\(z=300,\ 600,\ 240,\ 160\)', 1), (r'Minimum \(z=160\) at \((40,20)\)', 0.5)],
  model=r'\(x+y=60\) meets \(x=2y\) at \((40,20)\) and \(x+2y=120\) meets \(x=2y\) at \((60,30)\). The smallest corner value is 160 at \((40,20)\).')
same(R('Q31'), 'Q27')
same(R('Q26 (a)'), 'Q28 (a)')
same(R('Q26 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q28 (a)'), 'Q30 (a)')
same(R('Q28 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 309, 'linear', 3, r'Solve \((\tan^{-1}y-x)\,dy=(1+y^2)\,dx\).',
  scheme=[(r'\(\dfrac{dx}{dy}+\dfrac x{1+y^2}=\dfrac{\tan^{-1}y}{1+y^2}\): linear in \(x\); I.F. \(=e^{\tan^{-1}y}\)', 1), (r'\(xe^{\tan^{-1}y}=\displaystyle\int\frac{\tan^{-1}y\,e^{\tan^{-1}y}}{1+y^2}dy=(\tan^{-1}y-1)e^{\tan^{-1}y}+C\)', 1.5), (r'\(x=\tan^{-1}y-1+Ce^{-\tan^{-1}y}\)', 0.5)],
  model=r'Take \(x\) as the dependent variable; with \(t=\tan^{-1}y\) the integral becomes \(\int te^t\,dt\).')
q(32, 311, 'line', 5, r'Line \(l_1\) passes through \(P(1,6,3)\) and is parallel to \(l:\ \dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\). Find the equation of the line \(l_2\), the mirror image of \(l_1\) in \(l\).',
  scheme=[(r'Foot of perpendicular from \(P\) on \(l\): \(Q(\lambda,1+2\lambda,2+3\lambda)\), \(\vec{PQ}\cdot(1,2,3)=0\Rightarrow14\lambda-14=0\), \(Q(1,3,5)\)', 2), (r'Image of \(P\): \(P^{\prime}=2Q-P=(1,0,7)\)', 1.5), (r'\(l_2\) passes through \(P^{\prime}\), parallel to \(l\): \(\dfrac{x-1}1=\dfrac y2=\dfrac{z-7}3\)', 1.5)],
  model=r'The image of a parallel line is parallel too, so only the image of one point is needed.')
same(R('Q32 (a)'), 'Q33 (a)')
same(R('Q32 (b) (OR)'), 'Q33 (b) (OR)')
q('34a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{(3\cos x-2)\sin x}{5-\sin^2x-4\cos x}\,dx\).',
  scheme=[(r'Put \(t=\cos x\): denominator \(=t^2-4t+4=(t-2)^2\); integral \(=-\displaystyle\int\frac{3t-2}{(t-2)^2}dt\)', 2), (r'\(\dfrac{3t-2}{(t-2)^2}=\dfrac3{t-2}+\dfrac4{(t-2)^2}\)', 1.5), (r'\(=-3\log|2-\cos x|-\dfrac4{2-\cos x}+C\)', 1.5)],
  model=r'Write \(\sin^2x=1-\cos^2x\); the denominator becomes \((\cos x-2)^2\), then use partial fractions in \(t=\cos x\).')
q('34b', 307, 'properties', 5, r'Evaluate \(\displaystyle\int_{-2}^2\frac{x^3+|x|+1}{x^2+4|x|+4}\,dx\).',
  scheme=[(r'\(\dfrac{x^3}{x^2+4|x|+4}\) is odd: contributes 0; the rest is even: \(2\displaystyle\int_0^2\frac{x+1}{(x+2)^2}dx\)', 2), (r'\(\dfrac{x+1}{(x+2)^2}=\dfrac1{x+2}-\dfrac1{(x+2)^2}\)', 1), (r'\(2\left[\log(x+2)+\dfrac1{x+2}\right]_0^2=2\log2-\dfrac12\)', 2)],
  model=r'Split into odd and even parts; the odd part vanishes and the even part doubles over \([0,2]\).')
same(R('Q34'), 'Q35')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
