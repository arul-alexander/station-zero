from lib import Paper
P = Paper(2024, '65/4/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'\(\begin{bmatrix}a&c&0\\b&d&0\\0&0&5\end{bmatrix}\) is a scalar matrix. Find \(a+2b+3c+4d\).', ['0', '5', '10', '25'], 'D',
  model=r'A scalar matrix has equal diagonal entries and zeros elsewhere: \(a=d=5\), \(b=c=0\). So \(5+20=25\).')
q(2, 304, 'inverse', 1, r'\(A^{-1}=\dfrac17\begin{bmatrix}2&1\\-3&2\end{bmatrix}\). Then \(A=\)',
  [r'\(7\begin{bmatrix}2&-1\\3&2\end{bmatrix}\)', r'\(\begin{bmatrix}2&-1\\3&2\end{bmatrix}\)', r'\(\dfrac17\begin{bmatrix}2&-1\\3&2\end{bmatrix}\)', r'\(\dfrac1{49}\begin{bmatrix}2&-1\\3&2\end{bmatrix}\)'], 'B',
  model=r'\(A=(A^{-1})^{-1}\). \(|A^{-1}|=\dfrac{4+3}{49}=\dfrac17\), and the adjoint of \(A^{-1}\) is \(\dfrac17\begin{bmatrix}2&-1\\3&2\end{bmatrix}\). Dividing by \(\frac17\) gives \(\begin{bmatrix}2&-1\\3&2\end{bmatrix}\).')
q(3, 303, 'operations', 1, r'\(A=\begin{bmatrix}2&1\\-4&-2\end{bmatrix}\). Then \(I-A+A^2-A^3+\dots=\)',
  [r'\(\begin{bmatrix}-1&-1\\4&3\end{bmatrix}\)', r'\(\begin{bmatrix}3&1\\-4&-1\end{bmatrix}\)', r'\(\begin{bmatrix}0&0\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\0&1\end{bmatrix}\)'], 'A',
  model=r'\(A^2=\begin{bmatrix}4-4&2-2\\-8+8&-4+4\end{bmatrix}=O\), so every higher power is \(O\). The sum is \(I-A=\begin{bmatrix}-1&-1\\4&3\end{bmatrix}\).')
q(4, 304, 'properties', 1, r'\(A=\begin{bmatrix}-2&0&0\\1&2&3\\5&1&-1\end{bmatrix}\). Then \(|A(\operatorname{adj}A)|=\)', [r'\(100I\)', r'\(10I\)', '10', '1000'], 'D',
  model=r'\(A(\operatorname{adj}A)=|A|I\) and \(|A|=-2(-2-3)=10\). So \(|10I|=10^3=1000\) (a number, not a matrix).')
q(5, 303, 'operations', 1, r'\(\begin{bmatrix}1&x\end{bmatrix}\begin{bmatrix}4&0\\-2&0\end{bmatrix}=O\). Find \(x\).', ['−4', '−2', '2', '4'], 'C',
  model=r'The product is \(\begin{bmatrix}4-2x&0\end{bmatrix}\), so \(x=2\).')
q(6, 305, 'parametric', 1, r'The derivative of \(e^{2x}\) with respect to \(e^x\) is', [r'\(e^x\)', r'\(2e^x\)', r'\(2e^{2x}\)', r'\(2e^{3x}\)'], 'B',
  model=r'With \(u=e^x\), \(e^{2x}=u^2\) and \(\dfrac{d}{du}u^2=2u=2e^x\).')
q(7, 305, 'continuity', 1, r'For what \(k\) is \(f(x)=\begin{cases}\dfrac{\sqrt{4+x}-2}x,&x\ne0\\k,&x=0\end{cases}\) continuous at \(x=0\)?', ['0', r'\(\dfrac14\)', '1', '4'], 'B',
  model=r'Rationalise: \(\dfrac{\sqrt{4+x}-2}x=\dfrac1{\sqrt{4+x}+2}\to\dfrac14\).')
q(8, 307, 'definite', 1, r'\(\displaystyle\int_0^3\frac{dx}{\sqrt{9-x^2}}=\)', [r'\(\dfrac\pi6\)', r'\(\dfrac\pi4\)', r'\(\dfrac\pi2\)', r'\(\dfrac\pi{18}\)'], 'C',
  model=r'\(\left[\sin^{-1}\dfrac x3\right]_0^3=\dfrac\pi2\).')
