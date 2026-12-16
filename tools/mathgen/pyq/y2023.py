from lib import Paper
P = Paper(2023)
q = P.q

# Section A
q(1, 303, 'operations', 1, r'A square matrix \(A\) satisfies \(A^2-3A+I=O\), and \(A^{-1}=xA+yI\). Find \(x+y\).', ['−2', '2', '3', '−3'], 'B',
  model=r'Multiply \(A^2-3A+I=O\) by \(A^{-1}\): \(A-3I+A^{-1}=O\), so \(A^{-1}=-A+3I\). Then \(x=-1,\ y=3\) and \(x+y=2\).')
q(2, 304, 'properties', 1, r'\(A\) is a \(2\times2\) matrix with \(|A|=2\). Find \(|4A^{-1}|\).', ['4', '2', '8', r'\(\dfrac1{32}\)'], 'C',
  model=r'For order 2, \(|kM|=k^2|M|\). So \(|4A^{-1}|=16\cdot\dfrac1{|A|}=16\cdot\dfrac12=8\).')
q(3, 304, 'inverse', 1, r'\(A\) is a \(3\times3\) matrix with \(|\operatorname{adj}A|=64\). What can \(|A|\) be?', ['8 only', '−8 only', '64', '8 or −8'], 'D',
  model=r'\(|\operatorname{adj}A|=|A|^{n-1}=|A|^2=64\), so \(|A|=\pm8\).')
q(4, 303, 'operations', 1, r'\(A=\begin{bmatrix}3&4\\5&2\end{bmatrix}\) and \(2A+B\) is the zero matrix. Find \(B\).',
  [r'\(\begin{bmatrix}6&8\\10&4\end{bmatrix}\)', r'\(\begin{bmatrix}-6&-8\\-10&-4\end{bmatrix}\)', r'\(\begin{bmatrix}5&8\\10&3\end{bmatrix}\)', r'\(\begin{bmatrix}-5&-8\\-10&-3\end{bmatrix}\)'], 'B',
  model=r'\(B=-2A=\begin{bmatrix}-6&-8\\-10&-4\end{bmatrix}\).')
q(5, 307, 'parts', 1, r"\(f'(x)=\log x\). Which of these is \(f(x)\)?", [r'\(-\dfrac1x+C\)', r'\(x(\log x-1)+C\)', r'\(x(\log x+x)+C\)', r'\(\dfrac1x+C\)'], 'B',
  model=r'By parts, \(\int\log x\,dx=x\log x-x+C=x(\log x-1)+C\).')
q(6, 307, 'definite', 1, r'Evaluate \(\displaystyle\int_0^{\pi/6}\sec^2\!\left(x-\frac\pi6\right)dx\).', [r'\(\dfrac1{\sqrt3}\)', r'\(-\dfrac1{\sqrt3}\)', r'\(\sqrt3\)', r'\(-\sqrt3\)'], 'A',
  model=r'\(\left[\tan\left(x-\tfrac\pi6\right)\right]_0^{\pi/6}=\tan0-\tan\left(-\tfrac\pi6\right)=\dfrac1{\sqrt3}\).')
q(7, 309, 'order-degree', 1, r'For \(\dfrac{d^2y}{dx^2}+\left(\dfrac{dy}{dx}\right)^3=\sin y\), what is order + degree?', ['5', '2', '3', '4'], 'C',
  model=r'Order 2 (second derivative), degree 1 (its power), so the sum is 3.')
q(8, 310, 'dot', 1, r'For which \(p\) are \(2\hat i+p\hat j+\hat k\) and \(-4\hat i-6\hat j+26\hat k\) perpendicular?', ['3', '−3', r'\(-\dfrac{17}3\)', r'\(\dfrac{17}3\)'], 'A',
  model=r'Dot product zero: \(-8-6p+26=0\), so \(p=3\).')
q(9, 310, 'cross', 1, r'Find \((\hat i\times\hat j)\cdot\hat j+(\hat j\times\hat i)\cdot\hat k\).', ['2', '0', '1', '−1'], 'D',
  model=r'\(\hat i\times\hat j=\hat k\) and \(\hat k\cdot\hat j=0\); \(\hat j\times\hat i=-\hat k\) and \(-\hat k\cdot\hat k=-1\). Total \(-1\).')
