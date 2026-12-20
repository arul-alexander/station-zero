from lib import Paper
P = Paper(2024, '65/2/2')
q, same = P.q, P.same
# Set 2 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 309, 'linear', 1, r'How many solutions does \(\dfrac{dy}{dx}-y=1\) with \(y(0)=1\) have?',
  [r'\(0\)', r'\(1\)', r'\(2\)', 'infinitely many'], 'B',
  model=r'General solution \(y=Ce^x-1\); the condition \(y(0)=1\) fixes \(C=2\). A first-order equation with one initial condition has exactly one solution here: \(y=2e^x-1\).')
same(R('Q8'), 'Q2')
same(R('Q9'), 'Q3')
same(R('Q10'), 'Q4')
same(R('Q11'), 'Q5')
q(6, 303, 'operations', 1, r'How many scalar matrices of order 3 are there with every entry \(-1\), \(0\) or \(1\)?',
  [r'\(1\)', r'\(3\)', r'\(2\)', r'\(3^9\)'], 'B',
  model=r'A scalar matrix is \(kI\): off-diagonal entries are 0 and the diagonal is one value \(k\in\{-1,0,1\}\). So 3 matrices.')
q(7, 305, 'chain', 1, r'\(\dfrac d{dx}\left[\cos(\log x+e^x)\right]\) at \(x=1\) is',
  [r'\(-\sin e\)', r'\(\sin e\)', r'\(-(1+e)\sin e\)', r'\((1+e)\sin e\)'], 'C',
  model=r'Derivative \(-\sin(\log x+e^x)\left(\dfrac1x+e^x\right)\); at \(x=1\): \(-\sin(e)(1+e)\).')
same(R('Q14'), 'Q8')
same(R('Q15'), 'Q9')
same(R('Q16'), 'Q10')
same(R('Q17'), 'Q11')
same(R('Q18'), 'Q12')
same(R('Q1'), 'Q13')
q(14, 301, 'equivalence', 1, r'\(A_1,A_2,\dots,A_n\) are the equivalence classes of an equivalence relation on a set \(A\). Which statement is NOT true?',
  [r'\(\displaystyle\bigcup_{i=1}^nA_i=A\)', r'\(A_i\cap A_j\ne\phi\) for \(i\ne j\)', r'\(x\in A_i\) and \(x\in A_j\Rightarrow A_i=A_j\)', r'All elements of \(A_i\) are related to each other, for every \(i\)'], 'B',
  model=r'Distinct equivalence classes are disjoint, so \(A_i\cap A_j=\phi\) for \(i\ne j\). Statement B is false.')
same(R('Q3'), 'Q15')
same(R('Q4'), 'Q16')
same(R('Q5'), 'Q17')
q(18, 307, 'definite', 1, r'If \(\displaystyle\int_0^2 2e^{2x}\,dx=\int_0^a e^x\,dx\), then \(a\) is',
  [r'\(1\)', r'\(2\)', r'\(4\)', r'\(\dfrac12\)'], 'C',
  model=r'Left side \(=e^4-1\), right side \(=e^a-1\), so \(a=4\).')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q23'), 'Q21')
q(22, 307, 'substitution', 2, r'Evaluate \(\displaystyle\int_0^{a^3}\frac{x^2}{x^6+a^6}\,dx\).',
  scheme=[(r'Put \(x^3=t\), \(x^2dx=\dfrac{dt}3\); limits \(0\) to \(a^9\): \(\dfrac13\displaystyle\int_0^{a^9}\frac{dt}{t^2+(a^3)^2}\)', 1), (r'\(=\dfrac1{3a^3}\left[\tan^{-1}\dfrac t{a^3}\right]_0^{a^9}=\dfrac1{3a^3}\tan^{-1}(a^6)\)', 1)],
  model=r'The substitution \(t=x^3\) turns it into a standard \(\tan^{-1}\) integral. Note the upper limit is \(a^3\), so \(t\) runs to \(a^9\).')
same(R('Q25'), 'Q23')
same(R('Q21 (a)'), 'Q24 (a)')
same(R('Q21 (b) (OR)'), 'Q24 (b) (OR)')
q('25a', 305, 'continuity', 2, r'Check whether \(f(x)=|\cos x|\) is differentiable at \(x=\dfrac\pi2\).',
  scheme=[(r'RHD \(=\displaystyle\lim_{h\to0^+}\frac{|\cos(\frac\pi2+h)|-0}h=\lim\frac{\sin h}h=1\)', 0.5), (r'LHD \(=\displaystyle\lim_{h\to0^+}\frac{|\cos(\frac\pi2-h)|-0}{-h}=-1\)', 1), (r'LHD \(\ne\) RHD: not differentiable at \(\dfrac\pi2\)', 0.5)],
  model=r'\(|\cos x|\) has a corner where \(\cos x\) changes sign; the one-sided slopes are \(-1\) and \(1\).')
q('25b', 305, 'second-derivative', 2, r'If \(y=A\sin2x+B\cos2x\) and \(\dfrac{d^2y}{dx^2}-ky=0\), find \(k\).',
  scheme=[(r'\(\dfrac{dy}{dx}=2A\cos2x-2B\sin2x\), \(\dfrac{d^2y}{dx^2}=-4(A\sin2x+B\cos2x)=-4y\)', 1.5), (r'So \(-4y-ky=0\Rightarrow k=-4\)', 0.5)],
  model=r'Differentiating twice gives \(y^{\prime\prime}=-4y\), so \(k=-4\).')
