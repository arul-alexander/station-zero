from lib import Paper
P = Paper(2025, '65/5/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'If \(A=\begin{bmatrix}5&0&0\\0&5&0\\0&0&5\end{bmatrix}\), then \(A^3=\)',
  [r'\(3\begin{bmatrix}5&0&0\\0&5&0\\0&0&5\end{bmatrix}\)', r'\(\begin{bmatrix}125&0&0\\0&125&0\\0&0&125\end{bmatrix}\)', r'\(\begin{bmatrix}15&0&0\\0&15&0\\0&0&15\end{bmatrix}\)', r'\(\begin{bmatrix}5^3&0&0\\0&5&0\\0&0&5\end{bmatrix}\)'], 'B',
  model=r'\(A=5I\), so \(A^3=125I\).')
q(2, 313, 'conditional', 1, r"\(P(A\cup B)=0.9\) and \(P(A\cap B)=0.4\). Find \(P(A')+P(B')\).", ['0.3', '1', '1.3', '0.7'], 'D',
  model=r"\(P(A)+P(B)=P(A\cup B)+P(A\cap B)=1.3\). So \(P(A')+P(B')=2-1.3=0.7\).")
q(3, 303, 'operations', 1, r'\(A=\begin{bmatrix}1&2&3\\-4&3&7\end{bmatrix}\) and \(B=\begin{bmatrix}4&3\\-1&2\\0&5\end{bmatrix}\). Which is correct?',
  [r'only \(AB\) is defined', r'only \(BA\) is defined', r'\(AB\) and \(BA\) are both defined', r'neither \(AB\) nor \(BA\) is defined'], 'C',
  model=r'\(A\) is \(2\times3\) and \(B\) is \(3\times2\): \(AB\) is \(2\times2\) and \(BA\) is \(3\times3\).')
q(4, 304, 'value', 1, r'\(\begin{vmatrix}2x&5\\12&x\end{vmatrix}=\begin{vmatrix}6&-5\\4&3\end{vmatrix}\). Find \(x\).', ['3', '7', '±7', '±3'], 'C',
  model=r'\(2x^2-60=18+20=38\), so \(x^2=49\) and \(x=\pm7\).')
q(5, 305, 'continuity', 1, r'\(f(x)=\begin{cases}\dfrac{\sin^2ax}{x^2},&x\ne0\\1,&x=0\end{cases}\) is continuous at \(x=0\). Find \(a\).', ['1', '−1', '±1', '0'], 'C',
  model=r'\(\dfrac{\sin^2ax}{x^2}=a^2\left(\dfrac{\sin ax}{ax}\right)^2\to a^2\). So \(a^2=1\), \(a=\pm1\).')
q(6, 304, 'value', 1, r'\(A=[a_{ij}]\) is a \(3\times3\) diagonal matrix with \(a_{11}=1\), \(a_{22}=5\), \(a_{33}=-2\). Then \(|A|=\)', ['0', '−10', '10', '1'], 'B',
  model=r'The determinant of a diagonal matrix is the product of its diagonal: \(1\times5\times(-2)=-10\).')
q(7, 302, 'principal-value', 1, r'The principal value of \(\cot^{-1}\left(-\dfrac1{\sqrt3}\right)\) is',
  [r'\(-\dfrac\pi3\)', r'\(-\dfrac{2\pi}3\)', r'\(\dfrac\pi3\)', r'\(\dfrac{2\pi}3\)'], 'D',
  model=r'\(\cot^{-1}(-x)=\pi-\cot^{-1}x\), and \(\cot^{-1}\dfrac1{\sqrt3}=\dfrac\pi3\). So \(\pi-\dfrac\pi3=\dfrac{2\pi}3\) (in the range \((0,\pi)\)).')
q(8, 304, 'value', 1, r'\(\begin{bmatrix}4+x&x-1\\-2&3\end{bmatrix}\) is singular. Find \(x\).', ['0', '1', '−2', '−4'], 'C',
  model=r'\(3(4+x)+2(x-1)=10+5x=0\), so \(x=-2\).')
q(9, 305, 'continuity', 1, r'For the greatest integer function \(f(x)=[x]\), which is correct?',
  [r'continuous but not differentiable at \(x=2\)', r'neither continuous nor differentiable at \(x=2\)', r'continuous and differentiable at \(x=2\)', r'not continuous but differentiable at \(x=2\)'], 'B',
  model=r'\([x]\) jumps from 1 to 2 at \(x=2\): not continuous, so not differentiable.')