q(10, 310, 'basics', 1, r'\(\vec a+\vec b=\hat i\) and \(\vec a=2\hat i-2\hat j+2\hat k\). Find \(|\vec b|\).', [r'\(\sqrt{14}\)', '3', r'\(\sqrt{12}\)', r'\(\sqrt{17}\)'], 'B',
  model=r'\(\vec b=\hat i-\vec a=-\hat i+2\hat j-2\hat k\), so \(|\vec b|=\sqrt{1+4+4}=3\).')
q(11, 311, 'direction', 1, r'Find the direction cosines of the line \(\dfrac{x-1}{2}=\dfrac{1-y}{3}=\dfrac{2z-1}{12}\).',
  [r'\(\tfrac27,\tfrac37,\tfrac67\)', r'\(\tfrac2{\sqrt{157}},-\tfrac3{\sqrt{157}},\tfrac{12}{\sqrt{157}}\)', r'\(\tfrac27,-\tfrac37,-\tfrac67\)', r'\(\tfrac27,-\tfrac37,\tfrac67\)'], 'D',
  model=r'Rewrite in standard form: \(\dfrac{x-1}{2}=\dfrac{y-1}{-3}=\dfrac{z-\frac12}{6}\). Direction ratios \(2,-3,6\) with length 7, so the cosines are \(\tfrac27,-\tfrac37,\tfrac67\).')
q(12, 313, 'conditional', 1, r'\(P(A|B)=0.3\), \(P(A)=0.4\) and \(P(B)=0.8\). Find \(P(B|A)\).', ['0.6', '0.3', '0.06', '0.4'], 'A',
  model=r'\(P(A\cap B)=0.3\times0.8=0.24\), so \(P(B|A)=\dfrac{0.24}{0.4}=0.6\).')
q(13, 305, 'continuity', 1, r'\(f(x)=3x+5\) for \(x\ge2\) and \(f(x)=kx^2\) for \(x<2\). For which \(k\) is \(f\) continuous?', [r'\(-\dfrac{11}4\)', r'\(\dfrac4{11}\)', '11', r'\(\dfrac{11}4\)'], 'D',
  model=r'Match the two pieces at \(x=2\): \(4k=11\), so \(k=\dfrac{11}4\).')
q(14, 303, 'operations', 1, r'\(A=\begin{bmatrix}0&1\\-1&0\end{bmatrix}\) and \((3I+4A)(3I-4A)=x^2I\). Find \(x\).', [r'\(\pm\sqrt7\)', '0', r'\(\pm5\)', '25'], 'C',
  model=r'\(A^2=-I\). \((3I+4A)(3I-4A)=9I-16A^2=25I\), so \(x^2=25\) and \(x=\pm5\).')
q(15, 309, 'separable', 1, r'Find the general solution of \(x\,dy-(1+x^2)\,dx=dx\).',
  [r'\(y=2x+\dfrac{x^3}3+C\)', r'\(y=2\log x+\dfrac{x^3}3+C\)', r'\(y=\dfrac{x^2}2+C\)', r'\(y=2\log x+\dfrac{x^2}2+C\)'], 'D',
  model=r'\(x\,dy=(2+x^2)dx\), so \(dy=\left(\dfrac2x+x\right)dx\) and \(y=2\log x+\dfrac{x^2}2+C\).')
q(16, 306, 'increasing', 1, r'\(f(x)=a(x-\cos x)\) is strictly decreasing on \(\mathbb{R}\). Where does \(a\) lie?', [r'\(\{0\}\)', r'\((0,\infty)\)', r'\((-\infty,0)\)', r'\((-\infty,\infty)\)'], 'C',
  model=r"\(f'(x)=a(1+\sin x)\) and \(1+\sin x\ge0\), so \(f\) decreases exactly when \(a<0\).")
q(17, 312, 'corner-point', 1, r'An LPP has corner points \((2,72),\ (15,20),\ (40,15)\) and objective \(z=18x+9y\). Which is right?',
  [r'max at \((2,72)\), min at \((15,20)\)', r'max at \((15,20)\), min at \((40,15)\)', r'max at \((40,15)\), min at \((15,20)\)', r'max at \((40,15)\), min at \((2,72)\)'], 'C',
  model=r'\(z(2,72)=684\), \(z(15,20)=450\), \(z(40,15)=855\). Max at \((40,15)\), min at \((15,20)\).')
