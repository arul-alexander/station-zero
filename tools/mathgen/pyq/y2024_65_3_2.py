from lib import Paper
P = Paper(2024, '65/3/2')
q, same = P.q, P.same
# Set 2 of series 3: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

same(R('Q13'), 'Q1')
q(2, 305, 'chain', 1, r'The derivative of \(5^x\) with respect to \(e^x\) is',
  [r'\(\left(\dfrac5e\right)^x\dfrac1{\log5}\)', r'\(\left(\dfrac e5\right)^x\dfrac1{\log5}\)', r'\(\left(\dfrac5e\right)^x\log5\)', r'\(\left(\dfrac e5\right)^x\log5\)'], 'C',
  model=r'\(\dfrac{d(5^x)/dx}{d(e^x)/dx}=\dfrac{5^x\log5}{e^x}=\left(\dfrac5e\right)^x\log5\).')
same(R('Q15'), 'Q3')
same(R('Q16'), 'Q4')
same(R('Q17'), 'Q5')
same(R('Q18'), 'Q6')
q(7, 303, 'transpose', 1, r'For any square matrix \(A\), \(A-A^{\prime}\) is always',
  ['an identity matrix', 'a null matrix', 'a skew-symmetric matrix', 'a symmetric matrix'], 'C',
  model=r'\((A-A^{\prime})^{\prime}=A^{\prime}-A=-(A-A^{\prime})\), so it is skew-symmetric.')
q(8, 301, 'function-types', 1, r'\(f:\mathbb R\to A\), \(f(x)=x^2+1\), is onto if \(A\) is',
  [r'\((-\infty,\infty)\)', r'\((1,\infty)\)', r'\([1,\infty)\)', r'\([-1,\infty)\)'], 'C',
  model=r'The range of \(x^2+1\) is \([1,\infty)\); \(f\) is onto exactly when the co-domain equals the range.')
same(R('Q3'), 'Q9')
same(R('Q4'), 'Q10')
q(11, 306, 'maxima-minima', 1, r'A point of inflexion of \(f(x)\) is a point where',
  [r'\(f^{\prime}(x)=0\) and \(f^{\prime}(x)\) changes sign from positive to negative from left to right', r'\(f^{\prime}(x)=0\) and \(f^{\prime}(x)\) changes sign from negative to positive from left to right', r'\(f^{\prime}(x)=0\) and \(f^{\prime}(x)\) does not change sign from left to right', r'\(f^{\prime}(x)\ne0\)'], 'C',
  model=r'A critical point where \(f^{\prime}\) keeps its sign is neither a maximum nor a minimum; the NCERT first derivative test calls it a point of inflexion.')
q(12, 307, 'properties', 1, r'\(g\) is continuous and \(g(-x)=-g(x)\). Then \(\displaystyle\int_0^{2a}g(x)\,dx\) equals',
  [r'\(0\)', r'\(2\displaystyle\int_0^ag(x)\,dx\)', r'\(\displaystyle\int_{-a}^ag(x)\,dx\)', r'\(-\displaystyle\int_{-2a}^0g(x)\,dx\)'], 'D',
  model=r'Put \(x=-t\) in \(\displaystyle\int_{-2a}^0g(x)\,dx\): it becomes \(\displaystyle\int_0^{2a}g(-t)\,dt=-\int_0^{2a}g(t)\,dt\). So \(\displaystyle\int_0^{2a}g=-\int_{-2a}^0g\).')