q(10, 306, 'maxima-minima', 1, r'The slope of the curve \(y=-x^3+3x^2+8x-20\) is greatest at the point',
  [r'\((1,-10)\)', r'\((1,10)\)', r'\((10,1)\)', r'\((-10,1)\)'], 'A',
  model=r"Slope \(m=-3x^2+6x+8\), with \(m'=-6x+6=0\) at \(x=1\) and \(m''=-6<0\): a maximum. At \(x=1\), \(y=-1+3+8-20=-10\).")
q(11, 307, 'standard', 1, r'\(\displaystyle\int\sqrt{1+\sin x}\,dx=\)',
  [r'\(2\left(-\sin\dfrac x2+\cos\dfrac x2\right)+C\)', r'\(2\left(\sin\dfrac x2-\cos\dfrac x2\right)+C\)', r'\(-2\left(\sin\dfrac x2+\cos\dfrac x2\right)+C\)', r'\(2\left(\sin\dfrac x2+\cos\dfrac x2\right)+C\)'], 'B',
  model=r'\(1+\sin x=\left(\sin\dfrac x2+\cos\dfrac x2\right)^2\). Integrating \(\sin\dfrac x2+\cos\dfrac x2\) gives \(-2\cos\dfrac x2+2\sin\dfrac x2+C\).')
q(12, 307, 'definite', 1, r'\(\displaystyle\int_0^{\pi/2}\cos x\,e^{\sin x}\,dx=\)', ['0', r'\(1-e\)', r'\(e-1\)', 'e'], 'C',
  model=r'With \(t=\sin x\): \(\displaystyle\int_0^1e^tdt=e-1\).')
q(13, 308, 'area-curve', 1, r'The area enclosed by \(y=x|x|\), the \(x\)-axis and \(x=-2\), \(x=2\) is',
  [r'\(\dfrac83\)', r'\(\dfrac{16}3\)', '0', '8'], 'B',
  model=r'The curve is \(-x^2\) for \(x<0\) and \(x^2\) for \(x\ge0\); the two pieces have equal area. \(2\displaystyle\int_0^2x^2dx=\dfrac{16}3\). (The signed integral is 0, but area counts both parts.)')
q(14, 309, 'linear', 1, r'The integrating factor of \(\left(\dfrac{e^{-2\sqrt x}}{\sqrt x}-\dfrac y{\sqrt x}\right)\dfrac{dx}{dy}=1\) is',
  [r'\(e^{-1/\sqrt x}\)', r'\(e^{2/\sqrt x}\)', r'\(e^{2\sqrt x}\)', r'\(e^{-2\sqrt x}\)'], 'C',
  model=r'Rewrite: \(\dfrac{dy}{dx}+\dfrac{y}{\sqrt x}=\dfrac{e^{-2\sqrt x}}{\sqrt x}\). IF \(=e^{\int x^{-1/2}dx}=e^{2\sqrt x}\).')
q(15, 309, 'order-degree', 1, r'Find the sum of the order and degree of \(\left[1+\left(\dfrac{dy}{dx}\right)^2\right]^3=\dfrac{d^2y}{dx^2}\).', ['2', r'\(\dfrac52\)', '3', '4'], 'C',
  model=r'Highest derivative \(y\'\'\) appears to power 1: order 2, degree 1. Sum 3.'.replace("\\'", "'"))
q(16, 312, 'corner-point', 1, r'For \(Z=3x+2y\) with \(x+2y\le10\), \(3x+y\le15\), \(x,y\ge0\): the lines meet the axes at \(A(0,5)\), \(B(0,15)\), \(D(10,0)\), \(E(5,0)\), and each other at \(C(4,3)\); \(O\) is the origin. The feasible region is',
  [r'\(ABC\)', r'\(AOEC\)', r'\(CED\)', r'the open region \(BCD\)'], 'B',
  model=r'Both are "\(\le\)" constraints, so the region is on the origin side of both lines: bounded by \(O\), \(A(0,5)\) on \(x+2y=10\), \(C(4,3)\), and \(E(5,0)\) on \(3x+y=15\).')
