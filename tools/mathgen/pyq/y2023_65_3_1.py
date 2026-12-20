from lib import Paper
P = Paper(2023, '65/3/1')
q = P.q

# Section A
q(1, 303, 'transpose', 1, r'\(A=\begin{bmatrix}1&4&x\\z&2&y\\-3&-1&3\end{bmatrix}\) is symmetric. Find \(x+y+z\).', ['10', '6', '8', '0'], 'D',
  model=r'Symmetric means \(a_{ij}=a_{ji}\): \(x=-3\), \(y=-1\), \(z=4\). Sum 0.')
q(2, 304, 'properties', 1, r'\(A\cdot(\operatorname{adj}A)=\begin{bmatrix}3&0&0\\0&3&0\\0&0&3\end{bmatrix}\). Find \(|A|+|\operatorname{adj}A|\).', ['12', '9', '3', '27'], 'A',
  model=r'\(A(\operatorname{adj}A)=|A|I\), so \(|A|=3\) and \(|\operatorname{adj}A|=|A|^2=9\). Sum 12.')
q(3, 303, 'transpose', 1, r'\(A\) and \(B\) are skew-symmetric matrices of the same order. \(AB\) is symmetric if', [r'\(AB=O\)', r'\(AB=-BA\)', r'\(AB=BA\)', r'\(BA=O\)'], 'C',
  model=r"\((AB)'=B'A'=(-B)(-A)=BA\). So \(AB\) is symmetric exactly when \(AB=BA\).")
q(4, 303, 'transpose', 1, r"For what \(x\in\left[0,\dfrac\pi2\right]\) is \(A+A'=\sqrt3I\), where \(A=\begin{bmatrix}\cos x&\sin x\\-\sin x&\cos x\end{bmatrix}\)?",
  [r'\(\dfrac\pi3\)', r'\(\dfrac\pi6\)', '0', r'\(\dfrac\pi2\)'], 'B',
  model=r"\(A+A'=\begin{bmatrix}2\cos x&0\\0&2\cos x\end{bmatrix}=\sqrt3I\), so \(\cos x=\dfrac{\sqrt3}2\), \(x=\dfrac\pi6\).")
q(5, 304, 'area', 1, r'\(A\) is the area of the triangle with vertices \((x_1,y_1)\), \((x_2,y_2)\), \((x_3,y_3)\). Which is correct?',
  [r'\(\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}=\pm A\)', r'\(\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}=\pm2A\)', r'\(\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}=\pm\dfrac A2\)', r'\(\begin{vmatrix}x_1&y_1&1\\x_2&y_2&1\\x_3&y_3&1\end{vmatrix}^2=A^2\)'], 'B',
  model=r'Area \(=\dfrac12|\Delta|\), so \(\Delta=\pm2A\).')
q(6, 307, 'standard', 1, r'\(\displaystyle\int2^{x+2}dx=\)', [r'\(2^{x+2}+C\)', r'\(2^{x+2}\log2+C\)', r'\(\dfrac{2^{x+2}}{\log2}+C\)', r'\(2\cdot\dfrac{2^x}{\log2}+C\)'], 'C',
  model=r'\(\displaystyle\int a^u\,du=\frac{a^u}{\log a}\).')
q(7, 307, 'standard', 1, r'\(\displaystyle\int\frac{2\cos2x-1}{1+2\sin x}\,dx=\)', [r'\(x-2\cos x+C\)', r'\(x+2\cos x+C\)', r'\(-x-2\cos x+C\)', r'\(-x+2\cos x+C\)'], 'B',
  model=r'\(2\cos2x-1=1-4\sin^2x=(1-2\sin x)(1+2\sin x)\), so the integrand is \(1-2\sin x\), which integrates to \(x+2\cos x+C\).')
q(8, 309, 'separable', 1, r'The solution of \(\dfrac{dx}x+\dfrac{dy}y=0\) is', [r'\(\dfrac1x+\dfrac1y=C\)', r'\(\log x-\log y=C\)', r'\(xy=C\)', r'\(x+y=C\)'], 'C',
  model=r'\(\log x+\log y=\log C\), so \(xy=C\).')