q(18, 312, 'corner-point', 1, r'How many corner points does the feasible region of \(x-y\ge0,\ 2y\le x+2,\ x\ge0,\ y\ge0\) have?', ['2', '3', '4', '5'], 'A',
  model=r'The region is unbounded; its corners are \((0,0)\) and \((2,2)\), where \(y=x\) meets \(2y=x+2\).')
q(19, 302, 'domain-range', 1, r'Assertion (A): On \([-1,1]\), the range of \(f(x)=2\sin^{-1}x+\dfrac{3\pi}2\) is \(\left[\dfrac\pi2,\dfrac{5\pi}2\right]\).<br>Reason (R): The principal value branch of \(\sin^{-1}x\) has range \([0,\pi]\).',
  ans='C', ar=True,
  model=r'\(\sin^{-1}x\in\left[-\tfrac\pi2,\tfrac\pi2\right]\), so \(f\in\left[\tfrac\pi2,\tfrac{5\pi}2\right]\): A is true. R is false: \([0,\pi]\) is the range of \(\cos^{-1}x\).')
q(20, 311, 'line', 1, r'Assertion (A): The line through \((1,2,3)\) and \((3,-1,3)\) is \(\dfrac{x-3}{2}=\dfrac{y+1}{3}=\dfrac{z-3}{0}\).<br>Reason (R): The line through \((x_1,y_1,z_1)\) and \((x_2,y_2,z_2)\) is \(\dfrac{x-x_1}{x_2-x_1}=\dfrac{y-y_1}{y_2-y_1}=\dfrac{z-z_1}{z_2-z_1}\).',
  ans='D', ar=True,
  model=r'The direction ratios are \(2,-3,0\), so the line is \(\dfrac{x-1}{2}=\dfrac{y-2}{-3}=\dfrac{z-3}{0}\). The given equation has \(+3\), so A is false; R is the correct two-point form.')

# Section B
q('21a', 301, 'function-types', 2, r'\(f:A\to B\), \(f(x)=2x\), is one-one and onto, and \(A=\{1,2,3,4\}\). Write \(B\).',
  scheme=[(r'Onto means \(B\) is exactly the set of images', 1), (r'\(B=\{2,4,6,8\}\)', 1)],
  model=r'Since \(f\) is onto, \(B=f(A)=\{2,4,6,8\}\).')
q('21b', 302, 'principal-value', 2, r'Evaluate \(\sin^{-1}\!\left(\sin\dfrac{3\pi}4\right)+\cos^{-1}\!\left(\cos\dfrac{3\pi}4\right)+\tan^{-1}(1)\).',
  scheme=[(r'\(\sin^{-1}\left(\sin\tfrac{3\pi}4\right)=\tfrac\pi4\)', 0.5), (r'\(\cos^{-1}\left(\cos\tfrac{3\pi}4\right)=\tfrac{3\pi}4\)', 0.5), (r'\(\tan^{-1}1=\tfrac\pi4\)', 0.5), (r'Sum \(=\tfrac{5\pi}4\)', 0.5)],
  model=r'\(\sin\tfrac{3\pi}4=\sin\tfrac\pi4\), giving \(\tfrac\pi4\); \(\tfrac{3\pi}4\in[0,\pi]\), giving \(\tfrac{3\pi}4\); \(\tan^{-1}1=\tfrac\pi4\). Total \(\tfrac{5\pi}4\).')
q(22, 310, 'basics', 2, r'Find every vector of magnitude \(3\sqrt3\) that is collinear with \(\hat i+\hat j+\hat k\).',
  scheme=[(r'Unit vector \(\dfrac{\hat i+\hat j+\hat k}{\sqrt3}\)', 1), (r'Required vectors \(\pm3\sqrt3\cdot\dfrac{\hat i+\hat j+\hat k}{\sqrt3}=\pm(3\hat i+3\hat j+3\hat k)\)', 1)],
  model=r'Unit vector along it: \(\dfrac{\hat i+\hat j+\hat k}{\sqrt3}\). Multiply by \(\pm3\sqrt3\): \(\pm(3\hat i+3\hat j+3\hat k)\).')