q(17, 310, 'basics', 1, r'\(\vec a\) is the position vector of \((2,-3)\). If \(\overrightarrow{AB}=\vec a\) and \(A=(-4,5)\), then \(B=\)',
  [r'\((-2,-2)\)', r'\((2,-2)\)', r'\((-2,2)\)', r'\((2,2)\)'], 'C',
  model=r'\(B=A+\vec a=(-4+2,\,5-3)=(-2,2)\).')
q(18, 310, 'dot', 1, r'\((\vec a-\vec b)\cdot(\vec a+\vec b)=512\) and \(|\vec a|=3|\vec b|\). Find \(|\vec a|\) and \(|\vec b|\).',
  ['48 and 16', '3 and 1', '24 and 8', '6 and 2'], 'C',
  model=r'\(|\vec a|^2-|\vec b|^2=9|\vec b|^2-|\vec b|^2=8|\vec b|^2=512\), so \(|\vec b|=8\), \(|\vec a|=24\).')
q(19, 312, 'corner-point', 1, r'Assertion (A): Minimise \(Z=50x+70y\) subject to \(2x+y\ge8\), \(x+2y\ge10\), \(x,y\ge0\). The feasible region is unbounded with corners \(A(0,8)\), \(B(2,4)\), \(C(10,0)\), and \(Z\) has minimum value 380 at \(B(2,4)\).<br>Reason (R): The region \(50x+70y<380\) has no point in common with the feasible region.',
  ans='A', ar=True,
  model=r'\(Z(A)=560\), \(Z(B)=380\), \(Z(C)=500\). For an unbounded region the smallest corner value 380 is the minimum only if the open half-plane \(50x+70y<380\) misses the region, which it does. So (R) is exactly why (A) holds.')
q(20, 301, 'function-types', 1, r'Assertion (A): \(A=\{x\in\mathbb R:-1\le x\le1\}\) and \(f:A\to A\), \(f(x)=x^2\). Then \(f\) is not onto.<br>Reason (R): For \(y=-1\in A\), \(x=\pm\sqrt{-1}\notin A\).',
  ans='A', ar=True,
  model=r'\(x^2\ge0\), so negative values such as \(-1\) are never reached. (R) gives that missing value, which explains (A).')

# Section B
q(21, 302, 'domain-range', 2, r'Find the domain of \(f(x)=\cos^{-1}(x^2-4)\).',
  scheme=[(r'\(-1\le x^2-4\le1\)', 1), (r'\(3\le x^2\le5\)', 0.5), (r'\(x\in[-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\)', 0.5)],
  model=r'Need \(-1\le x^2-4\le1\), i.e. \(3\le x^2\le5\): \(x\in[-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\).')
q(22, 306, 'rate', 2, r'The surface area of a spherical balloon increases at 5 mm²/s. Find the rate at which its volume increases when the radius is 8 mm.',
  scheme=[(r'\(S=4\pi r^2\Rightarrow\dfrac{dr}{dt}=\dfrac5{8\pi r}\)', 0.5), (r'\(\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}=\dfrac52r\)', 1), (r'\(20\) mm³/s', 0.5)],
  model=r'\(\dfrac{dS}{dt}=8\pi r\dfrac{dr}{dt}=5\), so \(\dfrac{dr}{dt}=\dfrac5{8\pi r}\). \(\dfrac{dV}{dt}=4\pi r^2\cdot\dfrac5{8\pi r}=\dfrac{5r}2=20\) mm³/s at \(r=8\).')
q('23a', 305, 'product-quotient', 2, r'Differentiate \(\dfrac{\sin x}{\sqrt{\cos x}}\) with respect to \(x\).',
  scheme=[(r'Quotient rule', 1.5), (r'\(\dfrac{1+\cos^2x}{2(\cos x)^{3/2}}\)', 0.5)],
  model=r'\(\dfrac{\sqrt{\cos x}\cos x-\sin x\cdot\frac{-\sin x}{2\sqrt{\cos x}}}{\cos x}=\dfrac{2\cos^2x+\sin^2x}{2(\cos x)^{3/2}}=\dfrac{1+\cos^2x}{2(\cos x)^{3/2}}\).')
q('23b', 305, 'second-derivative', 2, r'If \(y=5\cos x-3\sin x\), prove that \(\dfrac{d^2y}{dx^2}+y=0\).',
  scheme=[(r"\(y'=-5\sin x-3\cos x\)", 1), (r"\(y''=-5\cos x+3\sin x=-y\)", 1)],
  model=r"\(y'=-5\sin x-3\cos x\), \(y''=-5\cos x+3\sin x=-y\). So \(y''+y=0\).")
