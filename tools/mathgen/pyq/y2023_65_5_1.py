from lib import Paper
P = Paper(2023, '65/5/1')
q = P.q

# Section A
q(1, 301, 'relation-types', 1, r'Let \(A=\{3,5\}\). The number of reflexive relations on \(A\) is', ['2', '4', '0', '8'], 'B',
  model=r'\((3,3)\) and \((5,5)\) must be in; each of the other 2 pairs \((3,5)\), \((5,3)\) is free: \(2^2=4\).')
q(2, 302, 'principal-value', 1, r'\(\sin\left[\dfrac\pi3+\sin^{-1}\left(\dfrac12\right)\right]=\)', ['1', r'\(\dfrac12\)', r'\(\dfrac13\)', r'\(\dfrac14\)'], 'A',
  model=r'\(\sin\left(\frac\pi3+\frac\pi6\right)=\sin\frac\pi2=1\).')
q(3, 304, 'inverse', 1, r'For a square matrix \(A\), \(A^2-A+I=O\). Then \(A^{-1}=\)', [r'\(A\)', r'\(A+I\)', r'\(I-A\)', r'\(A-I\)'], 'C',
  model=r'\(A-A^2=I\), i.e. \(A(I-A)=I\).')
q(4, 303, 'operations', 1, r'\(A=\begin{bmatrix}1&0\\2&1\end{bmatrix}\), \(B=\begin{bmatrix}x&0\\1&1\end{bmatrix}\) and \(A=B^2\). Then \(x=\)', ['±1', '−1', '1', '2'], 'C',
  model=r'\(B^2=\begin{bmatrix}x^2&0\\x+1&1\end{bmatrix}\). So \(x^2=1\) and \(x+1=2\): \(x=1\).')
q(5, 304, 'value', 1, r'\(\begin{vmatrix}\alpha&3&4\\1&2&1\\1&4&1\end{vmatrix}=0\). Find \(\alpha\).', ['1', '2', '3', '4'], 'D',
  model=r'\(\alpha(2-4)-3(1-1)+4(4-2)=-2\alpha+8=0\).')
q(6, 305, 'log-diff', 1, r'The derivative of \(x^{2x}\) with respect to \(x\) is', [r'\(x^{2x-1}\)', r'\(2x^{2x}\log x\)', r'\(2x^{2x}(1+\log x)\)', r'\(2x^{2x}(1-\log x)\)'], 'C',
  model=r'\(\log y=2x\log x\), so \(\dfrac{y\'}y=2\log x+2\).'.replace("\\'", "'"))
q(7, 305, 'continuity', 1, r'The greatest integer function \(f(x)=[x]\) is continuous at', [r'\(x=1\)', r'\(x=1.5\)', r'\(x=-2\)', r'\(x=4\)'], 'B',
  model=r'\([x]\) jumps at every integer and is constant between them.')
q(8, 305, 'second-derivative', 1, r'If \(x=A\cos4t+B\sin4t\), then \(\dfrac{d^2x}{dt^2}=\)', [r'\(x\)', r'\(-x\)', r'\(16x\)', r'\(-16x\)'], 'D',
  model=r'Each term picks up a factor \(-16\) on differentiating twice.')
q(9, 306, 'increasing', 1, r'The interval in which \(f(x)=2x^3+9x^2+12x-1\) is decreasing is', [r'\((-1,\infty)\)', r'\((-2,-1)\)', r'\((-\infty,-2)\)', r'\([-1,1]\)'], 'B',
  model=r"\(f'(x)=6(x+1)(x+2)<0\) between \(-2\) and \(-1\).")
q(10, 307, 'standard', 1, r'\(\displaystyle\int\frac{\sec x}{\sec x-\tan x}\,dx=\)', [r'\(\sec x-\tan x+c\)', r'\(\sec x+\tan x+c\)', r'\(\tan x-\sec x+c\)', r'\(-(\sec x+\tan x)+c\)'], 'B',
  model=r'Multiply by \(\sec x+\tan x\): since \(\sec^2x-\tan^2x=1\), the integrand is \(\sec^2x+\sec x\tan x\).')
q(11, 307, 'properties', 1, r'\(\displaystyle\int_{-1}^1\frac{|x-2|}{x-2}\,dx\) (\(x\ne2\)) is', ['1', '−1', '2', '−2'], 'D',
  model=r'On \([-1,1]\), \(x-2<0\), so the integrand is \(-1\). Integral \(-2\).')