q('23a', 310, 'basics', 2, r'\(A,B,C\) lie on a line in that order with position vectors \(\vec a,\vec b,\vec c\), and \(\vec{AC}=\dfrac54\vec{AB}\). Write \(\vec c\) in terms of \(\vec a\) and \(\vec b\).',
  scheme=[(r'\(\vec c-\vec a=\tfrac54(\vec b-\vec a)\)', 1), (r'\(\vec c=\dfrac{5\vec b-\vec a}{4}\)', 1)],
  model=r'\(\vec c-\vec a=\tfrac54(\vec b-\vec a)\), so \(\vec c=\dfrac{5\vec b-\vec a}4\).')
q('23b', 311, 'angle', 2, r'Are the lines \(x=2\lambda+2,\ y=7\lambda+1,\ z=-3\lambda-3\) and \(x=-\mu-2,\ y=2\mu+8,\ z=4\mu+5\) perpendicular?',
  scheme=[(r'Direction ratios \(2,7,-3\) and \(-1,2,4\)', 1), (r'\(2(-1)+7(2)+(-3)(4)=0\), so yes, perpendicular', 1)],
  model=r'Directions \((2,7,-3)\) and \((-1,2,4)\): \(-2+14-12=0\), so the lines are perpendicular.')
q(24, 305, 'chain', 2, r'If \(y=\left(x+\sqrt{x^2-1}\right)^2\), show that \((x^2-1)\left(\dfrac{dy}{dx}\right)^2=4y^2\).',
  scheme=[(r'\(\dfrac{dy}{dx}=2\left(x+\sqrt{x^2-1}\right)\left(1+\dfrac{x}{\sqrt{x^2-1}}\right)=\dfrac{2y}{\sqrt{x^2-1}}\)', 1.5), (r'Square and rearrange', 0.5)],
  model=r'\(\dfrac{dy}{dx}=2\left(x+\sqrt{x^2-1}\right)\cdot\dfrac{\sqrt{x^2-1}+x}{\sqrt{x^2-1}}=\dfrac{2y}{\sqrt{x^2-1}}\). Squaring, \((x^2-1)\left(\dfrac{dy}{dx}\right)^2=4y^2\).')
q(25, 306, 'increasing', 2, r'Show that \(f(x)=\dfrac{16\sin x}{4+\cos x}-x\) is strictly decreasing on \(\left(\dfrac\pi2,\pi\right)\).',
  scheme=[(r"\(f'(x)=\dfrac{64\cos x+16}{(4+\cos x)^2}-1=\dfrac{\cos x\,(56-\cos x)}{(4+\cos x)^2}\)", 1.5), (r"On \(\left(\tfrac\pi2,\pi\right)\), \(\cos x<0\) and \(56-\cos x>0\), so \(f'(x)<0\)", 0.5)],
  model=r"\(f'(x)=\dfrac{16\cos x(4+\cos x)+16\sin^2x}{(4+\cos x)^2}-1=\dfrac{\cos x(56-\cos x)}{(4+\cos x)^2}\). In \(\left(\tfrac\pi2,\pi\right)\) the factor \(\cos x\) is negative and the rest is positive, so \(f'<0\) and \(f\) is strictly decreasing.")

# Section C
q(26, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}\left[\log(\sin x)-\log(2\cos x)\right]dx\).',
  scheme=[(r'Split: \(\int_0^{\pi/2}\log\sin x\,dx-\int_0^{\pi/2}\log\cos x\,dx-\int_0^{\pi/2}\log2\,dx\)', 1), (r'By \(\int_0^af(x)dx=\int_0^af(a-x)dx\), the first two are equal', 1), (r'Answer \(-\dfrac\pi2\log2\)', 1)],
  model=r'\(\int_0^{\pi/2}\log\sin x\,dx=\int_0^{\pi/2}\log\cos x\,dx\) (replace \(x\) by \(\tfrac\pi2-x\)). They cancel, leaving \(-\int_0^{\pi/2}\log2\,dx=-\dfrac\pi2\log2\).')