q(9, 309, 'order-degree', 1, r'The product of the order and degree of \(\dfrac{d^2y}{dx^2}\sin y+\left(\dfrac{dy}{dx}\right)^3\cos y=\sqrt y\) is', ['3', '2', '6', 'not defined'], 'B',
  model=r"Order 2 (from \(y''\)) and degree 1 (the power of \(y''\)). Product 2. The \(\sin y\), \(\cos y\) involve \(y\) only, not its derivatives.")
q(10, 311, 'direction', 1, r'A vector makes \(\dfrac\pi4\) with both the positive \(x\)- and \(y\)-axes. The angle it makes with the positive \(z\)-axis is', [r'\(\dfrac\pi4\)', r'\(\dfrac{3\pi}4\)', r'\(\dfrac\pi2\)', '0'], 'C',
  model=r'\(\cos^2\gamma=1-\frac12-\frac12=0\).')
q(11, 310, 'dot', 1, r'\(\vec a\), \(\vec b\) are non-zero and the projection of \(\vec a\) on \(\vec b\) is 0. The angle between them is', [r'\(\dfrac\pi2\)', r'\(\pi\)', r'\(\dfrac\pi4\)', '0'], 'A',
  model=r'\(\dfrac{\vec a\cdot\vec b}{|\vec b|}=0\Rightarrow\vec a\perp\vec b\).')
q(12, 310, 'basics', 1, r'In \(\triangle ABC\), \(\overrightarrow{AB}=\hat i+\hat j+2\hat k\) and \(\overrightarrow{AC}=3\hat i-\hat j+4\hat k\). \(D\) is the midpoint of \(BC\). Then \(\overrightarrow{AD}=\)',
  [r'\(4\hat i+6\hat k\)', r'\(2\hat i-2\hat j+2\hat k\)', r'\(\hat i-\hat j+\hat k\)', r'\(2\hat i+3\hat k\)'], 'D',
  model=r'\(\overrightarrow{AD}=\dfrac12(\overrightarrow{AB}+\overrightarrow{AC})=\dfrac12(4\hat i+6\hat k)\).')
q(13, 311, 'angle', 1, r'For what \(\lambda\) is the angle between \(\vec r=\hat i+\hat j+\hat k+p(2\hat i+\hat j+2\hat k)\) and \(\vec r=(1+q)\hat i+(1+q\lambda)\hat j+(1+q)\hat k\) equal to \(\dfrac\pi2\)?', ['−4', '4', '2', '−2'], 'A',
  model=r'Directions \(\langle2,1,2\rangle\) and \(\langle1,\lambda,1\rangle\): \(2+\lambda+2=0\), \(\lambda=-4\).')
q(14, 313, 'conditional', 1, r"\(P(A\cap B)=\dfrac18\) and \(P(A')=\dfrac34\). Then \(P(B|A)=\)", [r'\(\dfrac12\)', r'\(\dfrac13\)', r'\(\dfrac16\)', r'\(\dfrac23\)'], 'A',
  model=r'\(P(A)=\frac14\), so \(P(B|A)=\dfrac{1/8}{1/4}=\dfrac12\).')
q(15, 305, 'continuity', 1, r'The value of \(k\) for which \(f(x)=\begin{cases}x^2,&x\ge0\\kx,&x<0\end{cases}\) is differentiable at \(x=0\) is', ['1', '2', 'any real number', '0'], 'D',
  model=r'Right derivative at 0 is \(0\) (from \(x^2\)); left derivative is \(k\). So \(k=0\).')
q(16, 305, 'chain', 1, r'If \(y=\dfrac{\cos x-\sin x}{\cos x+\sin x}\), then \(\dfrac{dy}{dx}=\)',
  [r'\(-\sec^2\left(\dfrac\pi4-x\right)\)', r'\(\sec^2\left(\dfrac\pi4-x\right)\)', r'\(\log\left|\sec\left(\dfrac\pi4-x\right)\right|\)', r'\(-\log\left|\sec\left(\dfrac\pi4-x\right)\right|\)'], 'A',
  model=r'Divide by \(\cos x\): \(y=\dfrac{1-\tan x}{1+\tan x}=\tan\left(\dfrac\pi4-x\right)\), so \(y\'=-\sec^2\left(\dfrac\pi4-x\right)\).'.replace("\\'", "'"))
q(17, 312, 'corner-point', 1, r'The number of feasible solutions of: maximise \(z=15x+30y\) subject to \(3x+y\le12\), \(x+2y\le10\), \(x,y\ge0\), is', ['1', '2', '3', 'infinite'], 'D',
  model='The feasible region is a non-empty polygon, which contains infinitely many points; every one is a feasible solution.')