q(12, 309, 'order-degree', 1, r'The sum of the order and degree of \(\dfrac{d}{dx}\left[\left(\dfrac{dy}{dx}\right)^3\right]=0\) is', ['2', '3', '5', '0'], 'B',
  model=r"The equation is \(3(y')^2y''=0\): order 2, degree 1, sum 3. (The board paper printed only the expression with no '= 0', and CBSE gave the mark to all who tried; '= 0' is added here.)")
q(13, 310, 'basics', 1, r'\(\vec a=a_1\hat i+a_2\hat j+a_3\hat k\) and \(\vec b=b_1\hat i+b_2\hat j+b_3\hat k\) are collinear if',
  [r'\(a_1b_1+a_2b_2+a_3b_3=0\)', r'\(\dfrac{a_1}{b_1}=\dfrac{a_2}{b_2}=\dfrac{a_3}{b_3}\)', r'\(a_1=b_1,\ a_2=b_2,\ a_3=b_3\)', r'\(a_1+a_2+a_3=b_1+b_2+b_3\)'], 'B',
  model=r'Collinear means \(\vec a=\lambda\vec b\): the components are proportional.')
q(14, 310, 'basics', 1, r'The magnitude of \(6\hat i-2\hat j+3\hat k\) is', ['1', '5', '7', '12'], 'C', model=r'\(\sqrt{36+4+9}=7\).')
q(15, 311, 'direction', 1, r'A line makes 90°, 135° and 45° with the \(x\), \(y\), \(z\) axes. Its direction cosines are',
  [r'\(0,-\dfrac1{\sqrt2},\dfrac1{\sqrt2}\)', r'\(-\dfrac1{\sqrt2},0,\dfrac1{\sqrt2}\)', r'\(\dfrac1{\sqrt2},0,-\dfrac1{\sqrt2}\)', r'\(0,\dfrac1{\sqrt2},\dfrac1{\sqrt2}\)'], 'A',
  model=r'\(\cos90°=0\), \(\cos135°=-\frac1{\sqrt2}\), \(\cos45°=\frac1{\sqrt2}\).')
q(16, 311, 'angle', 1, r'The angle between the lines \(2x=3y=-z\) and \(6x=-y=-4z\) is', ['0°', '30°', '45°', '90°'], 'D',
  model=r'Directions \(\langle3,2,-6\rangle\) and \(\langle2,-12,-3\rangle\); dot product \(6-24+18=0\).')
q(17, 313, 'conditional', 1, r'\(P(A)=\dfrac45\) and \(P(A\cap B)=\dfrac7{10}\). Then \(P(B|A)=\)', [r'\(\dfrac1{10}\)', r'\(\dfrac18\)', r'\(\dfrac78\)', r'\(\dfrac{17}{20}\)'], 'C',
  model=r'\(\dfrac{7/10}{4/5}=\dfrac78\).')
q(18, 313, 'independent', 1, 'Five fair coins are tossed. The probability of at least one head is', [r'\(\dfrac{27}{32}\)', r'\(\dfrac5{32}\)', r'\(\dfrac{31}{32}\)', r'\(\dfrac1{32}\)'], 'C',
  model=r'\(1-\left(\frac12\right)^5=\frac{31}{32}\).')
q(19, 313, 'conditional', 1, r'Assertion (A): Two coins are tossed. The probability of two heads, given at least one head, is \(\dfrac13\).<br>Reason (R): For events \(E\) and \(F\), \(P(F|E)=\dfrac{P(E\cap F)}{P(E)}\).',
  ans='A', ar=True, model=r'\(\dfrac{1/4}{3/4}=\dfrac13\), computed with exactly the formula in (R).')
q(20, 307, 'properties', 1, r'Assertion (A): \(\displaystyle\int_2^8\frac{\sqrt{10-x}}{\sqrt x+\sqrt{10-x}}\,dx=3\).<br>Reason (R): \(\displaystyle\int_a^bf(x)\,dx=\int_a^bf(a+b-x)\,dx\).',
  ans='A', ar=True, model=r'Using (R) with \(a+b=10\), the integrand becomes \(\dfrac{\sqrt x}{\sqrt{10-x}+\sqrt x}\). Adding, \(2I=\displaystyle\int_2^8dx=6\), so \(I=3\).')