q('24a', 310, 'cross', 2, r'Find a vector of magnitude 5 perpendicular to both \(3\hat i-2\hat j+\hat k\) and \(4\hat i+3\hat j-2\hat k\).',
  scheme=[(r'\(\vec a\times\vec b=\hat i+10\hat j+17\hat k\)', 0.5), (r'\(|\vec a\times\vec b|=\sqrt{390}\)', 0.5), (r'Unit vector \(\dfrac{1}{\sqrt{390}}(\hat i+10\hat j+17\hat k)\)', 0.5), (r'\(\dfrac5{\sqrt{390}}(\hat i+10\hat j+17\hat k)\)', 0.5)],
  model=r'\(\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\3&-2&1\\4&3&-2\end{vmatrix}=\hat i+10\hat j+17\hat k\), magnitude \(\sqrt{390}\). Answer: \(\pm\dfrac5{\sqrt{390}}(\hat i+10\hat j+17\hat k)\).')
q('24b', 310, 'cross', 2, r'\(\vec a\cdot\vec b=\vec a\cdot\vec c\) and \(\vec a\times\vec b=\vec a\times\vec c\), with \(\vec a\ne\vec0\). Show that \(\vec b=\vec c\).',
  scheme=[(r'\(\vec a\cdot(\vec b-\vec c)=0\): \(\vec b=\vec c\) or \(\vec a\perp(\vec b-\vec c)\)', 1), (r'\(\vec a\times(\vec b-\vec c)=\vec0\): \(\vec b=\vec c\) or \(\vec a\parallel(\vec b-\vec c)\)', 0.5), (r'Cannot be both, so \(\vec b=\vec c\)', 0.5)],
  model=r'Let \(\vec d=\vec b-\vec c\). Then \(\vec a\cdot\vec d=0\) and \(\vec a\times\vec d=\vec0\). If \(\vec d\ne\vec0\) it would be both perpendicular and parallel to the non-zero \(\vec a\), which is impossible. So \(\vec d=\vec0\), \(\vec b=\vec c\).')
q(25, 310, 'basics', 2, r'Two lanterns hang on a straight wire from \(A(4,1,-2)\) to \(B(6,2,-3)\) at the points that trisect \(AB\). Find their coordinates.',
  scheme=[(r'\(P\) divides \(AB\) in \(1:2\): \(\left(\dfrac{14}3,\dfrac43,-\dfrac73\right)\)', 1), (r'\(Q\) divides \(AB\) in \(2:1\): \(\left(\dfrac{16}3,\dfrac53,-\dfrac83\right)\)', 1)],
  model=r'\(P=\dfrac{2A+B}3=\left(\dfrac{14}3,\dfrac43,-\dfrac73\right)\) and \(Q=\dfrac{A+2B}3=\left(\dfrac{16}3,\dfrac53,-\dfrac83\right)\).')

# Section C
q(26, 306, 'increasing', 3, r'Find the values of \(a\) for which \(f(x)=\sqrt3\sin x-\cos x-2ax+6\) is decreasing on \(\mathbb R\).',
  scheme=[(r"\(f'(x)=\sqrt3\cos x+\sin x-2a\le0\)", 1), (r'\(2\cos\left(x-\dfrac\pi6\right)\le2a\)', 1), (r'\(a\ge1\)', 1)],
  model=r"\(f'(x)=\sqrt3\cos x+\sin x-2a=2\cos\left(x-\dfrac\pi6\right)-2a\). For \(f'\le0\) everywhere we need \(a\ge\cos\left(x-\frac\pi6\right)\) for all \(x\), i.e. \(a\ge1\).")
q('27a', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{2x}{(x^2+3)(x^2-5)}\,dx\).',
  scheme=[(r'Put \(x^2=t\)', 0.5), (r'\(\displaystyle\int\left(-\frac1{8(t+3)}+\frac1{8(t-5)}\right)dt\)', 1), (r'\(\dfrac18\left[\log|t-5|-\log|t+3|\right]\)', 1), (r'\(\dfrac18\log\left|\dfrac{x^2-5}{x^2+3}\right|+C\)', 0.5)],
  model=r'With \(t=x^2\): \(\displaystyle\int\frac{dt}{(t+3)(t-5)}=\frac18\int\left(\frac1{t-5}-\frac1{t+3}\right)dt=\frac18\log\left|\frac{x^2-5}{x^2+3}\right|+C\).')