q(18, 312, 'corner-point', 1, r'A feasible region lies in the first quadrant, on the side of the lines \(x+2y=4\) and \(x+y=3\) away from the origin (unbounded). Which are the constraints?',
  [r'\(x+2y\ge4,\ x+y\le3,\ x,y\ge0\)', r'\(x+2y\le4,\ x+y\le3,\ x,y\ge0\)', r'\(x+2y\ge4,\ x+y\ge3,\ x,y\ge0\)', r'\(x+2y\ge4,\ x+y\ge3,\ x\le0,\ y\le0\)'], 'C',
  model=r'Away from the origin means the origin fails both inequalities: \(0\ge4\) and \(0\ge3\) are false, so both constraints are "\(\ge\)".')
q(19, 302, 'domain-range', 1, r'Assertion (A): The range of \(\sin^{-1}x+2\cos^{-1}x\) is \([0,\pi]\).<br>Reason (R): The principal value branch of \(\sin^{-1}x\) has range \(\left[-\dfrac\pi2,\dfrac\pi2\right]\).',
  ans='D', ar=True, model=r'\(\sin^{-1}x+2\cos^{-1}x=\dfrac\pi2+\cos^{-1}x\), whose range is \(\left[\dfrac\pi2,\dfrac{3\pi}2\right]\). (A) false; (R) true.')
q(20, 311, 'line', 1, r'Assertion (A): The line through \((4,7,8)\) and \((2,3,4)\) is parallel to the line through \((-1,-2,1)\) and \((1,2,5)\).<br>Reason (R): Lines \(\vec r=\vec a_1+\lambda\vec b_1\) and \(\vec r=\vec a_2+\mu\vec b_2\) are parallel if \(\vec b_1\cdot\vec b_2=0\).',
  ans='C', ar=True, model=r'Both directions are multiples of \(\langle1,2,2\rangle\), so (A) is true. \(\vec b_1\cdot\vec b_2=0\) means perpendicular, not parallel: (R) false.')

# Section B
q(21, 310, 'cross', 2, r'If \(\vec r=3\hat i-2\hat j+6\hat k\), find \((\vec r\times\hat j)\cdot(\vec r\times\hat k)-12\).',
  scheme=[(r'\(\vec r\times\hat j=3\hat k-6\hat i\), \(\vec r\times\hat k=-3\hat j-2\hat i\)', 1.5), (r'\(12-12=0\)', 0.5)],
  model=r'\(\vec r\times\hat j=3\hat k-6\hat i\) and \(\vec r\times\hat k=-3\hat j-2\hat i\). Their dot product is \((-6)(-2)=12\). Answer \(0\).')
q(22, 311, 'angle', 2, r'The angle between the lines \(\dfrac{x-5}\alpha=\dfrac{y+2}{-5}=\dfrac{z+\frac{24}5}\beta\) and \(\dfrac x1=\dfrac y0=\dfrac z1\) is \(\dfrac\pi4\). Find the relation between \(\alpha\) and \(\beta\).',
  scheme=[(r'\(\dfrac1{\sqrt2}=\dfrac{|\alpha+\beta|}{\sqrt2\sqrt{\alpha^2+\beta^2+25}}\)', 1), (r'Squaring: \(2\alpha\beta=25\)', 0.5), (r'\(\alpha\beta=\dfrac{25}2\)', 0.5)],
  model=r'\(\cos\dfrac\pi4=\dfrac{|\alpha+\beta|}{\sqrt{\alpha^2+25+\beta^2}\sqrt2}\). So \((\alpha+\beta)^2=\alpha^2+\beta^2+25\), i.e. \(\alpha\beta=\dfrac{25}2\).')
q(23, 306, 'increasing', 2, r'\(f(x)=a(\tan x-\cot x)\), \(a>0\). Is \(f\) increasing or decreasing in its domain?',
  scheme=[(r"\(f'(x)=a(\sec^2x+\csc^2x)\)", 1), (r"\(>0\): increasing", 1)],
  model=r"\(f'(x)=a(\sec^2x+\csc^2x)>0\) wherever \(f\) is defined, so \(f\) is increasing (on each interval of its domain).")