same(R('Q28 (a)'), 'Q26 (a)')
same(R('Q28 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 310, 'dot', 3, r'If \(\vec a\), \(\vec b\) and \(2\vec a+3\vec b\) are all unit vectors, find the angle between \(\vec a\) and \(\vec b\).',
  scheme=[(r'\(|2\vec a+3\vec b|^2=4|\vec a|^2+9|\vec b|^2+12\,\vec a\cdot\vec b=1\)', 1), (r'\(4+9+12\,\vec a\cdot\vec b=1\Rightarrow\vec a\cdot\vec b=-1\)', 1), (r'\(\cos\theta=-1\Rightarrow\theta=\pi\)', 1)],
  model=r'Square the magnitude of \(2\vec a+3\vec b\); the dot product comes out as \(-1\), so the vectors point in opposite directions.')
same(R('Q30'), 'Q28')
same(R('Q31'), 'Q29')
q('30a', 305, 'log-diff', 3, r'If \(x^{30}y^{20}=(x+y)^{50}\), prove that \(\dfrac{dy}{dx}=\dfrac yx\).',
  scheme=[(r'Take logs: \(30\log x+20\log y=50\log(x+y)\)', 0.5), (r'\(\dfrac{30}x+\dfrac{20}y\dfrac{dy}{dx}=\dfrac{50}{x+y}\left(1+\dfrac{dy}{dx}\right)\)', 1), (r'\(\dfrac{dy}{dx}\cdot\dfrac{20x-30y}{y(x+y)}=\dfrac{20x-30y}{x(x+y)}\Rightarrow\dfrac{dy}{dx}=\dfrac yx\)', 1.5)],
  model=r'Logarithmic differentiation; the factor \(20x-30y\) cancels, leaving \(y/x\).')
q('30b', 305, 'implicit', 3, r'Find \(\dfrac{dy}{dx}\) if \(5^x+5^y=5^{x+y}\).',
  scheme=[(r'\(5^x\log5+5^y\log5\,\dfrac{dy}{dx}=5^{x+y}\log5\left(1+\dfrac{dy}{dx}\right)\)', 1), (r'\(\dfrac{dy}{dx}(5^y-5^{x+y})=5^{x+y}-5^x\)', 1), (r'Using \(5^{x+y}-5^x=5^y\) and \(5^y-5^{x+y}=-5^x\): \(\dfrac{dy}{dx}=-5^{y-x}\)', 1)],
  model=r'Differentiate implicitly, then use the given relation to simplify both brackets.')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
q(32, 311, 'line', 5, r'Find \(p\) for which the lines \(\vec r=\lambda\hat i+(2\lambda+1)\hat j+(3\lambda+2)\hat k\) and \(\vec r=\hat i-3\mu\hat j+(p\mu+7)\hat k\) are perpendicular to each other and also intersect. Find their point of intersection.',
  scheme=[(r'Directions \((1,2,3)\) and \((0,-3,p)\): \(0-6+3p=0\Rightarrow p=2\)', 2), (r'Equate: \(\lambda=1\), \(2\lambda+1=-3\mu\Rightarrow\mu=-1\); check \(3\lambda+2=5=2(-1)+7\)', 2), (r'Point of intersection \((1,3,5)\)', 1)],
  model=r'Perpendicularity fixes \(p=2\); then solve the coordinate equations and check the third one is satisfied.')
q('33a', 304, 'inverse', 5, r'If \(A=\begin{bmatrix}5&0&4\\2&3&2\\1&2&1\end{bmatrix}\) and \(B^{-1}=\begin{bmatrix}1&3&3\\1&4&3\\1&3&4\end{bmatrix}\), find \((AB)^{-1}\). Also find \(|(AB)^{-1}|\).',
  scheme=[(r'\(|A|=-1\); \(A^{-1}=\begin{bmatrix}1&-8&12\\0&-1&2\\-1&10&-15\end{bmatrix}\)', 2), (r'\((AB)^{-1}=B^{-1}A^{-1}=\begin{bmatrix}-2&19&-27\\-2&18&-25\\-3&29&-42\end{bmatrix}\)', 2), (r'\(|(AB)^{-1}|=|B^{-1}|\,|A^{-1}|=1\cdot(-1)=-1\)', 1)],
  model=r'Use \((AB)^{-1}=B^{-1}A^{-1}\): find \(A^{-1}\) by cofactors and multiply.')
q('33b', 304, 'linear-system', 5, r'Given \(A=\begin{bmatrix}1&1&1\\2&3&2\\1&1&2\end{bmatrix}\), find \(A^{-1}\) and use it to solve \(x+y+z=1\), \(2x+3y+2z=2\), \(x+y+2z=4\).',
  scheme=[(r'\(|A|=1\); \(\operatorname{adj}A=\begin{bmatrix}4&-1&-1\\-2&1&0\\-1&0&1\end{bmatrix}=A^{-1}\)', 3), (r'\(X=A^{-1}B=A^{-1}\begin{bmatrix}1\\2\\4\end{bmatrix}\): \(x=-2,\ y=0,\ z=3\)', 2)],
  model=r'The system is \(AX=B\) with this \(A\), so \(X=A^{-1}B\).')
same(R('Q35'), 'Q34')
same(R('Q32 (a)'), 'Q35 (a)')
same(R('Q32 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