q('27b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_1^4\left(|x-2|+|x-4|\right)dx\).',
  scheme=[(r'\(\displaystyle\int_1^2(2-x)dx+\int_2^4(x-2)dx-\int_1^4(x-4)dx\)', 1.5), (r'Evaluating', 1), (r'\(\dfrac12+2+\dfrac92=7\)', 0.5)],
  model=r'\(\displaystyle\int_1^4|x-2|dx=\frac12+2=\frac52\) (split at 2). On \([1,4]\), \(|x-4|=4-x\): \(\displaystyle\int_1^4(4-x)dx=\frac92\). Total 7.')
q(28, 309, 'homogeneous', 3, r'Find the particular solution of \(\left[x\sin^2\left(\dfrac yx\right)-y\right]dx+x\,dy=0\), given \(y=\dfrac\pi4\) when \(x=1\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac yx-\sin^2\dfrac yx\); put \(y=vx\)', 1), (r'\(-\displaystyle\int\csc^2v\,dv=\int\frac{dx}x\Rightarrow\cot v=\log|x|+c\)', 1), (r'\(c=1\): \(\cot\dfrac yx=\log|x|+1\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac yx-\sin^2\dfrac yx\). With \(y=vx\): \(x\dfrac{dv}{dx}=-\sin^2v\), so \(\cot v=\log|x|+c\). At \(x=1\), \(v=\dfrac\pi4\): \(c=1\). Solution: \(\cot\dfrac yx=\log|x|+1\).')
q(29, 312, 'corner-point', 3, r'Find the point(s) giving the maximum of \(Z=5x+10y\) subject to \(x+2y\le120\), \(x+y\ge60\), \(x-2y\ge0\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and feasible region', 1.5), (r'Corners \((60,30),(120,0),(60,0),(40,20)\) with \(Z\)', 1), (r'Max 600 at every point of the segment from \((60,30)\) to \((120,0)\)', 0.5)],
  model=r'Corners: \(A(60,30)\) (\(x+2y=120\) meets \(x=2y\)): 600; \(B(120,0)\): 600; \(C(60,0)\): 300; \(D(40,20)\) (\(x+y=60\) meets \(x=2y\)): 400. The maximum 600 occurs at \(A\) and \(B\), so at every point of segment \(AB\) (which lies on \(x+2y=120\), parallel to \(Z\)).')
q('30a', 310, 'dot', 3, r'\(\vec a+\vec b+\vec c=\vec0\) with \(|\vec a|=3\), \(|\vec b|=5\), \(|\vec c|=7\). Find the angle between \(\vec a\) and \(\vec b\).',
  scheme=[(r'\(|\vec a+\vec b|=|\vec c|\)', 1), (r'\(9+25+2\vec a\cdot\vec b=49\)', 1), (r'\(\cos\theta=\dfrac12,\ \theta=\dfrac\pi3\)', 1)],
  model=r'\(\vec a+\vec b=-\vec c\), so \(|\vec a|^2+|\vec b|^2+2\vec a\cdot\vec b=49\): \(\vec a\cdot\vec b=\dfrac{15}2=15\cos\theta\). \(\cos\theta=\dfrac12\), \(\theta=\dfrac\pi3\).')
q('30b', 310, 'dot', 3, r'\(\vec a\), \(\vec b\) are unit vectors at angle \(\theta\). Prove that \(\dfrac12|\vec a-\vec b|=\sin\dfrac\theta2\).',
  scheme=[(r'\(|\vec a|=|\vec b|=1\)', 0.5), (r'\(|\vec a-\vec b|^2=2-2\cos\theta\)', 1.5), (r'\(=4\sin^2\dfrac\theta2\)', 0.5), (r'Take square roots', 0.5)],
  model=r'\(|\vec a-\vec b|^2=1+1-2\cos\theta=4\sin^2\dfrac\theta2\). Since \(0\le\frac\theta2\le\frac\pi2\), \(\sin\frac\theta2\ge0\), so \(|\vec a-\vec b|=2\sin\dfrac\theta2\).')