q('24a', 302, 'principal-value', 2, r'Evaluate \(3\sin^{-1}\dfrac1{\sqrt2}+2\cos^{-1}\dfrac{\sqrt3}2+\cos^{-1}(0)\).',
  scheme=[(r'\(\dfrac{3\pi}4+\dfrac{2\pi}6+\dfrac\pi2\)', 1.5), (r'\(\dfrac{19\pi}{12}\)', 0.5)],
  model=r'\(3\cdot\dfrac\pi4+2\cdot\dfrac\pi6+\dfrac\pi2=\dfrac{9\pi+4\pi+6\pi}{12}=\dfrac{19\pi}{12}\).')
q('24b', 302, 'domain-range', 2, r'Draw the graph of \(f(x)=\sin^{-1}x\), \(x\in\left[-\dfrac1{\sqrt2},\dfrac1{\sqrt2}\right]\), and write its range.',
  scheme=[(r'Correct graph through \(\left(\pm\frac1{\sqrt2},\pm\frac\pi4\right)\)', 1), (r'Range \(\left[-\dfrac\pi4,\dfrac\pi4\right]\)', 1)],
  model=r'The increasing arc of \(\sin^{-1}x\) from \(\left(-\frac1{\sqrt2},-\frac\pi4\right)\) through the origin to \(\left(\frac1{\sqrt2},\frac\pi4\right)\). Range \(\left[-\dfrac\pi4,\dfrac\pi4\right]\).')
q('25a', 305, 'log-diff', 2, r'If \(y=x^{1/x}\), find \(\dfrac{dy}{dx}\) at \(x=1\).',
  scheme=[(r'\(\log y=\dfrac{\log x}x\)', 0.5), (r"\(\dfrac{y'}y=\dfrac{1-\log x}{x^2}\)", 1), (r'At \(x=1\): \(1\)', 0.5)],
  model=r"\(\log y=\dfrac{\log x}x\), so \(y'=x^{1/x}\cdot\dfrac{1-\log x}{x^2}\). At \(x=1\): \(1\cdot1=1\).")
q('25b', 305, 'parametric', 2, r'If \(x=a\sin2t\), \(y=a(\cos2t+\log\tan t)\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(\dfrac{dx}{dt}=2a\cos2t\)', 0.5), (r'\(\dfrac{dy}{dt}=a\left(-2\sin2t+\dfrac{\sec^2t}{\tan t}\right)=\dfrac{2a\cos^22t}{\sin2t}\)', 1), (r'\(\cot2t\)', 0.5)],
  model=r'\(\dfrac{\sec^2t}{\tan t}=\dfrac1{\sin t\cos t}=\dfrac2{\sin2t}\), so \(\dfrac{dy}{dt}=2a\left(\dfrac1{\sin2t}-\sin2t\right)=\dfrac{2a\cos^22t}{\sin2t}\). Dividing by \(2a\cos2t\): \(\dfrac{dy}{dx}=\cot2t\).')

# Section C
q('26a', 309, 'linear', 3, r'Find the general solution of \(\dfrac{d}{dx}(xy^2)=2y(1+x^2)\).',
  scheme=[(r"\(y^2+2xyy'=2y(1+x^2)\Rightarrow y'+\dfrac y{2x}=\dfrac1x+x\)", 0.5), (r'IF \(=\sqrt x\)', 1), (r'\(y\sqrt x=\displaystyle\int\left(\frac1{\sqrt x}+x^{3/2}\right)dx\)', 0.5), (r'\(y\sqrt x=2\sqrt x+\dfrac25x^{5/2}+C\)', 1)],
  model=r"Expanding and dividing by \(2xy\): \(\dfrac{dy}{dx}+\dfrac y{2x}=\dfrac1x+x\). IF \(=e^{\frac12\log x}=\sqrt x\). \(y\sqrt x=\displaystyle\int(x^{-1/2}+x^{3/2})dx=2\sqrt x+\frac25x^{5/2}+C\), i.e. \(y=2+\dfrac25x^2+\dfrac C{\sqrt x}\).")