q(27, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{dx}{\sqrt x\,(\sqrt x+1)(\sqrt x+2)}\).',
  scheme=[(r'Put \(\sqrt x=t\), \(dx=2t\,dt\): \(\int\dfrac{2\,dt}{(t+1)(t+2)}\)', 1), (r'\(\dfrac{2}{(t+1)(t+2)}=\dfrac2{t+1}-\dfrac2{t+2}\)', 1), (r'\(=2\log\left|\dfrac{\sqrt x+1}{\sqrt x+2}\right|+C\)', 1)],
  model=r'With \(t=\sqrt x\): \(\int\dfrac{2\,dt}{(t+1)(t+2)}=2\log|t+1|-2\log|t+2|+C=2\log\left|\dfrac{\sqrt x+1}{\sqrt x+2}\right|+C\).')
q('28a', 309, 'linear', 3, r'Solve \(\dfrac{dy}{dx}+y\sec^2x=\tan x\sec^2x\) given \(y(0)=0\).',
  scheme=[(r'IF \(=e^{\int\sec^2x\,dx}=e^{\tan x}\)', 1), (r'\(ye^{\tan x}=\int\tan x\sec^2x\,e^{\tan x}dx=(\tan x-1)e^{\tan x}+C\)', 1), (r'\(y(0)=0\Rightarrow C=1\): \(y=\tan x-1+e^{-\tan x}\)', 1)],
  model=r'IF \(=e^{\tan x}\). With \(t=\tan x\): \(ye^{\tan x}=\int te^t\,dt=(t-1)e^t+C\). \(y(0)=0\) gives \(C=1\), so \(y=\tan x-1+e^{-\tan x}\).')
q('28b', 309, 'homogeneous', 3, r'Solve \(x\,dy-y\,dx-\sqrt{x^2+y^2}\,dx=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{y+\sqrt{x^2+y^2}}{x}\), homogeneous; put \(y=vx\)', 1), (r'\(\int\dfrac{dv}{\sqrt{1+v^2}}=\int\dfrac{dx}{x}\Rightarrow\log\left|v+\sqrt{1+v^2}\right|=\log|x|+\log C\)', 1), (r'\(y+\sqrt{x^2+y^2}=Cx^2\)', 1)],
  model=r'Homogeneous: \(y=vx\) gives \(x\dfrac{dv}{dx}=\sqrt{1+v^2}\) (for \(x>0\)). Integrating, \(\log\left|v+\sqrt{1+v^2}\right|=\log Cx\), i.e. \(y+\sqrt{x^2+y^2}=Cx^2\).')
q(29, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=6x+3y\) subject to \(4x+y\ge80,\ 3x+2y\le150,\ x+5y\ge115,\ x\ge0,\ y\ge0\).',
  scheme=[('Correct graph and feasible region', 1.5), (r'Corners \((2,72),(15,20),(40,15)\) with \(z=228,150,285\)', 1), (r'Maximum \(z=285\) at \((40,15)\)', 0.5)],
  model=r'The feasible region is the triangle with corners \((2,72)\to228\), \((15,20)\to150\), \((40,15)\to285\). Maximum \(z=285\) at \(x=40,\ y=15\).')
q('30a', 313, 'random-variable', 3, r'\(X\) takes the values 1, 2, 3 with probabilities \(\dfrac k2,\ \dfrac k3,\ \dfrac k6\). Find (i) \(k\), (ii) \(P(1\le X<3)\), (iii) \(E(X)\).',
  scheme=[(r'(i) \(\tfrac k2+\tfrac k3+\tfrac k6=1\Rightarrow k=1\)', 1), (r'(ii) \(P(X=1)+P(X=2)=\tfrac12+\tfrac13=\tfrac56\)', 1), (r'(iii) \(E(X)=\tfrac12+\tfrac23+\tfrac36=\tfrac53\)', 1)],
  model=r'(i) The probabilities add to \(k=1\). (ii) \(\tfrac12+\tfrac13=\tfrac56\). (iii) \(1\cdot\tfrac12+2\cdot\tfrac13+3\cdot\tfrac16=\tfrac53\).')