q(9, 309, 'separable', 1, r'The general solution of \(x\,dy+y\,dx=0\) is', [r'\(xy=c\)', r'\(x+y=c\)', r'\(x^2+y^2=c^2\)', r'\(\log y=\log x+c\)'], 'A',
  model=r'\(x\,dy+y\,dx=d(xy)=0\), so \(xy=c\).')
q(10, 309, 'linear', 1, r'The integrating factor of \((x+2y^2)\dfrac{dy}{dx}=y\) (\(y>0\)) is', [r'\(\dfrac1x\)', r'\(x\)', r'\(y\)', r'\(\dfrac1y\)'], 'D',
  model=r'Write it as \(\dfrac{dx}{dy}-\dfrac xy=2y\), linear in \(x\). IF \(=e^{-\int dy/y}=\dfrac1y\).')
q(11, 310, 'dot', 1, r'\(|\vec a|=1\), \(|\vec b|=2\) and \(\vec a\cdot\vec b=\sqrt3\). The angle between \(2\vec a\) and \(-\vec b\) is',
  [r'\(\dfrac\pi6\)', r'\(\dfrac\pi3\)', r'\(\dfrac{5\pi}6\)', r'\(\dfrac{11\pi}6\)'], 'C',
  model=r'\(\cos\theta=\dfrac{\sqrt3}2\), so \(\vec a\) and \(\vec b\) are at \(\frac\pi6\). Reversing \(\vec b\) gives \(\pi-\frac\pi6=\dfrac{5\pi}6\).')
q(12, 310, 'dot', 1, r'The vectors \(\vec a=2\hat i-\hat j+\hat k\), \(\vec b=\hat i-3\hat j-5\hat k\) and \(\vec c=-3\hat i+4\hat j+4\hat k\) represent the sides of',
  ['an equilateral triangle', 'an obtuse-angled triangle', 'an isosceles triangle', 'a right-angled triangle'], 'D',
  model=r'\(\vec a+\vec b+\vec c=\vec0\), so they form a triangle, and \(\vec a\cdot\vec b=2+3-5=0\): a right angle. (Lengths \(\sqrt6,\sqrt{35},\sqrt{41}\) differ.)')
q(13, 310, 'cross', 1, r'\(|\vec a|=a\). Then \(|\vec a\times\hat i|^2+|\vec a\times\hat j|^2+|\vec a\times\hat k|^2=\)', [r'\(a^2\)', r'\(2a^2\)', r'\(3a^2\)', '0'], 'B',
  model=r'With \(\vec a=\langle x,y,z\rangle\): \(|\vec a\times\hat i|^2=y^2+z^2\), and so on. The sum is \(2(x^2+y^2+z^2)=2a^2\).')
q(14, 311, 'line', 1, r'The vector equation of the line through \((1,-1,0)\) parallel to the \(y\)-axis is',
  [r'\(\vec r=\hat i-\hat j+\lambda(\hat i-\hat j)\)', r'\(\vec r=\hat i-\hat j+\lambda\hat j\)', r'\(\vec r=\hat i-\hat j+\lambda\hat k\)', r'\(\vec r=\lambda\hat j\)'], 'B',
  model=r'Point \(\hat i-\hat j\), direction \(\hat j\).')
q(15, 311, 'angle', 1, r'The lines \(\dfrac{1-x}2=\dfrac{y-1}3=\dfrac z1\) and \(\dfrac{2x-3}{2p}=\dfrac y{-1}=\dfrac{z-4}7\) are perpendicular for \(p=\)', [r'\(-\dfrac12\)', r'\(\dfrac12\)', '2', '3'], 'C',
  model=r'Directions \(\langle-2,3,1\rangle\) and \(\langle p,-1,7\rangle\) (since \(\frac{2x-3}{2p}=\frac{x-3/2}p\)). Dot product \(-2p-3+7=0\Rightarrow p=2\).')
q(16, 312, 'corner-point', 1, r'An LPP has the bounded feasible region with corners \(O(0,0)\), \(A(0,50)\), \(B(20,30)\) and \(C(30,0)\). The maximum of \(Z=4x+y\) is', ['50', '110', '120', '170'], 'C',
  model=r'\(Z(A)=50\), \(Z(B)=110\), \(Z(C)=120\).')
q(17, 313, 'random-variable', 1, r'\(X\) takes values 0, 1, 2, 3, 4 with probabilities \(0.1, k, 2k, k, 0.1\). Then \(P(X=2)=\)', [r'\(\dfrac15\)', r'\(\dfrac25\)', r'\(\dfrac45\)', '1'], 'B',
  model=r'\(0.2+4k=1\Rightarrow k=0.2\). \(P(X=2)=2k=0.4=\dfrac25\).')