q('26b', 309, 'homogeneous', 3, r'Solve \(xe^{y/x}-y+x\dfrac{dy}{dx}=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac yx-e^{y/x}\); \(y=vx\)', 1), (r'\(-e^{-v}dv=\dfrac{dx}x\)', 0.5), (r'\(e^{-y/x}=\log|x|+C\)', 1.5)],
  model=r'\(\dfrac{dy}{dx}=\dfrac yx-e^{y/x}\). With \(y=vx\): \(x\dfrac{dv}{dx}=-e^v\), so \(-e^{-v}dv=\dfrac{dx}x\). Integrating: \(e^{-v}=\log|x|+C\), i.e. \(e^{-y/x}=\log|x|+C\).')
q(27, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_1^3\frac{\sqrt{4-x}}{\sqrt x+\sqrt{4-x}}\,dx\).',
  scheme=[(r'Replace \(x\) by \(4-x\)', 1), (r'Add: \(2I=\displaystyle\int_1^3dx\)', 1), (r'\(I=1\)', 1)],
  model=r'Under \(x\to1+3-x=4-x\), the integrand becomes \(\dfrac{\sqrt x}{\sqrt{4-x}+\sqrt x}\). Adding the two forms, \(2I=\displaystyle\int_1^31\,dx=2\), so \(I=1\).')
q(28, 307, 'definite', 3, r'Evaluate \(\displaystyle\int_1^e\frac{dx}{\sqrt{4x^2-(x\log x)^2}}\).',
  scheme=[(r'\(=\displaystyle\int_1^e\frac{dx}{x\sqrt{4-(\log x)^2}}\); \(t=\log x\)', 1.5), (r'\(\displaystyle\int_0^1\frac{dt}{\sqrt{4-t^2}}=\left[\sin^{-1}\frac t2\right]_0^1\)', 0.5), (r'\(\dfrac\pi6\)', 1)],
  model=r'Take \(x\) out of the root: \(\displaystyle\int_1^e\frac{dx}{x\sqrt{4-(\log x)^2}}\). With \(t=\log x\): \(\displaystyle\int_0^1\frac{dt}{\sqrt{4-t^2}}=\sin^{-1}\frac12=\frac\pi6\).')
q('29a', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{\cos x}{\sin3x}\,dx\).',
  scheme=[(r'\(\sin3x=3\sin x-4\sin^3x\); \(t=\sin x\)', 1), (r'\(\displaystyle\int\frac{dt}{t^3\left(\frac3{t^2}-4\right)}\); \(z=\dfrac3{t^2}-4\)', 1), (r'\(-\dfrac16\log\left|3\csc^2x-4\right|+C\)', 1)],
  model=r'With \(t=\sin x\): \(\displaystyle\int\frac{dt}{3t-4t^3}=\int\frac{t^{-3}dt}{3t^{-2}-4}\). Put \(z=3t^{-2}-4\), \(dz=-6t^{-3}dt\): \(-\dfrac16\log|z|+C=-\dfrac16\log\left|3\csc^2x-4\right|+C\).')
q('29b', 307, 'parts', 3, r'Find \(\displaystyle\int x^2\log(x^2+1)\,dx\).',
  scheme=[(r'By parts: \(\dfrac{x^3}3\log(x^2+1)-\displaystyle\int\frac{2x^4}{3(x^2+1)}dx\)', 1.5), (r'\(\dfrac{x^4}{x^2+1}=x^2-1+\dfrac1{x^2+1}\)', 0.5), (r'\(\dfrac{x^3}3\log(x^2+1)-\dfrac23\left[\dfrac{x^3}3-x+\tan^{-1}x\right]+C\)', 1)],
  model=r'\(\displaystyle\int x^2\log(x^2+1)dx=\frac{x^3}3\log(x^2+1)-\frac23\int\frac{x^4}{x^2+1}dx\), and \(\dfrac{x^4}{x^2+1}=x^2-1+\dfrac1{x^2+1}\). Answer: \(\dfrac{x^3}3\log(x^2+1)-\dfrac23\left(\dfrac{x^3}3-x+\tan^{-1}x\right)+C\).')
q(30, 312, 'corner-point', 3, r'Find graphically the minimum of \(z=500x+400y\) subject to \(x+y\le200\), \(x\ge20\), \(y\ge4x\), \(y\ge0\).',
  scheme=[(r'Correct graph', 2), (r'Corners \((20,180),(40,160),(20,80)\) with \(z\)', 1)],
  model=r'Corners: \((20,80)\) (\(x=20\) meets \(y=4x\)): 42000; \((40,160)\) (\(y=4x\) meets \(x+y=200\)): 84000; \((20,180)\): 82000. Minimum 42000 at \(x=20\), \(y=80\).')