# Section B
q(21, 302, 'domain-range', 2, r'Write the domain and range (principal value branch) of \(f(x)=\tan^{-1}x\).',
  scheme=[(r'Domain \(\mathbb R\)', 1), (r'Range \(\left(-\dfrac\pi2,\dfrac\pi2\right)\)', 1)],
  model=r'Domain \(\mathbb R\); range \(\left(-\dfrac\pi2,\dfrac\pi2\right)\) (open, since \(\tan\) is undefined at \(\pm\frac\pi2\)).')
q('22a', 305, 'continuity', 2, r'\(f(x)=\begin{cases}x^2,&x\ge1\\x,&x<1\end{cases}\). Show that \(f\) is not differentiable at \(x=1\).',
  scheme=[(r'LHD \(=\displaystyle\lim\frac{(1-h)-1}{-h}=1\)', 1), (r'RHD \(=\displaystyle\lim\frac{(1+h)^2-1}h=2\)', 0.5), (r'Unequal', 0.5)],
  model=r'\(f(1)=1\). Left derivative 1 (slope of \(x\)); right derivative 2 (slope of \(x^2\) at 1). They differ, so \(f\) is not differentiable at \(x=1\).')
q('22b', 305, 'continuity', 2, r'Find \(\lambda\) if \(f(x)=\begin{cases}\dfrac{\sin^2\lambda x}{x^2},&x\ne0\\1,&x=0\end{cases}\) is continuous at \(x=0\).',
  scheme=[(r'\(\displaystyle\lim_{x\to0}\frac{\sin^2\lambda x}{x^2}=\lambda^2\)', 1), (r'\(\lambda^2=1\Rightarrow\lambda=\pm1\)', 1)],
  model=r'\(\dfrac{\sin^2\lambda x}{x^2}=\lambda^2\left(\dfrac{\sin\lambda x}{\lambda x}\right)^2\to\lambda^2\). Setting this equal to 1: \(\lambda=\pm1\).')
q(23, 308, 'area-curve', 2, r'Sketch the region bounded by \(2x+y=8\), \(y=2\), \(y=4\) and the \(y\)-axis, and find its area using integration.',
  scheme=[(r'Sketch', 0.5), (r'\(\displaystyle\int_2^4\frac{8-y}2\,dy\)', 1), (r'5 sq units', 0.5)],
  model=r'Slice horizontally: \(x=\dfrac{8-y}2\) from \(y=2\) to \(4\). \(\displaystyle\int_2^4\frac{8-y}2dy=\left[4y-\frac{y^2}4\right]_2^4=12-7=5\) sq units.')
q('24a', 310, 'cross', 2, r'\(|\vec a|=3\), \(|\vec b|=\dfrac23\) and \(\vec a\times\vec b\) is a unit vector. Find the angle between \(\vec a\) and \(\vec b\).',
  scheme=[(r'\(|\vec a||\vec b|\sin\theta=1\)', 1), (r'\(\sin\theta=\dfrac12\), \(\theta=\dfrac\pi6\)', 1)],
  model=r'\(3\cdot\frac23\sin\theta=1\Rightarrow\sin\theta=\frac12\). \(\theta=\dfrac\pi6\) (or \(\dfrac{5\pi}6\), which also has \(\sin\theta=\frac12\)).')
q('24b', 310, 'cross', 2, r'Find the area of the parallelogram with adjacent sides \(\vec a=\hat i-\hat j+3\hat k\) and \(\vec b=2\hat i-7\hat j+\hat k\).',
  scheme=[(r'\(\vec a\times\vec b=20\hat i+5\hat j-5\hat k\)', 1), (r'Area \(=\sqrt{450}=15\sqrt2\)', 1)],
  model=r'\(\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\1&-1&3\\2&-7&1\end{vmatrix}=20\hat i+5\hat j-5\hat k\). Area \(=\sqrt{400+25+25}=15\sqrt2\) sq units.')
q(25, 311, 'line', 2, r'Find the vector and Cartesian equations of the line through \(A(1,2,-1)\) parallel to the line \(5x-25=14-7y=35z\).',
  scheme=[(r'\(\dfrac{x-5}{1/5}=\dfrac{y-2}{-1/7}=\dfrac z{1/35}\Rightarrow\) ratios \(7,-5,1\)', 1), (r'\(\dfrac{x-1}7=\dfrac{y-2}{-5}=\dfrac{z+1}1\); \(\vec r=\hat i+2\hat j-\hat k+\lambda(7\hat i-5\hat j+\hat k)\)', 1)],
  model=r'Divide by 35: \(\dfrac{x-5}7=\dfrac{y-2}{-5}=\dfrac z1\), direction \(\langle7,-5,1\rangle\). Line: \(\dfrac{x-1}7=\dfrac{y-2}{-5}=\dfrac{z+1}1\), or \(\vec r=\hat i+2\hat j-\hat k+\lambda(7\hat i-5\hat j+\hat k)\).')