q(18, 306, 'increasing', 1, r'\(f(x)=kx-\sin x\) is strictly increasing for', [r'\(k>1\)', r'\(k<1\)', r'\(k>-1\)', r'\(k<-1\)'], 'A',
  model=r"\(f'(x)=k-\cos x>0\) for every \(x\) when \(k>1\).")
q(19, 301, 'relation-types', 1, r'Assertion (A): The relation \(R=\{(x,y):x+y\) is a prime number, \(x,y\in\mathbb N\}\) is not reflexive.<br>Reason (R): The number \(2n\) is composite for all natural numbers \(n\).',
  ans='C', ar=True, model=r'\((2,2)\notin R\) since 4 is not prime, so \(R\) is not reflexive: (A) true. For \(n=1\), \(2n=2\) is prime: (R) false.')
q(20, 312, 'corner-point', 1, r'Assertion (A): A bounded feasible region has corners \(P(60,0)\), \(Q(120,0)\), \(R(60,30)\) and \(S(40,20)\). The maximum of \(Z=x+2y\) occurs at infinitely many points.<br>Reason (R): The optimal solution of an LPP with a bounded feasible region must occur at corner points.',
  ans='B', ar=True, model=r'\(Z(P)=60\), \(Z(Q)=120\), \(Z(R)=120\), \(Z(S)=80\). The maximum 120 is at \(Q\) and \(R\), so at every point of segment \(QR\): (A) true. (R) is true but only says a corner is optimal; it does not explain why the whole edge is.')

# Section B
q('21a', 302, 'properties', 2, r'Express \(\tan^{-1}\left(\dfrac{\cos x}{1-\sin x}\right)\), \(-\dfrac\pi2<x<\dfrac\pi2\), in the simplest form.',
  scheme=[(r'\(\dfrac{\cos^2\frac x2-\sin^2\frac x2}{(\cos\frac x2-\sin\frac x2)^2}=\dfrac{1+\tan\frac x2}{1-\tan\frac x2}\)', 0.5), (r'\(=\tan\left(\dfrac\pi4+\dfrac x2\right)\Rightarrow\dfrac\pi4+\dfrac x2\)', 1.5)],
  model=r'\(\dfrac{\cos x}{1-\sin x}=\dfrac{(\cos\frac x2-\sin\frac x2)(\cos\frac x2+\sin\frac x2)}{(\cos\frac x2-\sin\frac x2)^2}=\dfrac{1+\tan\frac x2}{1-\tan\frac x2}=\tan\left(\dfrac\pi4+\dfrac x2\right)\). Since \(\frac\pi4+\frac x2\in(0,\frac\pi2)\), the answer is \(\dfrac\pi4+\dfrac x2\).')
q('21b', 302, 'principal-value', 2, r'Find the value of \(\tan^{-1}(1)+\cos^{-1}\left(-\dfrac12\right)+\sin^{-1}\left(-\dfrac1{\sqrt2}\right)\).',
  scheme=[(r'\(\dfrac\pi4+\dfrac{2\pi}3-\dfrac\pi4\)', 1.5), (r'\(\dfrac{2\pi}3\)', 0.5)],
  model=r'\(\dfrac\pi4+\dfrac{2\pi}3-\dfrac\pi4=\dfrac{2\pi}3\).')
q('22a', 305, 'chain', 2, r'If \(y=\cos^3(\sec^22t)\), find \(\dfrac{dy}{dt}\).',
  scheme=[(r'\(3\cos^2(\sec^22t)\cdot(-\sin(\sec^22t))\cdot\dfrac{d}{dt}\sec^22t\)', 0.5), (r'\(\dfrac{d}{dt}\sec^22t=4\sec^22t\tan2t\)', 1), (r'\(-12\cos^2(\sec^22t)\sin(\sec^22t)\sec^22t\tan2t\)', 0.5)],
  model=r'Chain rule through three layers: \(\dfrac{dy}{dt}=3\cos^2(\sec^22t)\cdot\left(-\sin(\sec^22t)\right)\cdot2\sec2t\cdot\sec2t\tan2t\cdot2=-12\cos^2(\sec^22t)\sin(\sec^22t)\sec^22t\tan2t\).')