q('31a', 313, 'random-variable', 3, r'A pair of dice is thrown. \(X\) is the absolute difference of the numbers. Find the probability distribution of \(X\).',
  scheme=[(r'\(X=0,\dots,5\)', 1), (r'\(\dfrac6{36},\dfrac{10}{36},\dfrac8{36},\dfrac6{36},\dfrac4{36},\dfrac2{36}\)', 2)],
  model=r'Counting the 36 outcomes: \(P(X=0,1,2,3,4,5)=\dfrac6{36},\dfrac{10}{36},\dfrac8{36},\dfrac6{36},\dfrac4{36},\dfrac2{36}\).')
q('31b', 313, 'bayes', 3, r'Of two coins, one is biased with \(P(\text{head}):P(\text{tail})=1:3\) and the other is fair. A coin is chosen at random and tossed: it shows a head. Find the probability that it is the biased coin.',
  scheme=[(r'\(P(E_1)=P(E_2)=\dfrac12\)', 0.5), (r'\(P(H|E_1)=\dfrac14,\ P(H|E_2)=\dfrac12\)', 1), (r'Bayes', 1), (r'\(\dfrac13\)', 0.5)],
  model=r'\(P(\text{biased}|H)=\dfrac{\frac12\cdot\frac14}{\frac12\cdot\frac14+\frac12\cdot\frac12}=\dfrac{1/4}{3/4}=\dfrac13\).')

# Section D
q(32, 301, 'function-types', 5, r'Show that \(f:\mathbb R\to\mathbb R\), \(f(x)=\dfrac{5x-3}4\) is both one-one and onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow x_1=x_2\): one-one', 2.5), (r'For any \(y\), \(x=\dfrac{4y+3}5\in\mathbb R\) with \(f(x)=y\): onto', 2.5)],
  model=r'One-one: \(\frac{5x_1-3}4=\frac{5x_2-3}4\Rightarrow x_1=x_2\). Onto: for any real \(y\), \(x=\dfrac{4y+3}5\) is real and \(f(x)=y\).')
q(33, 308, 'area-curve', 5, r'The area of the region bounded by \(y=mx\) (\(m>0\)), the curve \(x^2+y^2=4\) and the \(x\)-axis in the first quadrant is \(\dfrac\pi2\). Using integration, find \(m\).',
  scheme=[(r'Figure', 1), (r'Intersection \(x=\dfrac2{\sqrt{1+m^2}}\)', 1), (r'\(\displaystyle\int_0^{2/\sqrt{1+m^2}}mx\,dx+\int_{2/\sqrt{1+m^2}}^2\sqrt{4-x^2}\,dx=\frac\pi2\)', 1.5), (r'\(\sin^{-1}\dfrac1{\sqrt{1+m^2}}=\dfrac\pi4\)', 1), (r'\(m=1\)', 0.5)],
  model=r'They meet at \(x_0=\dfrac2{\sqrt{1+m^2}}\). The region is a circular sector of angle \(\theta\) with \(\tan\theta=m\), so its area is \(\frac12\cdot4\theta=2\theta\). The integrals \(\displaystyle\int_0^{x_0}mx\,dx+\int_{x_0}^2\sqrt{4-x^2}\,dx\) simplify to \(\pi-2\sin^{-1}\frac{x_0}2=\frac\pi2\), so \(\sin^{-1}\dfrac1{\sqrt{1+m^2}}=\dfrac\pi4\), giving \(m=1\).')
q('34a', 303, 'operations', 5, r'If \(A=\begin{bmatrix}1&0&2\\0&2&1\\2&0&3\end{bmatrix}\), show that \(A^3-6A^2+7A+2I=O\).',
  scheme=[(r'\(A^2=\begin{bmatrix}5&0&8\\2&4&5\\8&0&13\end{bmatrix}\)', 1.5), (r'\(A^3=\begin{bmatrix}21&0&34\\12&8&23\\34&0&55\end{bmatrix}\)', 1.5), (r'Substitute and simplify to \(O\)', 2)],
  model=r'\(A^2=\begin{bmatrix}5&0&8\\2&4&5\\8&0&13\end{bmatrix}\), \(A^3=\begin{bmatrix}21&0&34\\12&8&23\\34&0&55\end{bmatrix}\). Then \(A^3-6A^2+7A+2I\): e.g. entry (1,1) \(21-30+7+2=0\), entry (1,3) \(34-48+14=0\), entry (2,2) \(8-24+14+2=0\); every entry is 0.')