q('30b', 313, 'independent', 3, r"\(A\) and \(B\) are independent with \(P(A\cap B')=\dfrac14\) and \(P(A'\cap B)=\dfrac16\). Find \(P(A)\) and \(P(B)\).",
  scheme=[(r'\(p(1-q)=\tfrac14\) and \((1-p)q=\tfrac16\), with \(p=P(A),\ q=P(B)\)', 1), (r'Subtract: \(p-q=\tfrac1{12}\); substitute to get \(12p^2-13p+3=0\)', 1), (r'\(P(A)=\tfrac13,\ P(B)=\tfrac14\) or \(P(A)=\tfrac34,\ P(B)=\tfrac23\)', 1)],
  model=r'Let \(p=P(A),\ q=P(B)\). \(p-pq=\tfrac14\) and \(q-pq=\tfrac16\), so \(p-q=\tfrac1{12}\). Substituting \(q=p-\tfrac1{12}\) gives \(12p^2-13p+3=0\), so \(p=\tfrac13,\ q=\tfrac14\) or \(p=\tfrac34,\ q=\tfrac23\).')
q('31a', 307, 'parts', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}e^x\sin x\,dx\).',
  scheme=[(r'By parts twice: \(I=\left[e^x\sin x\right]_0^{\pi/2}-\int_0^{\pi/2}e^x\cos x\,dx\)', 1), (r'\(=e^{\pi/2}-\left(\left[e^x\cos x\right]_0^{\pi/2}+I\right)=e^{\pi/2}+1-I\)', 1), (r'\(I=\dfrac{e^{\pi/2}+1}{2}\)', 1)],
  model=r'Integrating by parts twice: \(I=e^{\pi/2}-\left(-1+I\right)\), so \(2I=e^{\pi/2}+1\) and \(I=\dfrac{e^{\pi/2}+1}2\).')
q('31b', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{dx}{\cos(x-a)\cos(x-b)}\).',
  scheme=[(r'Write \(1=\dfrac{\sin[(x-b)-(x-a)]}{\sin(a-b)}\)', 1), (r'Integrand \(=\dfrac{1}{\sin(a-b)}[\tan(x-b)-\tan(x-a)]\)', 1), (r'\(=\dfrac{1}{\sin(a-b)}\log\left|\dfrac{\cos(x-a)}{\cos(x-b)}\right|+C\)', 1)],
  model=r'Since \((x-b)-(x-a)=a-b\), \(\dfrac{1}{\cos(x-a)\cos(x-b)}=\dfrac{\tan(x-b)-\tan(x-a)}{\sin(a-b)}\). Integrating: \(\dfrac{1}{\sin(a-b)}\log\left|\dfrac{\cos(x-a)}{\cos(x-b)}\right|+C\).')

# Section D
q(32, 301, 'relation-types', 5, r'On \(\mathbb{R}\) define \(R=\{(x,y):xy\text{ is irrational}\}\). Is \(R\) reflexive, symmetric, transitive?',
  scheme=[(r'Not reflexive: \(1\cdot1=1\) is rational, so \((1,1)\notin R\)', 1.5), (r'Symmetric: \(xy=yx\)', 1.5), (r'Not transitive: \((1,\sqrt2),(\sqrt2,2)\in R\) but \(1\cdot2=2\) is rational', 2)],
  model=r'Not reflexive (\(1\cdot1\) is rational). Symmetric, since \(xy=yx\). Not transitive: \(1\cdot\sqrt2\) and \(\sqrt2\cdot2\) are irrational but \(1\cdot2\) is rational.')
q('33a', 304, 'inverse', 5, r'Given \(A=\begin{bmatrix}1&2&-2\\-1&3&0\\0&-2&1\end{bmatrix}\) and \(B^{-1}=\begin{bmatrix}3&-1&1\\-15&6&-5\\5&-2&2\end{bmatrix}\), find \((AB)^{-1}\).',
  scheme=[(r'\(|A|=1\)', 1), (r'\(A^{-1}=\begin{bmatrix}3&2&6\\1&1&2\\2&2&5\end{bmatrix}\)', 2), (r'\((AB)^{-1}=B^{-1}A^{-1}=\begin{bmatrix}10&7&21\\-49&-34&-103\\17&12&36\end{bmatrix}\)'.replace('7&21', '7&21'), 2)],
  model=r'\(|A|=1\) and \(A^{-1}=\begin{bmatrix}3&2&6\\1&1&2\\2&2&5\end{bmatrix}\). Then \((AB)^{-1}=B^{-1}A^{-1}=\begin{bmatrix}10&7&21\\-49&-34&-103\\17&12&36\end{bmatrix}\).')