q('22b', 305, 'log-diff', 2, r'If \(x^y=e^{x-y}\), prove that \(\dfrac{dy}{dx}=\dfrac{\log x}{(1+\log x)^2}\).',
  scheme=[(r'\(y\log x=x-y\Rightarrow y=\dfrac x{1+\log x}\)', 1), (r'Quotient rule', 1)],
  model=r'Taking logs: \(y\log x=x-y\), so \(y=\dfrac x{1+\log x}\). Then \(\dfrac{dy}{dx}=\dfrac{(1+\log x)-x\cdot\frac1x}{(1+\log x)^2}=\dfrac{\log x}{(1+\log x)^2}\).')
q(23, 306, 'increasing', 2, r'Find the interval in which \(f(x)=x^4-4x^3+10\) is strictly decreasing.',
  scheme=[(r"\(f'(x)=4x^2(x-3)\)", 1), (r"\(f'<0\) for \(x<3\), \(x\ne0\)", 0.5), (r'Strictly decreasing on \((-\infty,3]\)', 0.5)],
  model=r"\(f'(x)=4x^3-12x^2=4x^2(x-3)\), negative for every \(x<3\) except \(x=0\), where it is only zero for an instant. So \(f\) is strictly decreasing on \((-\infty,3]\). (The board also accepts \((-\infty,0)\cup(0,3)\).)")
q(24, 306, 'rate', 2, r'The volume of a cube increases at 6 cm³/s. How fast is its surface area increasing when an edge is 8 cm?',
  scheme=[(r'\(3x^2\dfrac{dx}{dt}=6\Rightarrow\dfrac{dx}{dt}=\dfrac2{x^2}\)', 1), (r'\(\dfrac{dS}{dt}=12x\dfrac{dx}{dt}=\dfrac{24}x=3\) cm²/s', 1)],
  model=r'\(V=x^3\): \(\dfrac{dx}{dt}=\dfrac6{3x^2}=\dfrac2{x^2}\). \(S=6x^2\): \(\dfrac{dS}{dt}=12x\cdot\dfrac2{x^2}=\dfrac{24}x=3\) cm²/s at \(x=8\).')
q(25, 307, 'substitution', 2, r'Find \(\displaystyle\int\frac{dx}{x(x^2-1)}\).',
  scheme=[(r'\(\displaystyle\int\frac{x^{-3}dx}{1-x^{-2}}\); put \(t=1-\dfrac1{x^2}\)', 1), (r'\(\dfrac12\log\left|1-\dfrac1{x^2}\right|+C\)', 1)],
  model=r'Divide top and bottom by \(x^3\): \(\displaystyle\int\frac{x^{-3}}{1-x^{-2}}dx\). With \(t=1-x^{-2}\), \(dt=2x^{-3}dx\): \(\dfrac12\log|t|+C=\dfrac12\log\left|\dfrac{x^2-1}{x^2}\right|+C\).')

# Section C
q(26, 305, 'log-diff', 3, r'If \(y=(\sin x)^x\cdot x^{\sin x}+a^x\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(y=u+a^x\), \(\log u=x\log\sin x+\sin x\log x\)', 0.5), (r"\(\dfrac{u'}u=\log\sin x+x\cot x+\dfrac{\sin x}x+\cos x\log x\)", 1.5), (r'Add \(a^x\log a\)', 1)],
  model=r'Let \(u=(\sin x)^xx^{\sin x}\). \(\log u=x\log\sin x+\sin x\log x\), so \(\dfrac{du}{dx}=u\left[\log\sin x+x\cot x+\dfrac{\sin x}x+\cos x\log x\right]\). Then \(\dfrac{dy}{dx}=(\sin x)^xx^{\sin x}\left[\log\sin x+x\cot x+\dfrac{\sin x}x+\cos x\log x\right]+a^x\log a\).')
q('27a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{\pi/4}\frac{x\,dx}{1+\cos2x+\sin2x}\).',
  scheme=[(r'Replace \(x\) by \(\frac\pi4-x\); \(\cos2x\leftrightarrow\sin2x\)', 0.5), (r'\(2I=\dfrac\pi4\displaystyle\int_0^{\pi/4}\frac{dx}{1+\cos2x+\sin2x}\)', 0.5), (r'\(=\dfrac\pi4\displaystyle\int_0^{\pi/4}\frac{\sec^2x\,dx}{2(1+\tan x)}\)', 1), (r'\(I=\dfrac\pi{16}\log2\)', 1)],
  model=r'Under \(x\to\frac\pi4-x\), \(\cos2x\) and \(\sin2x\) swap, so \(2I=\dfrac\pi4\displaystyle\int_0^{\pi/4}\frac{dx}{2\cos^2x+2\sin x\cos x}=\frac\pi8\int_0^{\pi/4}\frac{\sec^2x}{1+\tan x}dx=\frac\pi8\log2\). So \(I=\dfrac\pi{16}\log2\).')