q('34b', 304, 'linear-system', 5, r'If \(A=\begin{bmatrix}3&2\\5&-7\end{bmatrix}\), find \(A^{-1}\) and use it to solve \(3x+5y=11\), \(2x-7y=-3\).',
  scheme=[(r'\(|A|=-31\)', 1), (r'\(A^{-1}=-\dfrac1{31}\begin{bmatrix}-7&-2\\-5&3\end{bmatrix}\)', 1.5), (r"System is \(A'X=B\); \(X=(A^{-1})'B\)", 1), (r'\(x=2,\ y=1\)', 1.5)],
  model=r"\(|A|=-21-10=-31\), \(A^{-1}=-\dfrac1{31}\begin{bmatrix}-7&-2\\-5&3\end{bmatrix}\). The system has coefficient matrix \(A'=\begin{bmatrix}3&5\\2&-7\end{bmatrix}\), so \(X=(A')^{-1}B=(A^{-1})'B=-\dfrac1{31}\begin{bmatrix}-7&-5\\-2&3\end{bmatrix}\begin{bmatrix}11\\-3\end{bmatrix}=-\dfrac1{31}\begin{bmatrix}-62\\-31\end{bmatrix}\): \(x=2\), \(y=1\).")
q('35a', 311, 'line', 5, r'Find \(b\) so that the lines \(\dfrac{x-1}2=\dfrac{y-b}3=\dfrac{z-3}4\) and \(\dfrac{x-4}5=\dfrac{y-1}2=z\) intersect, and find their point of intersection.',
  scheme=[(r'\(\begin{vmatrix}3&1-b&-3\\2&3&4\\5&2&1\end{vmatrix}=0\)', 1.5), (r'\(b=2\)', 1), (r'General point \((2\lambda+1,3\lambda+2,4\lambda+3)\) on line 2', 1), (r'\(\lambda=-1\); point \((-1,-1,-1)\)', 1.5)],
  model=r'Coplanarity: \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=\langle3,1-b,-3\rangle\cdot\langle-5,18,-11\rangle=-15+18-18b+33=36-18b=0\), so \(b=2\). A point of line 1 is \((2\lambda+1,3\lambda+2,4\lambda+3)\); putting it in line 2: \(\dfrac{2\lambda-3}5=\dfrac{3\lambda+1}2=4\lambda+3\) gives \(\lambda=-1\). Point \((-1,-1,-1)\).')
q('35b', 311, 'line', 5, r'Find the equations of all sides of the parallelogram \(ABCD\) with vertices \(A(4,7,8)\), \(B(2,3,4)\), \(C(-1,-2,1)\), \(D(1,2,5)\). Also find the foot of the perpendicular from \(A\) to \(CD\).',
  scheme=[(r'\(AB:\ \dfrac{x-4}2=\dfrac{y-7}4=\dfrac{z-8}4\); \(CD:\ \dfrac{x+1}1=\dfrac{y+2}2=\dfrac{z-1}2\)', 1), (r'\(BC:\ \dfrac{x-2}3=\dfrac{y-3}5=\dfrac{z-4}3\); \(DA:\ \dfrac{x-4}3=\dfrac{y-7}5=\dfrac{z-8}3\)', 1), (r'\(P(\lambda-1,2\lambda-2,2\lambda+1)\), \(\overrightarrow{AP}\cdot\langle1,2,2\rangle=0\)', 1.5), (r'\(\lambda=\dfrac{37}9\); \(P\left(\dfrac{28}9,\dfrac{56}9,\dfrac{83}9\right)\)', 1.5)],
  model=r'\(AB\) and \(CD\) have direction \(\langle1,2,2\rangle\); \(BC\) and \(DA\) have \(\langle3,5,3\rangle\). Sides: \(AB:\ \frac{x-4}2=\frac{y-7}4=\frac{z-8}4\), \(BC:\ \frac{x-2}3=\frac{y-3}5=\frac{z-4}3\), \(CD:\ \frac{x+1}1=\frac{y+2}2=\frac{z-1}2\), \(DA:\ \frac{x-4}3=\frac{y-7}5=\frac{z-8}3\). Foot \(P=(\lambda-1,2\lambda-2,2\lambda+1)\): \(\overrightarrow{AP}=\langle\lambda-5,2\lambda-9,2\lambda-7\rangle\), dot with \(\langle1,2,2\rangle\): \(9\lambda-37=0\). \(P\left(\dfrac{28}9,\dfrac{56}9,\dfrac{83}9\right)\).')