# Section C
q(26, 303, 'operations', 3, r'If \(A=\begin{bmatrix}1&2&3\\3&-2&1\\4&2&1\end{bmatrix}\), show that \(A^3-23A-40I=O\).',
  scheme=[(r'\(A^2=\begin{bmatrix}19&4&8\\1&12&8\\14&6&15\end{bmatrix}\)', 1), (r'\(A^3=\begin{bmatrix}63&46&69\\69&-6&23\\92&46&63\end{bmatrix}\)', 1), (r'Substitute to get \(O\)', 1)],
  model=r'\(A^2=\begin{bmatrix}19&4&8\\1&12&8\\14&6&15\end{bmatrix}\), \(A^3=\begin{bmatrix}63&46&69\\69&-6&23\\92&46&63\end{bmatrix}\). Then \(A^3-23A-40I\): e.g. \((1,1)\): \(63-23-40=0\); \((1,2)\): \(46-46=0\); \((2,2)\): \(-6+46-40=0\); every entry is 0.')
q('27a', 305, 'parametric', 3, r'Differentiate \(\sec^{-1}\left(\dfrac1{\sqrt{1-x^2}}\right)\) with respect to \(\sin^{-1}\left(2x\sqrt{1-x^2}\right)\) (take \(0<x<\frac1{\sqrt2}\)).',
  scheme=[(r'\(x=\sin\theta\): \(u=\sec^{-1}(\sec\theta)=\theta\)', 1), (r'\(v=\sin^{-1}(\sin2\theta)=2\theta\)', 1), (r'\(\dfrac{du}{dv}=\dfrac12\)', 1)],
  model=r'With \(x=\sin\theta\), \(\theta\in\left(0,\frac\pi4\right)\): \(\frac1{\sqrt{1-x^2}}=\sec\theta\), so \(u=\theta\); \(2x\sqrt{1-x^2}=\sin2\theta\) with \(2\theta\in\left(0,\frac\pi2\right)\), so \(v=2\theta\). \(\dfrac{du}{dv}=\dfrac12\).')
q('27b', 305, 'second-derivative', 3, r'If \(y=\tan x+\sec x\), prove that \(\dfrac{d^2y}{dx^2}=\dfrac{\cos x}{(1-\sin x)^2}\).',
  scheme=[(r"\(y'=\sec^2x+\sec x\tan x=\dfrac{1+\sin x}{\cos^2x}=\dfrac1{1-\sin x}\)", 1.5), (r"\(y''=\dfrac{\cos x}{(1-\sin x)^2}\)", 1.5)],
  model=r"\(y'=\dfrac{1+\sin x}{\cos^2x}=\dfrac{1+\sin x}{(1-\sin x)(1+\sin x)}=\dfrac1{1-\sin x}\). Then \(y''=\dfrac{\cos x}{(1-\sin x)^2}\).")
q('28a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{2\pi}\frac{dx}{1+e^{\sin x}}\).',
  scheme=[(r'Replace \(x\) by \(2\pi-x\): \(\displaystyle\int_0^{2\pi}\frac{e^{\sin x}}{1+e^{\sin x}}dx\)', 1.5), (r'\(2I=2\pi\Rightarrow I=\pi\)', 1.5)],
  model=r'\(\sin(2\pi-x)=-\sin x\) and \(\dfrac1{1+e^{-s}}=\dfrac{e^s}{1+e^s}\). Adding the two forms: \(2I=\displaystyle\int_0^{2\pi}1\,dx=2\pi\), so \(I=\pi\).')