same(R('Q7'), 'Q13')
same(R('Q8'), 'Q14')
same(R('Q9'), 'Q15')
same(R('Q10'), 'Q16')
same(R('Q11'), 'Q17')
same(R('Q1'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q23 (a)'), 'Q21 (a)')
same(R('Q23 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24'), 'Q22')
q(23, 310, 'dot', 2, r'\(\vec a\), \(\vec b\) and \(\vec c\) are unit vectors with \(\vec a+\vec b-\vec c=\vec0\). Find the angle between \(\vec a\) and \(\vec c\).',
  scheme=[(r'\(\vec c=\vec a+\vec b\Rightarrow1=1+1+2\,\vec a\cdot\vec b\Rightarrow\vec a\cdot\vec b=-\dfrac12\)', 1), (r'\(\vec a\cdot\vec c=\vec a\cdot(\vec a+\vec b)=1-\dfrac12=\dfrac12\Rightarrow\theta=\dfrac\pi3\)', 1)],
  model=r'Write \(\vec c=\vec a+\vec b\), find \(\vec a\cdot\vec b\) from \(|\vec c|=1\), then \(\vec a\cdot\vec c\).')
q(24, 302, 'principal-value', 2, r'Find the value of \(\sin^2\left\{\cos^{-1}\left(\dfrac35\right)\right\}+\tan^2\left\{\sec^{-1}(3)\right\}\).',
  scheme=[(r'\(\cos^{-1}\dfrac35=\theta\Rightarrow\sin^2\theta=1-\dfrac9{25}=\dfrac{16}{25}\)', 1), (r'\(\sec^{-1}3=\phi\Rightarrow\tan^2\phi=\sec^2\phi-1=8\); total \(=\dfrac{16}{25}+8=\dfrac{216}{25}\)', 1)],
  model=r'Use \(\sin^2=1-\cos^2\) and \(\tan^2=\sec^2-1\) on the two angles.')
same(R('Q22 (a)'), 'Q25 (a)')
same(R('Q22 (b) (OR)'), 'Q25 (b) (OR)')
q(26, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^{-1}}{(\log x)^2-5\log x+4}\,dx\).',
  scheme=[(r'Put \(t=\log x\), \(dt=\dfrac{dx}x\): \(\displaystyle\int\frac{dt}{(t-1)(t-4)}\)', 1), (r'\(\dfrac1{(t-1)(t-4)}=\dfrac13\left(\dfrac1{t-4}-\dfrac1{t-1}\right)\)', 1), (r'\(=\dfrac13\log\left|\dfrac{\log x-4}{\log x-1}\right|+C\)', 1)],
  model=r'Substitute \(t=\log x\), factor the quadratic and split into partial fractions.')
same(R('Q29 (a)'), 'Q27 (a)')
same(R('Q29 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 312, 'corner-point', 3, r'Solve graphically: minimise \(z=600x+400y\) subject to \(x+y\ge8\), \(x+2y\le16\), \(4x+y\le29\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn: triangle with corners \((0,8)\), \((7,1)\), \((6,5)\)', 1.5), (r'\(z=3200,\ 4600,\ 5600\)', 1), (r'Minimum \(z=3200\) at \((0,8)\)', 0.5)],
  model=r'\(x+y=8\) and \(x+2y=16\) meet at \((0,8)\); \(4x+y=29\) meets them at \((7,1)\) and \((6,5)\). The least value is at \((0,8)\).')
same(R('Q31'), 'Q29')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q33 (a)'), 'Q32 (a)')
same(R('Q33 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the region bounded by the line \(x-2y=4\), the lines \(x=-1\) and \(x=6\), and the \(x\)-axis.',
  scheme=[(r'\(y=\dfrac{x-4}2\): below the \(x\)-axis for \(-1\le x<4\), above for \(4<x\le6\); sketch', 1), (r'Area \(=\displaystyle\int_{-1}^4\frac{4-x}2dx+\int_4^6\frac{x-4}2dx\)', 2), (r'\(=\dfrac{25}4+1=\dfrac{29}4\) sq units', 2)],
  model=r'The line crosses the axis at \(x=4\), so split the integral there and add the two areas.')
same(R('Q35 (a)'), 'Q34 (a)')
same(R('Q35 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 301, 'equivalence', 5, r'On \(A=\{x\in\mathbb Z:-10\le x\le10\}\), \(R=\{(x,y):x-y\text{ is divisible by }5\}\). Show that \(R\) is an equivalence relation and write the equivalence class \([5]\).',
  scheme=[(r'Reflexive: \(x-x=0\) is divisible by 5', 1), (r'Symmetric: \(5\mid x-y\Rightarrow5\mid y-x\)', 1), (r'Transitive: \(x-y=5m\), \(y-z=5n\Rightarrow x-z=5(m+n)\)', 1.5), (r'\([5]=\{-10,-5,0,5,10\}\)', 1.5)],
  model=r'Check the three properties; the class of 5 holds every element of \(A\) that differs from 5 by a multiple of 5.')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