q('31a', 313, 'conditional', 3, r'A student buys a colouring book with probability 0.7 and a box of colours with probability 0.2. The probability that she buys the colouring book, given that she buys the box of colours, is 0.3. Find the probability that she (i) buys both; (ii) buys the box of colours given that she buys the colouring book.',
  scheme=[(r'\(P(A)=0.7,\ P(B)=0.2,\ P(A|B)=0.3\)', 1), (r'(i) \(P(A\cap B)=0.06\)', 1), (r'(ii) \(P(B|A)=\dfrac{0.06}{0.7}=\dfrac3{35}\)', 1)],
  model=r'(i) \(P(A\cap B)=P(A|B)P(B)=0.3\times0.2=0.06\). (ii) \(P(B|A)=\dfrac{0.06}{0.7}=\dfrac3{35}\).')
q('31b', 313, 'random-variable', 3, r'A fruit box has 6 apples and 4 oranges. A person draws a fruit three times, replacing it each time. Find (i) the probability distribution of the number of oranges drawn; (ii) its expectation.',
  scheme=[(r'\(P(\text{orange})=\dfrac25\), \(X=0,1,2,3\)', 1), (r'(i) \(\dfrac{27}{125},\dfrac{54}{125},\dfrac{36}{125},\dfrac8{125}\)', 1), (r'(ii) \(E(X)=\dfrac{150}{125}=\dfrac65\)', 1)],
  model=r'Each draw gives an orange with probability \(\dfrac25\). \(P(0)=\left(\frac35\right)^3=\dfrac{27}{125}\), \(P(1)=3\cdot\frac25\cdot\frac9{25}=\dfrac{54}{125}\), \(P(2)=3\cdot\frac4{25}\cdot\frac35=\dfrac{36}{125}\), \(P(3)=\dfrac8{125}\). \(E(X)=\dfrac{54+72+24}{125}=\dfrac65\).')

# Section D
q(32, 308, 'area-curve', 5, r'Sketch \(y=x^2\). Using integration, find the area bounded by \(y=9\), \(x=0\) and \(y=x^2\) (first quadrant).',
  scheme=[(r'Correct figure and shading', 1.5), (r'Area \(=\displaystyle\int_0^9\sqrt y\,dy\)', 1.5), (r'\(\dfrac23\left[y^{3/2}\right]_0^9\)', 1), (r'\(18\) sq units', 1)],
  model=r'Slice horizontally: from the \(y\)-axis to \(x=\sqrt y\), for \(0\le y\le9\). Area \(=\displaystyle\int_0^9\sqrt y\,dy=\frac23\cdot27=18\) sq units.')
q(33, 304, 'linear-system', 5, r'A workshop made 45 pieces of furniture (chairs, tables, beds) in a day. Beds exceeded chairs by 8, and beds plus chairs were twice the tables. Using the matrix method, find the number of each.',
  scheme=[(r'\(x+y+z=45,\ -x+z=8,\ x-2y+z=0\)', 1.5), (r'\(|A|=6\ne0\)', 0.5), (r'\(X=A^{-1}B\)', 0.5), (r'\(A^{-1}=\dfrac16\begin{bmatrix}2&-3&1\\2&0&-2\\2&3&1\end{bmatrix}\)', 1.5), (r'11 chairs, 15 tables, 19 beds', 1)],
  model=r'\(A=\begin{bmatrix}1&1&1\\-1&0&1\\1&-2&1\end{bmatrix}\), \(|A|=6\), \(A^{-1}=\dfrac16\begin{bmatrix}2&-3&1\\2&0&-2\\2&3&1\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}45\\8\\0\end{bmatrix}=\dfrac16\begin{bmatrix}66\\90\\114\end{bmatrix}\): 11 chairs, 15 tables and 19 beds.')
q('34a', 305, 'parametric', 5, r'For a positive constant \(a\), differentiate \(a^{t+\frac1t}\) with respect to \(\left(t+\dfrac1t\right)^a\) (\(t\ne0\)).',
  scheme=[(r'\(\dfrac{du}{dt}=a^{t+\frac1t}\log a\left(1-\dfrac1{t^2}\right)\)', 2), (r'\(\dfrac{dv}{dt}=a\left(t+\dfrac1t\right)^{a-1}\left(1-\dfrac1{t^2}\right)\)', 2), (r'\(\dfrac{du}{dv}=\dfrac{a^{t+\frac1t}\log a}{a\left(t+\frac1t\right)^{a-1}}\)', 1)],
  model=r'\(\dfrac{du}{dt}=a^{t+1/t}\log a\left(1-\dfrac1{t^2}\right)\) and \(\dfrac{dv}{dt}=a\left(t+\dfrac1t\right)^{a-1}\left(1-\dfrac1{t^2}\right)\). Dividing: \(\dfrac{du}{dv}=\dfrac{a^{t+1/t}\log a}{a\left(t+\frac1t\right)^{a-1}}\) (for \(t\ne\pm1\)).')