q('28b', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^4}{(x-1)(x^2+1)}\,dx\).',
  scheme=[(r'\(\dfrac{x^4}{(x-1)(x^2+1)}=x+1+\dfrac1{(x-1)(x^2+1)}\)', 1), (r'\(\dfrac1{(x-1)(x^2+1)}=\dfrac1{2(x-1)}-\dfrac{x+1}{2(x^2+1)}\)', 1), (r'\(\dfrac{x^2}2+x+\dfrac12\log|x-1|-\dfrac14\log(x^2+1)-\dfrac12\tan^{-1}x+C\)', 1)],
  model=r'Since \((x-1)(x^2+1)(x+1)=x^4-1\), \(\dfrac{x^4}{(x-1)(x^2+1)}=x+1+\dfrac1{(x-1)(x^2+1)}\), and \(\dfrac1{(x-1)(x^2+1)}=\dfrac{1/2}{x-1}-\dfrac{\frac12x+\frac12}{x^2+1}\). Answer: \(\dfrac{x^2}2+x+\dfrac12\log|x-1|-\dfrac14\log(x^2+1)-\dfrac12\tan^{-1}x+C\).')
q(29, 308, 'area-curve', 3, r'Using integration, find the area of the region \(\{(x,y):y^2\le2x,\ y\ge x-4\}\).',
  scheme=[(r'Meet where \(y^2=2(y+4)\): \(y=-2,4\)', 1), (r'\(\displaystyle\int_{-2}^4\left[(y+4)-\frac{y^2}2\right]dy\)', 1), (r'18 sq units', 1)],
  model=r'Slice horizontally: from the parabola \(x=\frac{y^2}2\) to the line \(x=y+4\), for \(-2\le y\le4\). \(\displaystyle\int_{-2}^4\left(y+4-\frac{y^2}2\right)dy=\left[\frac{y^2}2+4y-\frac{y^3}6\right]_{-2}^4=\frac{40}3+\frac{14}3=18\) sq units.')
q('30a', 311, 'line', 3, r'Find the foot of the perpendicular from \(P(0,2,3)\) to the line \(\dfrac{x+3}5=\dfrac{y-1}2=\dfrac{z+4}3\).',
  scheme=[(r'\(M(5\lambda-3,2\lambda+1,3\lambda-4)\)', 1), (r'\(\overrightarrow{PM}\cdot\langle5,2,3\rangle=0\Rightarrow\lambda=1\)', 1), (r'\(M(2,3,-1)\)', 1)],
  model=r'\(\overrightarrow{PM}=\langle5\lambda-3,2\lambda-1,3\lambda-7\rangle\). Dot with \(\langle5,2,3\rangle\): \(38\lambda-38=0\), \(\lambda=1\). Foot \((2,3,-1)\).')
q('30b', 310, 'dot', 3, r'\(\vec a+\vec b+\vec c=\vec0\) with \(|\vec a|=3\), \(|\vec b|=4\), \(|\vec c|=2\). Find \(\mu=\vec a\cdot\vec b+\vec b\cdot\vec c+\vec c\cdot\vec a\).',
  scheme=[(r'\(|\vec a+\vec b+\vec c|^2=0\)', 1), (r'\(9+16+4+2\mu=0\)', 1), (r'\(\mu=-\dfrac{29}2\)', 1)],
  model=r'\(0=|\vec a+\vec b+\vec c|^2=9+16+4+2\mu\), so \(\mu=-\dfrac{29}2\).')
q(31, 311, 'shortest-distance', 3, r'Find the distance between the lines \(\vec r=\hat i+2\hat j-4\hat k+\lambda(2\hat i+3\hat j+6\hat k)\) and \(\vec r=3\hat i+3\hat j-5\hat k+\mu(4\hat i+6\hat j+12\hat k)\).',
  scheme=[(r'Parallel, \(\vec b=2\hat i+3\hat j+6\hat k\)', 0.5), (r'\((\vec a_2-\vec a_1)\times\vec b=9\hat i-14\hat j+4\hat k\)', 1.5), (r'\(d=\dfrac{\sqrt{293}}7\)', 1)],
  model=r'The directions are parallel (\(\langle4,6,12\rangle=2\langle2,3,6\rangle\)). \(\vec a_2-\vec a_1=\langle2,1,-1\rangle\); \(\langle2,1,-1\rangle\times\langle2,3,6\rangle=\langle9,-14,4\rangle\). \(d=\dfrac{\sqrt{81+196+16}}7=\dfrac{\sqrt{293}}7\).')