q('33b', 304, 'linear-system', 5, r'Solve by the matrix method: \(x+2y+3z=6,\ 2x-y+z=2,\ 3x+2y-2z=3\).',
  scheme=[(r'\(|A|=35\ne0\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}0&10&5\\7&-11&5\\7&4&-5\end{bmatrix}\)', 2), (r'\(X=A^{-1}B\)', 1), (r'\(x=1,\ y=1,\ z=1\)', 1)],
  model=r'\(A=\begin{bmatrix}1&2&3\\2&-1&1\\3&2&-2\end{bmatrix}\), \(|A|=35\), \(A^{-1}=\dfrac1{35}\begin{bmatrix}0&10&5\\7&-11&5\\7&4&-5\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}6\\2\\3\end{bmatrix}\) gives \(x=y=z=1\).')
q('34a', 311, 'shortest-distance', 5, r'Find the vector and Cartesian equations of the line through \((1,2,-4)\) parallel to the line joining \(A(3,3,-5)\) and \(B(1,0,-11)\). Then find the distance between these two lines.',
  scheme=[(r'Direction \(\vec{AB}=-2\hat i-3\hat j-6\hat k\) (or \(2,3,6\))', 1), (r'\(\vec r=(\hat i+2\hat j-4\hat k)+\lambda(2\hat i+3\hat j+6\hat k)\); \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z+4}6\)', 1), (r'Parallel lines: \(d=\dfrac{|\vec b\times(\vec a_2-\vec a_1)|}{|\vec b|}\)', 1), (r'\(d=\dfrac{\sqrt{293}}{7}\)', 2)],
  model=r'Direction \((2,3,6)\), so \(\vec r=(\hat i+2\hat j-4\hat k)+\lambda(2\hat i+3\hat j+6\hat k)\), i.e. \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z+4}6\). With \(\vec a_2-\vec a_1=2\hat i+\hat j-\hat k\): \(|\vec b\times(\vec a_2-\vec a_1)|=\sqrt{293}\) and \(|\vec b|=7\), so \(d=\dfrac{\sqrt{293}}7\) units.')
q('34b', 311, 'line', 5, r'Find the equation of the line through \(A(1,2,3)\) and \(B(3,5,9)\). Then find the points on it at a distance of 14 units from \(B\).',
  scheme=[(r'\(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}6\)', 1), (r'General point \((2\lambda+1,3\lambda+2,6\lambda+3)\)', 1), (r'Distance from \(B\): \(7|\lambda-1|=14\Rightarrow\lambda=3\) or \(-1\)', 2), (r'Points \((7,11,21)\) and \((-1,-1,-3)\)', 1)],
  model=r'Line: \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}6\). A point is \((2\lambda+1,3\lambda+2,6\lambda+3)\); its distance from \(B\) is \(7|\lambda-1|=14\), so \(\lambda=3\) or \(-1\): \((7,11,21)\) and \((-1,-1,-3)\).')
q(35, 308, 'area-curve', 5, r'Using integration, find the area of the region enclosed by \(x^2=y\), the line \(y=x+2\) and the \(x\)-axis.',
  scheme=[('Correct figure', 1), (r'The line meets the \(x\)-axis at \(x=-2\) and the parabola at \(x=-1\) (and 2)', 1), (r'Area \(=\int_{-2}^{-1}(x+2)\,dx+\int_{-1}^{0}x^2\,dx\)', 1.5), (r'\(=\tfrac12+\tfrac13=\tfrac56\) square units', 1.5)],
  model=r'The enclosed region lies to the left of the origin: under the line from \(x=-2\) to \(-1\), then under the parabola from \(-1\) to \(0\). Area \(=\int_{-2}^{-1}(x+2)dx+\int_{-1}^0x^2dx=\tfrac12+\tfrac13=\tfrac56\) square units.')