q('27b', 307, 'special', 3, r'Find \(\displaystyle\int e^x\left[\frac1{(1+x^2)^{3/2}}+\frac x{\sqrt{1+x^2}}\right]dx\).',
  scheme=[(r"\(f=\dfrac x{\sqrt{1+x^2}}\), \(f'=\dfrac1{(1+x^2)^{3/2}}\)", 2), (r'\(e^x\dfrac x{\sqrt{1+x^2}}+C\)', 1)],
  model=r"With \(f(x)=\dfrac x{\sqrt{1+x^2}}\), \(f'(x)=\dfrac{\sqrt{1+x^2}-\frac{x^2}{\sqrt{1+x^2}}}{1+x^2}=\dfrac1{(1+x^2)^{3/2}}\). So the integral is \(e^xf(x)+C=\dfrac{xe^x}{\sqrt{1+x^2}}+C\).")
q(28, 307, 'special', 3, r'Find \(\displaystyle\int\frac{3x+5}{\sqrt{x^2+2x+4}}\,dx\).',
  scheme=[(r'\(3x+5=\dfrac32(2x+2)+2\)', 1), (r'\(3\sqrt{x^2+2x+4}\)', 1), (r'\(2\log\left|x+1+\sqrt{x^2+2x+4}\right|+C\)', 1)],
  model=r'\(3x+5=\dfrac32(2x+2)+2\). The first part gives \(3\sqrt{x^2+2x+4}\); the second is \(2\displaystyle\int\frac{dx}{\sqrt{(x+1)^2+3}}=2\log\left|x+1+\sqrt{x^2+2x+4}\right|\). Answer: \(3\sqrt{x^2+2x+4}+2\log\left|x+1+\sqrt{x^2+2x+4}\right|+C\).')
q('29a', 309, 'separable', 3, r'Find the particular solution of \(\dfrac{dy}{dx}=y\cot2x\), given \(y\left(\dfrac\pi4\right)=2\).',
  scheme=[(r'\(\displaystyle\int\frac{dy}y=\int\cot2x\,dx\)', 1), (r'\(\log|y|=\dfrac12\log|\sin2x|+\log c\Rightarrow y=c\sqrt{\sin2x}\)', 1), (r'\(c=2\): \(y=2\sqrt{\sin2x}\)', 1)],
  model=r'Separate: \(\log|y|=\dfrac12\log|\sin2x|+\log c\), so \(y=c\sqrt{\sin2x}\). At \(x=\frac\pi4\), \(\sin\frac\pi2=1\): \(c=2\). \(y=2\sqrt{\sin2x}\).')
q('29b', 309, 'homogeneous', 3, r'Find the particular solution of \(\left(xe^{y/x}+y\right)dx=x\,dy\), given \(y=1\) when \(x=1\).',
  scheme=[(r'\(\dfrac{dy}{dx}=e^{y/x}+\dfrac yx\); put \(y=vx\)', 1), (r'\(\displaystyle\int e^{-v}dv=\int\frac{dx}x\Rightarrow-e^{-y/x}=\log|x|+c\)', 1), (r'\(c=-e^{-1}\): \(\log|x|+e^{-y/x}=e^{-1}\)', 1)],
  model=r'\(\dfrac{dy}{dx}=e^{y/x}+\dfrac yx\). With \(y=vx\): \(x\dfrac{dv}{dx}=e^v\), so \(-e^{-v}=\log|x|+c\). At \((1,1)\): \(c=-\dfrac1e\). Solution: \(\log|x|+e^{-y/x}=\dfrac1e\).')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=2x+3y\) subject to \(x+y\le6\), \(x\ge2\), \(y\le3\), \(x,y\ge0\).',
  scheme=[(r'Correct graph', 1.5), (r'Corners \((2,3),(3,3),(6,0),(2,0)\) with \(Z\)', 1), (r'Max 15 at \((3,3)\)', 0.5)],
  model=r'Corners: \((2,0)\): 4; \((6,0)\): 12; \((3,3)\) (where \(y=3\) meets \(x+y=6\)): 15; \((2,3)\): 13. Maximum 15 at \(x=3\), \(y=3\).')