# Section D
q('32a', 306, 'rate', 5, r'The median of an equilateral triangle increases at \(2\sqrt3\) cm/s. Find the rate at which its side increases.',
  scheme=[(r'Median \(h=\dfrac{\sqrt3}2x\)', 2), (r'\(\dfrac{dh}{dt}=\dfrac{\sqrt3}2\dfrac{dx}{dt}\)', 2), (r'\(\dfrac{dx}{dt}=4\) cm/s', 1)],
  model=r'In an equilateral triangle the median equals the altitude: \(h=\dfrac{\sqrt3}2x\). So \(2\sqrt3=\dfrac{\sqrt3}2\dfrac{dx}{dt}\), giving \(\dfrac{dx}{dt}=4\) cm/s.')
q('32b', 306, 'maxima-minima', 5, 'The sum of two numbers is 5. If the sum of their cubes is least, find the sum of their squares.',
  scheme=[(r'\(S=x^3+(5-x)^3\)', 1), (r"\(S'=3x^2-3(5-x)^2=15(2x-5)\)", 1.5), (r"\(x=\dfrac52\); \(S''>0\)", 1.5), (r'Sum of squares \(\dfrac{25}2\)', 1)],
  model=r"\(S(x)=x^3+(5-x)^3\), \(S'=15(2x-5)=0\) at \(x=\frac52\), \(S''=30>0\): least. Both numbers are \(\frac52\), and the sum of squares is \(2\cdot\frac{25}4=\dfrac{25}2\).")
q(33, 307, 'parts', 5, r'Evaluate \(\displaystyle\int_0^{\pi/2}\sin2x\,\tan^{-1}(\sin x)\,dx\).',
  scheme=[(r'\(t=\sin x\): \(\displaystyle\int_0^12t\tan^{-1}t\,dt\)', 1.5), (r'By parts: \(\left[t^2\tan^{-1}t\right]_0^1-\displaystyle\int_0^1\frac{t^2}{1+t^2}dt\)', 1.5), (r'\(\dfrac\pi4-\left(1-\dfrac\pi4\right)\)', 1), (r'\(\dfrac\pi2-1\)', 1)],
  model=r'\(\sin2x\,dx=2\sin x\cos x\,dx=2t\,dt\). \(\displaystyle\int_0^12t\tan^{-1}t\,dt=\left[t^2\tan^{-1}t\right]_0^1-\int_0^1\left(1-\frac1{1+t^2}\right)dt=\frac\pi4-1+\frac\pi4=\frac\pi2-1\).')
q(34, 312, 'corner-point', 5, r'Solve graphically: maximise \(P=70x+40y\) subject to \(3x+2y\le9\), \(3x+y\le9\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and shading', 3), (r'Corners \((0,0),(3,0),(0,4.5)\) with \(P\)', 1.5), (r'Max 210 at \((3,0)\)', 0.5)],
  model=r'The two lines meet at \((3,0)\) on the \(x\)-axis, so the region is the triangle \((0,0)\), \((3,0)\), \((0,4.5)\). \(P=0,210,180\). Maximum 210 at \(x=3\), \(y=0\).')
q('35a', 313, 'bayes', 5, r'In a multiple-choice test a student knows the answer with probability \(\dfrac35\) and guesses with probability \(\dfrac25\). A guess is correct with probability \(\dfrac13\). Given that the answer is correct, find the probability that the student knew it.',
  scheme=[(r'\(P(K)=\dfrac35,\ P(G)=\dfrac25\)', 1), (r'\(P(C|K)=1,\ P(C|G)=\dfrac13\)', 1), (r'Bayes', 2), (r'\(\dfrac9{11}\)', 1)],
  model=r'\(P(K|C)=\dfrac{\frac35\cdot1}{\frac35+\frac25\cdot\frac13}=\dfrac{9/15}{11/15}=\dfrac9{11}\).')
q('35b', 313, 'random-variable', 5, 'A box has 10 tickets: 2 carry a prize of ₹8, 5 carry ₹4 and 3 carry ₹2. One ticket is drawn at random. Find the mean value of the prize.',
  scheme=[(r'\(X=8,4,2\) with \(\dfrac2{10},\dfrac5{10},\dfrac3{10}\)', 3), (r'Mean \(=\dfrac{16+20+6}{10}=₹4.20\)', 2)],
  model=r'\(E(X)=8\cdot\frac2{10}+4\cdot\frac5{10}+2\cdot\frac3{10}=\dfrac{42}{10}=₹4.20\).')