q('34b', 305, 'log-diff', 5, r'Find \(\dfrac{dy}{dx}\) if \(y^x+x^y+x^x=a^b\), where \(a\), \(b\) are constants.',
  scheme=[(r'\(u=y^x,\ v=x^y,\ w=x^x\); \(u\'+v\'+w\'=0\)'.replace("\\'", "'"), 1), (r"\(u'=y^x\left(\dfrac xy y'+\log y\right)\)", 1), (r"\(v'=x^y\left(\dfrac yx+\log x\,y'\right)\)", 1), (r"\(w'=x^x(1+\log x)\)", 1), (r"\(y'=-\dfrac{x^x(1+\log x)+y^x\log y+yx^{y-1}}{xy^{x-1}+x^y\log x}\)", 1)],
  model=r"Differentiate each power by logs: \(\dfrac{d}{dx}y^x=y^x\left(\log y+\dfrac xy y'\right)\), \(\dfrac{d}{dx}x^y=x^y\left(\dfrac yx+y'\log x\right)\), \(\dfrac{d}{dx}x^x=x^x(1+\log x)\). Their sum is 0, so \(\dfrac{dy}{dx}=-\dfrac{x^x(1+\log x)+y^x\log y+yx^{y-1}}{xy^{x-1}+x^y\log x}\).")
q('35a', 311, 'line', 5, r'Find the foot of the perpendicular from \((1,1,4)\) to the line \(\dfrac{x+2}5=\dfrac{y+1}2=\dfrac{-z+4}{-3}\).',
  scheme=[(r'General point \(M(5\lambda-2,2\lambda-1,3\lambda+4)\)', 1), (r'\(\overrightarrow{PM}=\langle5\lambda-3,2\lambda-2,3\lambda\rangle\)', 1), (r'\(5(5\lambda-3)+2(2\lambda-2)+3(3\lambda)=0\)', 1), (r'\(\lambda=\dfrac12\)', 1), (r'\(M\left(\dfrac12,0,\dfrac{11}2\right)\)', 1)],
  model=r'\(\dfrac{-z+4}{-3}=\dfrac{z-4}3\), so a point is \((5\lambda-2,\,2\lambda-1,\,3\lambda+4)\) and the direction is \(\langle5,2,3\rangle\). \(\overrightarrow{PM}\cdot\langle5,2,3\rangle=38\lambda-19=0\), \(\lambda=\dfrac12\). Foot \(\left(\dfrac12,0,\dfrac{11}2\right)\).')
q('35b', 311, 'line', 5, r'Find the points on the line \(\dfrac{x-1}3=\dfrac{y+1}2=\dfrac{z-4}3\) at a distance \(2\sqrt2\) units from \((-1,-1,2)\).',
  scheme=[(r'\(P(3\lambda+1,2\lambda-1,3\lambda+4)\)', 1), (r'\((3\lambda+2)^2+(2\lambda)^2+(3\lambda+2)^2=8\)', 1.5), (r'\(22\lambda^2+24\lambda=0\Rightarrow\lambda=0,-\dfrac{12}{11}\)', 1), (r'\((1,-1,4)\) and \(\left(-\dfrac{25}{11},-\dfrac{35}{11},\dfrac8{11}\right)\)', 1.5)],
  model=r'A point is \((3\lambda+1,\,2\lambda-1,\,3\lambda+4)\). Distance squared to \((-1,-1,2)\): \((3\lambda+2)^2+4\lambda^2+(3\lambda+2)^2=22\lambda^2+24\lambda+8=8\), so \(\lambda=0\) or \(-\dfrac{12}{11}\). Points \((1,-1,4)\) and \(\left(-\dfrac{25}{11},-\dfrac{35}{11},\dfrac8{11}\right)\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Wooden box.</b> A closed cuboidal box has a square base of side \(x\) m, height \(y\) m and a fixed volume \(V\). The carpenter wants the least surface area \(S\).<br>(i) Express \(S\) in terms of \(x\) and \(V\). [1]<br>(ii) Find \(\dfrac{dS}{dx}\). [1]<br>(iii)(a) Find the relation between \(x\) and \(y\) for least surface area. [2]<br>OR (iii)(b) If instead \(S\) is fixed, the volume is \(V=\dfrac14(Sx-2x^3)\). Show that \(V\) is greatest for \(x=\sqrt{\dfrac S6}\). [2]',
  scheme=[(r'(i) \(S=2x^2+\dfrac{4V}x\)', 1), (r'(ii) \(\dfrac{dS}{dx}=4\left(x-\dfrac V{x^2}\right)\)', 1), (r'(iii)(a) \(V=x^3\Rightarrow y=x\); \(S\'\'>0\) (or (b): \(V\'=0\) at \(x=\sqrt{S/6}\), \(V\'\'<0\))'.replace("\\'", "'"), 2)],
  model=r"(i) \(V=x^2y\), so \(y=\dfrac V{x^2}\) and \(S=2x^2+4xy=2x^2+\dfrac{4V}x\). (ii) \(\dfrac{dS}{dx}=4x-\dfrac{4V}{x^2}\). (iii)(a) Zero when \(V=x^3\), i.e. \(x^2y=x^3\), \(y=x\); \(S''=4+\dfrac{8V}{x^3}>0\): a minimum (a cube). (iii)(b) \(V'=\dfrac14(S-6x^2)=0\) at \(x=\sqrt{\dfrac S6}\), and \(V''=-3x<0\): a maximum.")