q('31a', 313, 'bayes', 3, 'A card from a well-shuffled deck of 52 is lost. A card drawn from the remaining 51 is a king. Find the probability that the lost card was a king.',
  scheme=[(r'\(P(E_1)=\dfrac1{13},\ P(E_2)=\dfrac{12}{13}\)', 1), (r'\(P(A|E_1)=\dfrac3{51},\ P(A|E_2)=\dfrac4{51}\)', 1), (r'\(\dfrac{3}{3+48}=\dfrac1{17}\)', 1)],
  model=r'\(P(\text{lost king}|\text{drew king})=\dfrac{\frac1{13}\cdot\frac3{51}}{\frac1{13}\cdot\frac3{51}+\frac{12}{13}\cdot\frac4{51}}=\dfrac3{3+48}=\dfrac1{17}\).')
q('31b', 313, 'random-variable', 3, 'A biased die is twice as likely to show an even number as an odd number. It is thrown twice. Find the probability distribution of the number of sixes, and its mean.',
  scheme=[(r'Odd faces \(p\), even \(2p\): \(9p=1\), \(P(6)=\dfrac29\)', 1), (r'\(P(0)=\dfrac{49}{81},\ P(1)=\dfrac{28}{81},\ P(2)=\dfrac4{81}\)', 1.5), (r'Mean \(=\dfrac{36}{81}=\dfrac49\)', 0.5)],
  model=r'Each odd face has probability \(p\) and each even face \(2p\): \(9p=1\), so \(P(6)=\dfrac29\). For two throws: \(P(X=0)=\left(\frac79\right)^2=\dfrac{49}{81}\), \(P(X=1)=2\cdot\frac29\cdot\frac79=\dfrac{28}{81}\), \(P(X=2)=\dfrac4{81}\). Mean \(=\dfrac{28+8}{81}=\dfrac49\).')

# Section D
q('32a', 308, 'area-curve', 5, r'Sketch \(y=x|x|\) and, using integration, find the area bounded by this curve, the \(x\)-axis and the lines \(x=-2\) and \(x=2\).',
  scheme=[(r'Correct figure', 1.5), (r'Area \(=2\displaystyle\int_0^2x^2dx\)', 1.5), (r'\(2\left[\dfrac{x^3}3\right]_0^2\)', 1), (r'\(\dfrac{16}3\) sq units', 1)],
  model=r'\(y=x^2\) for \(x\ge0\) and \(-x^2\) for \(x<0\); the two parts are mirror images through the origin. Area \(=2\displaystyle\int_0^2x^2dx=\frac{16}3\) sq units.')
q('32b', 308, 'area-curve', 5, r'Using integration, find the area bounded by the ellipse \(9x^2+25y^2=225\), the lines \(x=-2\), \(x=2\) and the \(x\)-axis.',
  scheme=[(r'Correct figure', 1.5), (r'\(y=\dfrac35\sqrt{25-x^2}\); area \(=\dfrac65\displaystyle\int_0^2\sqrt{25-x^2}\,dx\)', 1.5), (r'\(\dfrac65\left[\dfrac x2\sqrt{25-x^2}+\dfrac{25}2\sin^{-1}\dfrac x5\right]_0^2\)', 1), (r'\(\dfrac{6\sqrt{21}}5+15\sin^{-1}\dfrac25\)', 1)],
  model=r'Upper half: \(y=\dfrac35\sqrt{25-x^2}\). Area (above the axis, \(-2\le x\le2\)) \(=\dfrac65\displaystyle\int_0^2\sqrt{25-x^2}\,dx=\frac65\left[\sqrt{21}+\frac{25}2\sin^{-1}\frac25\right]=\frac{6\sqrt{21}}5+15\sin^{-1}\frac25\) sq units.')
q('33a', 301, 'function-types', 5, r'\(A=\mathbb R-\{5\}\), \(B=\mathbb R-\{1\}\) and \(f:A\to B\), \(f(x)=\dfrac{x-3}{x-5}\). Show that \(f\) is one-one and onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow x_1=x_2\)', 2.5), (r'\(y=\dfrac{x-3}{x-5}\Rightarrow x=\dfrac{5y-3}{y-1}\in A\) for every \(y\ne1\): onto', 2.5)],
  model=r'One-one: \((x_1-3)(x_2-5)=(x_2-3)(x_1-5)\) simplifies to \(-2x_1=-2x_2\). Onto: for \(y\ne1\), \(x=\dfrac{5y-3}{y-1}\) works, and \(x\ne5\) (else \(5y-3=5y-5\)). So every \(y\in B\) has a preimage in \(A\).')