# Section E
q(36, 313, 'random-variable', 4, r'<b>Octagonal prism.</b> An octagonal prism with faces numbered 1 to 8 is rolled; \(X\) is the number on the bottom face, with \(P(X)\) for \(X=1,\dots,8\) equal to \(p,2p,2p,p,2p,p^2,2p^2,7p^2+p\).<br>(i) Find \(p\). [1]<br>(ii) Find \(P(X>6)\). [1]<br>(iii)(a) Find \(P(X=3m)\), \(m\) a natural number. [2]<br>OR (iii)(b) Find the mean \(E(X)\). [2]',
  scheme=[(r'(i) \(10p^2+9p=1\Rightarrow p=\dfrac1{10}\)', 1), (r'(ii) \(9p^2+p=\dfrac{19}{100}\)', 1), (r'(iii)(a) \(P(3)+P(6)=\dfrac{21}{100}\) (or (b): \(33p+76p^2=\dfrac{203}{50}\))', 2)],
  model=r'(i) Sum \(=9p+10p^2=1\Rightarrow(10p-1)(p+1)=0\), \(p=\dfrac1{10}\). (ii) \(P(7)+P(8)=9p^2+p=\dfrac{19}{100}\). (iii)(a) \(X=3\) or \(6\): \(2p+p^2=\dfrac{21}{100}\). (iii)(b) \(E(X)=33p+76p^2=3.3+0.76=4.06=\dfrac{203}{50}\).')
q(37, 306, 'maxima-minima', 4, r'<b>Rain-water tank.</b> A tank with a square base of side \(x\) m and depth \(h\) m must hold 250 m³. Land costs ₹5,000 per m², and digging the whole tank costs ₹\(40{,}000h^2\).<br>(i) Find the total cost \(C\) in terms of \(x\). [1]<br>(ii) Find \(\dfrac{dC}{dx}\). [1]<br>(iii)(a) Find \(x\) for least cost. [2]<br>OR (iii)(b) Is \(C(x)\) increasing for \(x>0\)? [2]',
  scheme=[(r'(i) \(C=\dfrac{40000(250)^2}{x^4}+5000x^2\)', 1), (r'(ii) \(-\dfrac{160000(250)^2}{x^5}+10000x\)', 1), (r'(iii)(a) \(x=10\), \(C\'\'>0\) (or (b): decreasing on \((0,10)\), increasing on \((10,\infty)\): neither)'.replace("\\'", "'"), 2)],
  model=r"(i) \(h=\dfrac{250}{x^2}\), so \(C=40000\cdot\dfrac{62500}{x^4}+5000x^2\). (ii) \(\dfrac{dC}{dx}=-\dfrac{10^{10}}{x^5}+10000x\). (iii)(a) Zero when \(x^6=10^6\), \(x=10\); \(C''>0\) there, so least cost at \(x=10\) m. (iii)(b) \(C'<0\) on \((0,10)\) and \(>0\) on \((10,\infty)\), so \(C\) is neither increasing nor decreasing for \(x>0\).")
q(38, 306, 'maxima-minima', 4, r'<b>Volleyball serve.</b> The ball follows \(h(t)=-\dfrac72t^2+\dfrac{13}2t+1\), with \(h\) the height at time \(t\ge0\) seconds.<br>(i) Is \(h(t)\) continuous? Justify. [2]<br>(ii) Find the time at which the height is greatest. [2]',
  scheme=[(r'(i) A polynomial, hence continuous', 2), (r"(ii) \(h'=-7t+\dfrac{13}2=0\Rightarrow t=\dfrac{13}{14}\)", 1), (r"\(h''=-7<0\): maximum", 1)],
  model=r"(i) Yes: \(h\) is a polynomial, and polynomials are continuous everywhere. (ii) \(h'(t)=-7t+\dfrac{13}2=0\) at \(t=\dfrac{13}{14}\) s, and \(h''=-7<0\), so this is the maximum.")
P.save()
