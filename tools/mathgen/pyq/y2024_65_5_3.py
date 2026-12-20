from lib import Paper
P = Paper(2024, '65/5/3')
q, same = P.q, P.same
# Set 3 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

same(R('Q15'), 'Q1')
q(2, 304, 'inverse', 1, r'For \(A=\begin{bmatrix}2&-1&1\\\lambda&2&0\\1&-2&3\end{bmatrix}\) to be invertible, \(\lambda\) must be',
  [r'\(0\)', r'\(10\)', r'\(\mathbb R-\{10\}\)', r'\(\mathbb R-\{-10\}\)'], 'D',
  model=r'\(|A|=2(6)+1(3\lambda)+1(-2\lambda-2)=\lambda+10\). Invertible when \(\lambda\ne-10\).')
same(R('Q16'), 'Q3')
same(R('Q17'), 'Q4')
q(5, 303, 'equality', 1, r'If \(A=\begin{bmatrix}x&0\\1&1\end{bmatrix}\) and \(B=\begin{bmatrix}4&0\\-1&1\end{bmatrix}\), the value of \(x\) for which \(A^2=B\) is',
  [r'\(-2\)', r'\(2\)', r'\(2\) or \(-2\)', r'\(4\)'], 'A',
  model=r'\(A^2=\begin{bmatrix}x^2&0\\x+1&1\end{bmatrix}\). Need \(x^2=4\) and \(x+1=-1\), so \(x=-2\).')
same(R('Q10'), 'Q6')
q(7, 305, 'product-quotient', 1, r'Let \(f(x)=\begin{vmatrix}x^2&\sin x\\p&-1\end{vmatrix}\), where \(p\) is a constant. The value of \(p\) for which \(f^{\prime}(0)=1\) is',
  [r'any real number', r'\(1\)', r'\(0\)', r'\(-1\)'], 'D',
  model=r'\(f(x)=-x^2-p\sin x\), so \(f^{\prime}(0)=-p=1\Rightarrow p=-1\).')
same(R('Q18'), 'Q8')
same(R('Q1'), 'Q9')
same(R('Q3'), 'Q10')
q(11, 307, 'properties', 1, r'If \(\displaystyle\int_{-2}^3x^2\,dx=k\int_0^2x^2\,dx+\int_2^3x^2\,dx\), then \(k\) is',
  [r'\(2\)', r'\(1\)', r'\(0\)', r'\(\dfrac12\)'], 'A',
  model=r'\(\displaystyle\int_{-2}^3=\int_{-2}^0+\int_0^2+\int_2^3\), and \(x^2\) is even, so \(\displaystyle\int_{-2}^0x^2dx=\int_0^2x^2dx\). Hence \(k=2\).')
q(12, 307, 'parts', 1, r'The value of \(\displaystyle\int_1^e\log x\,dx\) is',
  [r'\(0\)', r'\(1\)', r'\(e\)', r'\(e\log e\)'], 'B',
  model=r'\(\left[x\log x-x\right]_1^e=(e-e)-(0-1)=1\).')
q(13, 308, 'area-curve', 1, r'The area bounded by the curve \(y=\sqrt x\), the \(y\)-axis and the lines \(y=0\) and \(y=3\) is',
  [r'\(2\sqrt3\)', r'\(27\)', r'\(9\)', r'\(3\)'], 'C',
  model=r'Integrate along \(y\): \(x=y^2\), area \(=\displaystyle\int_0^3y^2\,dy=9\).')
q(14, 309, 'order-degree', 1, r'The order of \(\dfrac{d^3y}{dx^3}+x\left(\dfrac{dy}{dx}\right)^5=4\log\left(\dfrac{d^4y}{dx^4}\right)\) is',
  ['not defined', r'\(3\)', r'\(4\)', r'\(5\)'], 'C',
  model=r'The highest derivative present is \(\dfrac{d^4y}{dx^4}\), so the order is 4. (It is the degree that is not defined here.)')