q('33b', 301, 'relation-types', 5, r'Check whether the relation \(S=\{(a,b):a-b+\sqrt2\) is irrational\(\}\) on \(\mathbb R\) is reflexive, symmetric or transitive.',
  scheme=[(r'Reflexive: \(a-a+\sqrt2=\sqrt2\)', 1.5), (r'Not symmetric: \((\sqrt2,1)\in S\), \((1,\sqrt2)\notin S\)', 1.5), (r'Not transitive: \((1,\sqrt3),(\sqrt3,\sqrt2)\in S\), \((1,\sqrt2)\notin S\)', 2)],
  model=r'Reflexive: \(a-a+\sqrt2=\sqrt2\) is irrational. Not symmetric: \(\sqrt2-1+\sqrt2=2\sqrt2-1\) is irrational, but \(1-\sqrt2+\sqrt2=1\) is not. Not transitive: \(1-\sqrt3+\sqrt2\) and \(\sqrt3-\sqrt2+\sqrt2=\sqrt3\) are irrational, but \(1-\sqrt2+\sqrt2=1\) is rational.')
q(34, 304, 'linear-system', 5, r'\(A=\begin{bmatrix}2&1&-3\\3&2&1\\1&2&-1\end{bmatrix}\). Find \(A^{-1}\) and hence solve \(2x+y-3z=13\), \(3x+2y+z=4\), \(x+2y-z=8\).',
  scheme=[(r'\(|A|=-16\ne0\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}-4&-5&7\\4&1&-11\\4&-3&1\end{bmatrix}\)', 1.5), (r'\(A^{-1}=-\dfrac1{16}\operatorname{adj}A\)', 0.5), (r'\(X=A^{-1}B\)', 0.5), (r'\(x=1,\ y=2,\ z=-3\)', 1.5)],
  model=r'\(|A|=2(-2-2)-1(-3-1)-3(6-2)=-16\). \(A^{-1}=-\dfrac1{16}\begin{bmatrix}-4&-5&7\\4&1&-11\\4&-3&1\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}13\\4\\8\end{bmatrix}=-\dfrac1{16}\begin{bmatrix}-16\\-32\\48\end{bmatrix}\): \(x=1\), \(y=2\), \(z=-3\).')
q('35a', 311, 'shortest-distance', 5, r'Find the distance between the line \(\dfrac x2=\dfrac{2y-6}4=\dfrac{1-z}{-1}\) and the parallel line through \((4,0,-5)\).',
  scheme=[(r'Standard form \(\dfrac x2=\dfrac{y-3}2=\dfrac{z-1}1\)', 0.5), (r'Parallel line through \((4,0,-5)\)', 1), (r'\(\vec a_2-\vec a_1=4\hat i-3\hat j-6\hat k\)', 0.5), (r'\((\vec a_2-\vec a_1)\times\vec b=9\hat i-16\hat j+14\hat k\)', 1), (r'\(d=\dfrac{\sqrt{533}}3\)', 2)],
  model=r'The line is \(\dfrac x2=\dfrac{y-3}2=\dfrac{z-1}1\): point \((0,3,1)\), direction \(\langle2,2,1\rangle\). From it to \((4,0,-5)\): \(\langle4,-3,-6\rangle\). \(\langle4,-3,-6\rangle\times\langle2,2,1\rangle=\langle9,-16,14\rangle\), magnitude \(\sqrt{533}\). Distance \(=\dfrac{\sqrt{533}}3\) units.')
q('35b', 311, 'line', 5, r'The lines \(\dfrac{x-1}{-3}=\dfrac{y-2}{2k}=\dfrac{z-3}2\) and \(\dfrac{x-1}{3k}=\dfrac{y-1}1=\dfrac{z-6}{-7}\) are perpendicular. Find \(k\), and the vector equation of the line through \((3,-4,7)\) perpendicular to both.',
  scheme=[(r'Directions \(\langle-3,2k,2\rangle\), \(\langle3k,1,-7\rangle\)', 1), (r'\(-9k+2k-14=0\Rightarrow k=-2\)', 1), (r'\(\langle-3,-4,2\rangle\times\langle-6,1,-7\rangle=\langle26,-33,-27\rangle\)', 2), (r'\(\vec r=3\hat i-4\hat j+7\hat k+\lambda(26\hat i-33\hat j-27\hat k)\)', 1)],
  model=r'Perpendicular: \(-9k+2k-14=0\), \(k=-2\). Directions \(\langle-3,-4,2\rangle\) and \(\langle-6,1,-7\rangle\); their cross product is \(\langle26,-33,-27\rangle\). Line: \(\vec r=3\hat i-4\hat j+7\hat k+\lambda(26\hat i-33\hat j-27\hat k)\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Calculator pricing.</b> A store sells calculators at ₹350 each. A survey shows a lower price \(p\) raises the units sold \(x\), with demand \(p=450-\dfrac x2\).<br>(i) Find the number of units that maximises revenue \(R(x)=xp(x)\), and verify it is a maximum. [2]<br>(ii) What rebate in price should the store give to maximise revenue? [2]',
  scheme=[(r'(i) \(R=450x-\dfrac{x^2}2\), \(R\'=450-x=0\Rightarrow x=450\); \(R\'\'=-1<0\)'.replace("\\'", "'"), 2), (r'(ii) \(p=225\); rebate ₹125', 2)],
  model=r"(i) \(R(x)=450x-\dfrac{x^2}2\), \(R'(x)=450-x=0\) at \(x=450\), and \(R''=-1<0\): maximum. (ii) At \(x=450\), \(p=450-225=₹225\). Rebate \(=350-225=₹125\) per calculator.")