# Section E
q(36, 313, 'conditional', 4, r'<b>Yoga survey.</b> In a society, a Venn diagram of the probabilities of doing yoga types \(A\), \(B\), \(C\) shows: only \(A\): 0.32; \(A\) and \(B\) only: 0.09; only \(B\): \(y\); \(B\) and \(C\) only: \(x\); only \(C\): 0.21; none: 0.11 (there is no overlap of \(A\) with \(C\)). Also \(P(C)=0.44\).<br>(i) Find \(x\). [1]<br>(ii) Find \(y\). [1]<br>(iii)(a) Find \(P(C|B)\). [2]<br>OR (iii)(b) Find the probability that a member does yoga \(A\) or \(B\) but not \(C\). [2]',
  scheme=[(r'(i) \(x+0.21=0.44\Rightarrow x=0.23\)', 1), (r'(ii) \(0.32+0.09+y+0.23+0.21+0.11=1\Rightarrow y=0.04\)', 1), (r'(iii)(a) \(P(B)=0.36\), \(P(C|B)=\dfrac{0.23}{0.36}=\dfrac{23}{36}\); or (iii)(b) \(0.32+0.09+0.04=0.45\)', 2)],
  model=r'(i) \(x=0.44-0.21=0.23\). (ii) All parts add to 1, so \(y=0.04\). (iii)(a) \(P(B)=0.09+0.04+0.23=0.36\) and \(P(B\cap C)=0.23\), so \(P(C|B)=\tfrac{23}{36}\). (iii)(b) \(0.32+0.09+0.04=0.45\).')
q(37, 306, 'rate', 4, r'<b>Draining tank.</b> A tank has a conical bottom (semi-vertical angle \(45^\circ\)) full of water. Water drips out at a steady \(2\ \text{cm}^3/\text{s}\).<br>(i) Write the volume of water in terms of the radius \(r\) of its surface. [1]<br>(ii) Find \(\dfrac{dr}{dt}\) when \(r=2\sqrt2\) cm. [1]<br>(iii)(a) How fast is the wet curved surface shrinking when \(r=2\sqrt2\) cm? [2]<br>OR (iii)(b) Find \(\dfrac{dh}{dt}\) when the slant height of the water is 4 cm. [2]',
  scheme=[(r'(i) \(h=r\), so \(V=\tfrac13\pi r^3\)', 1), (r'(ii) \(\pi r^2\dfrac{dr}{dt}=-2\Rightarrow\dfrac{dr}{dt}=-\dfrac1{4\pi}\) cm/s', 1), (r'(iii)(a) \(S=\pi rl=\sqrt2\pi r^2\), \(\dfrac{dS}{dt}=2\sqrt2\pi r\dfrac{dr}{dt}=-2\ \text{cm}^2/\text{s}\); or (iii)(b) \(l=4\Rightarrow r=h=2\sqrt2\), \(\dfrac{dh}{dt}=\dfrac{dr}{dt}=-\dfrac1{4\pi}\) cm/s', 2)],
  model=r'(i) With a \(45^\circ\) cone \(h=r\), so \(V=\tfrac13\pi r^3\). (ii) \(\pi r^2\dfrac{dr}{dt}=-2\) gives \(-\tfrac{2}{8\pi}=-\tfrac1{4\pi}\) cm/s. (iii)(a) \(S=\pi r\cdot r\sqrt2\), so \(\dfrac{dS}{dt}=2\sqrt2\pi r\dfrac{dr}{dt}=-2\): it shrinks at \(2\ \text{cm}^2/\text{s}\). (iii)(b) \(l=r\sqrt2=4\) gives \(r=h=2\sqrt2\), and \(\dfrac{dh}{dt}=-\tfrac1{4\pi}\) cm/s.')
q(38, 305, 'second-derivative', 4, r'<b>Roller coaster.</b> A ride follows \(f(x)=a(x+9)(x+1)(x-3)\) and crosses the \(y\)-axis at \((0,-1)\).<br>(i) Find \(a\). [2]<br>(ii) Find \(f\'\'(1)\). [2]'.replace("\\'", "'"),
  scheme=[(r'(i) \(f(0)=-27a=-1\Rightarrow a=\tfrac1{27}\)', 2), (r"(ii) \(f(x)=\tfrac1{27}(x^3+7x^2-21x-27)\), \(f''(x)=\tfrac{6x+14}{27}\), \(f''(1)=\tfrac{20}{27}\)", 2)],
  model=r"(i) \(f(0)=a\cdot9\cdot1\cdot(-3)=-27a=-1\), so \(a=\tfrac1{27}\). (ii) \(f(x)=\tfrac1{27}(x^3+7x^2-21x-27)\), \(f''(x)=\tfrac1{27}(6x+14)\), so \(f''(1)=\tfrac{20}{27}\).")

P.save()