# Section E
q(36, 301, 'equivalence', 4, r'<b>Bike race.</b> Three boys \(B=\{b_1,b_2,b_3\}\) and two girls \(G=\{g_1,g_2\}\) reach the final.<br>(I) How many relations are possible from \(B\) to \(G\)? [1]<br>(II) How many of these are functions from \(B\) to \(G\)? [1]<br>(III)(a) \(R\) on \(B\): \(\{(x,y):x\) and \(y\) are students of the same sex\(\}\). Is \(R\) an equivalence relation? [2]<br>OR (III)(b) \(f:B\to G\), \(f=\{(b_1,g_1),(b_2,g_2),(b_3,g_1)\}\). Is \(f\) bijective? [2]',
  scheme=[(r'(I) \(2^6=64\)', 1), (r'(II) \(2^3=8\)', 1), (r'(III)(a) \(R=B\times B\): equivalence (or (b): onto but not one-one, so not bijective)', 2)],
  model=r'(I) \(B\times G\) has 6 pairs: \(2^6=64\) relations. (II) Each boy picks one of 2 girls: \(2^3=8\) functions. (III)(a) All of \(B\) are boys, so \(R=B\times B\), which is reflexive, symmetric and transitive: an equivalence relation. (III)(b) \(f(b_1)=f(b_3)\), so not one-one, hence not bijective (it is onto).')
q(37, 304, 'inverse', 4, r'<b>Shopping.</b> Gautam buys 5 pens, 3 bags and 1 instrument box for ₹160. Vikram buys 2 pens, 1 bag and 3 boxes for ₹190. Ankur buys 1 pen, 2 bags and 4 boxes for ₹250.<br>(I) Write this as \(AX=B\). [1]<br>(II) Find \(|A|\). [1]<br>(III)(a) Find \(A^{-1}\). [2]<br>OR (III)(b) Find \(P=A^2-5A\). [2]',
  scheme=[(r'(I) \(\begin{bmatrix}5&3&1\\2&1&3\\1&2&4\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}160\\190\\250\end{bmatrix}\)', 1), (r'(II) \(-22\)', 1), (r'(III)(a) \(-\dfrac1{22}\begin{bmatrix}-2&-10&8\\-5&19&-13\\3&-7&-1\end{bmatrix}\) (or (b): \(\begin{bmatrix}7&5&13\\5&8&2\\8&3&3\end{bmatrix}\))', 2)],
  model=r'(I) With \(x,y,z\) the prices of a pen, bag and box: \(A=\begin{bmatrix}5&3&1\\2&1&3\\1&2&4\end{bmatrix}\), \(B=\begin{bmatrix}160\\190\\250\end{bmatrix}\). (II) \(|A|=5(4-6)-3(8-3)+1(4-1)=-22\). (III)(a) \(A^{-1}=-\dfrac1{22}\begin{bmatrix}-2&-10&8\\-5&19&-13\\3&-7&-1\end{bmatrix}\) (which gives pen ₹10, bag ₹20, box ₹50). (III)(b) \(A^2=\begin{bmatrix}32&20&18\\15&13&17\\13&13&23\end{bmatrix}\), so \(A^2-5A=\begin{bmatrix}7&5&13\\5&8&2\\8&3&3\end{bmatrix}\).')
q(38, 309, 'homogeneous', 4, r'<b>Homogeneous equations.</b> \(\dfrac{dy}{dx}=F(x,y)\) is homogeneous if \(F\) is homogeneous of degree zero; it is then solved with \(y=vx\).<br>(I) Show that \((x^2-y^2)\,dx+2xy\,dy=0\) has the form \(\dfrac{dy}{dx}=g\left(\dfrac yx\right)\). [2]<br>(II) Solve it to find the general solution. [2]',
  scheme=[(r'(I) \(\dfrac{dy}{dx}=\dfrac{(y/x)^2-1}{2(y/x)}\)', 2), (r'(II) \(\displaystyle\int\frac{2v}{1+v^2}dv=-\int\frac{dx}x\)', 1), (r'\(x^2+y^2=Cx\)', 1)],
  model=r'(I) \(\dfrac{dy}{dx}=\dfrac{y^2-x^2}{2xy}=\dfrac{(y/x)^2-1}{2(y/x)}\), a function of \(\frac yx\). (II) With \(y=vx\): \(x\dfrac{dv}{dx}=\dfrac{v^2-1}{2v}-v=-\dfrac{1+v^2}{2v}\). So \(\log(1+v^2)=-\log|x|+c\), i.e. \(x(1+v^2)=C\): \(x^2+y^2=Cx\).')
P.save()