q(37, 310, 'dot', 4, r'<b>Three stars.</b> A telescope is at \(O(0,0,0)\). Stars \(D\), \(A\), \(V\) have position vectors \(2\hat i+3\hat j+4\hat k\), \(7\hat i+5\hat j+8\hat k\) and \(-3\hat i+7\hat j+11\hat k\).<br>(i) How far is star \(V\) from star \(A\)? [1]<br>(ii) Find a unit vector in the direction of \(\overrightarrow{DA}\). [1]<br>(iii)(a) Find \(\angle VDA\). [2]<br>OR (iii)(b) Find the projection of \(\overrightarrow{DV}\) on \(\overrightarrow{DA}\). [2]',
  scheme=[(r'(i) \(\overrightarrow{AV}=-10\hat i+2\hat j+3\hat k\), \(\sqrt{113}\)', 1), (r'(ii) \(\dfrac{5\hat i+2\hat j+4\hat k}{3\sqrt5}\)', 1), (r'(iii)(a) \(\cos^{-1}\dfrac{11}{45\sqrt2}\) (or (b): \(\dfrac{11}{3\sqrt5}\))', 2)],
  model=r'(i) \(\overrightarrow{AV}=\langle-10,2,3\rangle\), length \(\sqrt{113}\) units. (ii) \(\overrightarrow{DA}=\langle5,2,4\rangle\), length \(\sqrt{45}=3\sqrt5\): unit vector \(\dfrac{5\hat i+2\hat j+4\hat k}{3\sqrt5}\). (iii) \(\overrightarrow{DV}=\langle-5,4,7\rangle\) (length \(\sqrt{90}\)), \(\overrightarrow{DV}\cdot\overrightarrow{DA}=-25+8+28=11\). (a) \(\cos\angle VDA=\dfrac{11}{\sqrt{90}\sqrt{45}}=\dfrac{11}{45\sqrt2}\). (b) Projection \(=\dfrac{11}{3\sqrt5}=\dfrac{11\sqrt5}{15}\).')
q(38, 313, 'independent', 4, r'<b>Interview.</b> Rohit, Jaspreet and Alia are selected independently with probabilities \(\dfrac15\), \(\dfrac13\) and \(\dfrac14\).<br>(i) Find the probability that at least one is selected. [1]<br>(ii) \(G\): Jaspreet is selected; \(H\): Rohit is not selected. Find \(P(G|H)\). [1]<br>(iii)(a) Find the probability that exactly one is selected. [2]<br>OR (iii)(b) Find the probability that exactly two are selected. [2]',
  scheme=[(r'(i) \(1-\dfrac45\cdot\dfrac23\cdot\dfrac34=\dfrac35\)', 1), (r'(ii) Independent: \(P(G)=\dfrac13\)', 1), (r'(iii)(a) \(\dfrac{6+12+8}{60}=\dfrac{13}{30}\) (or (b): \(\dfrac{3+2+4}{60}=\dfrac3{20}\))', 2)],
  model=r'(i) \(P(\text{none})=\frac45\cdot\frac23\cdot\frac34=\frac25\), so \(\dfrac35\). (ii) \(G\) and \(H\) are independent, so \(P(G|H)=P(G)=\dfrac13\). (iii)(a) \(\frac15\cdot\frac23\cdot\frac34+\frac45\cdot\frac13\cdot\frac34+\frac45\cdot\frac23\cdot\frac14=\frac{6+12+8}{60}=\dfrac{13}{30}\). (iii)(b) \(\frac15\cdot\frac13\cdot\frac34+\frac15\cdot\frac23\cdot\frac14+\frac45\cdot\frac13\cdot\frac14=\frac{3+2+4}{60}=\dfrac3{20}\).')
P.save()