q(37, 301, 'relation-types', 4, r'<b>Roll numbers.</b> \(A\) is the set of 30 students of a Class XII section, and \(f:A\to\mathbb N\), \(f(x)=\) roll number of \(x\) (roll numbers 1 to 30).<br>(i) Is \(f\) bijective? [1]<br>(ii) Give reasons for your answer to (i). [1]<br>(iii)(a) For seating in pairs, \(R=\{(x,y):\) roll numbers satisfy \(y=3x\}\). List \(R\). Is it reflexive, symmetric, transitive? [2]<br>OR (iii)(b) \(R=\{(x,y):y=x^3\}\) on the roll numbers. List \(R\). Is \(R\) a function? [2]',
  scheme=[(r'(i) No', 1), (r'(ii) Range \(\{1,\dots,30\}\ne\mathbb N\): not onto', 1), (r'(iii)(a) \(R=\{(1,3),(2,6),\dots,(10,30)\}\): none of the three (or (b): \(\{(1,1),(2,8),(3,27)\}\), not a function)', 2)],
  model=r'(i) No. (ii) It is one-one, but the range \(\{1,\dots,30\}\) is not all of \(\mathbb N\), so it is not onto. (iii)(a) \(R=\{(1,3),(2,6),(3,9),(4,12),(5,15),(6,18),(7,21),(8,24),(9,27),(10,30)\}\). Not reflexive (\((1,1)\notin R\)); not symmetric (\((1,3)\in R\), \((3,1)\notin R\)); not transitive (\((1,3),(3,9)\in R\) but \((1,9)\notin R\)). (iii)(b) \(R=\{(1,1),(2,8),(3,27)\}\); roll numbers 4 to 30 have no image, so \(R\) is not a function on the set.')
q(38, 313, 'bayes', 4, r'<b>Mixed seeds.</b> A gardener bought 10 brinjal, 12 cabbage and 8 radish seeds, which germinate with probabilities 25%, 35% and 40%. The seeds got mixed and were sown at random.<br>(i) Find the probability that a randomly chosen seed germinates. [2]<br>(ii) Given that the chosen seed germinates, find the probability that it is a cabbage seed. [2]',
  scheme=[(r'\(P(B)=\dfrac{10}{30},\ P(C)=\dfrac{12}{30},\ P(R)=\dfrac8{30}\)', 1), (r'(i) \(\dfrac{990}{3000}=\dfrac{33}{100}\)', 1), (r'(ii) Bayes setup', 1), (r'\(\dfrac{420}{990}=\dfrac{14}{33}\)', 1)],
  model=r'(i) \(P(G)=\dfrac{10(0.25)+12(0.35)+8(0.4)}{30}=\dfrac{2.5+4.2+3.2}{30}=\dfrac{9.9}{30}=\dfrac{33}{100}\). (ii) \(P(C|G)=\dfrac{4.2}{9.9}=\dfrac{14}{33}\).')
P.save()