same(R('Q4'), 'Q15')
same(R('Q6'), 'Q16')
same(R('Q8'), 'Q17')
same(R('Q9'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

q(21, 302, 'properties', 2, r'Simplify \(\cos^{-1}x+\cos^{-1}\left[\dfrac x2+\dfrac{\sqrt{3-3x^2}}2\right]\), \(\dfrac12\le x\le1\).',
  scheme=[(r'Put \(x=\cos\theta\), \(\theta\in\left[0,\dfrac\pi3\right]\): bracket \(=\cos\theta\cos\dfrac\pi3+\sin\theta\sin\dfrac\pi3=\cos\left(\dfrac\pi3-\theta\right)\)', 1), (r'\(\dfrac\pi3-\theta\in\left[0,\dfrac\pi3\right]\), so the sum \(=\theta+\dfrac\pi3-\theta=\dfrac\pi3\)', 1)],
  model=r'The substitution \(x=\cos\theta\) turns the bracket into a single cosine; the restriction on \(x\) keeps the angle in the principal range.')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'rate', 2, r'The surface area of a cube increases at 72 cm²/s. Find the rate of change of its volume when the edge is 3 cm.',
  scheme=[(r'\(S=6a^2\Rightarrow12a\dfrac{da}{dt}=72\Rightarrow\dfrac{da}{dt}=2\) cm/s at \(a=3\)', 1), (r'\(V=a^3\Rightarrow\dfrac{dV}{dt}=3a^2\dfrac{da}{dt}=54\) cm³/s', 1)],
  model=r'Find the rate of change of the edge first, then use it in \(\frac{dV}{dt}\).')
same(R('Q25'), 'Q24')
same(R('Q22 (a)'), 'Q25 (a)')
same(R('Q22 (b) (OR)'), 'Q25 (b) (OR)')
same(R('Q28 (a)'), 'Q26 (a)')
same(R('Q28 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 305, 'second-derivative', 3, r'If \(y=(\tan^{-1}x)^2\), show that \((x^2+1)^2\dfrac{d^2y}{dx^2}+2x(x^2+1)\dfrac{dy}{dx}=2\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{2\tan^{-1}x}{1+x^2}\Rightarrow(1+x^2)\dfrac{dy}{dx}=2\tan^{-1}x\)', 1), (r'Differentiate: \((1+x^2)\dfrac{d^2y}{dx^2}+2x\dfrac{dy}{dx}=\dfrac2{1+x^2}\)', 1.5), (r'Multiply by \(1+x^2\) to get the result', 0.5)],
  model=r'Clear the denominator before differentiating the second time.')
same(R('Q29 (a)'), 'Q28 (a)')
same(R('Q29 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q26 (a)'), 'Q29 (a)')
same(R('Q26 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 310, 'dot', 3, r'Find the projection of \(\vec b+\vec c\) on \(\vec a\), where \(\vec a=2\hat i+2\hat j+\hat k\), \(\vec b=\hat i+3\hat j+\hat k\) and \(\vec c=\hat i+\hat k\).',
  scheme=[(r'\(\vec b+\vec c=2\hat i+3\hat j+2\hat k\); \(|\vec a|=3\)', 1), (r'Projection \(=\dfrac{(\vec b+\vec c)\cdot\vec a}{|\vec a|}=\dfrac{4+6+2}3=4\)', 2)],
  model=r'Projection on \(\vec a\) is the dot product divided by \(|\vec a|\).')
q(31, 313, 'random-variable', 3, r'An urn has 3 red and 2 white marbles. Two marbles are drawn one by one with replacement. Find the probability distribution of the number of white marbles drawn, and its mean.',
  scheme=[(r'\(P(\text{white})=\dfrac25\) each draw; \(X=0,1,2\)', 0.5), (r'\(P(0)=\dfrac9{25}\), \(P(1)=\dfrac{12}{25}\), \(P(2)=\dfrac4{25}\)', 1.5), (r'Mean \(=\dfrac{12+8}{25}=\dfrac45\)', 1)],
  model=r'With replacement the draws are independent with the same chance \(\frac25\) of white.')
same(R('Q33'), 'Q32')
same(R('Q34 (a)'), 'Q33 (a)')
same(R('Q34 (b) (OR)'), 'Q33 (b) (OR)')
same(R('Q32 (a)'), 'Q34 (a)')
same(R('Q32 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 312, 'corner-point', 5, r'Solve graphically: minimise \(Z=6x+3y\) subject to \(4x+y\ge80\), \(x+5y\ge115\), \(3x+2y\le150\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn: triangle with corners \((2,72)\), \((15,20)\), \((40,15)\)', 2), (r'\(Z=228,\ 150,\ 285\)', 2), (r'Minimum \(Z=150\) at \((15,20)\)', 1)],
  model=r'Find where each pair of boundary lines meets inside the region; the bounded triangle has three corners and the least \(Z\) is at \((15,20)\).')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
