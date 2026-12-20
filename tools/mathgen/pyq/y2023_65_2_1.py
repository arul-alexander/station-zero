from lib import Paper
P = Paper(2023, '65/2/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'If \(A=\begin{bmatrix}0&1\\0&0\end{bmatrix}\), then \(A^{2023}=\)',
  [r'\(\begin{bmatrix}0&1\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}0&2023\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}0&0\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}2023&0\\0&2023\end{bmatrix}\)'], 'C',
  model=r'\(A^2=O\), so every higher power is \(O\).')
q(2, 303, 'transpose', 1, r'\(\begin{bmatrix}2&0\\5&4\end{bmatrix}=P+Q\), where \(P\) is symmetric and \(Q\) is skew-symmetric. Then \(Q=\)',
  [r'\(\begin{bmatrix}2&5/2\\5/2&4\end{bmatrix}\)', r'\(\begin{bmatrix}0&-5/2\\5/2&0\end{bmatrix}\)', r'\(\begin{bmatrix}0&5/2\\-5/2&0\end{bmatrix}\)', r'\(\begin{bmatrix}2&-5/2\\5/2&4\end{bmatrix}\)'], 'B',
  model=r"\(Q=\dfrac12(M-M')=\dfrac12\begin{bmatrix}0&-5\\5&0\end{bmatrix}\).")
q(3, 304, 'value', 1, r'\(\begin{bmatrix}1&2&1\\2&3&1\\3&a&1\end{bmatrix}\) is non-singular and \(a\in A\). Then the set \(A\) is', [r'\(\mathbb R\)', r'\(\{0\}\)', r'\(\{4\}\)', r'\(\mathbb R-\{4\}\)'], 'D',
  model=r'Determinant \(=1(3-a)-2(2-3)+1(2a-9)=a-4\ne0\), so \(a\ne4\).')
q(4, 304, 'properties', 1, r'\(|A|=|kA|\), where \(A\) is a square matrix of order 2 (with \(|A|\ne0\)). The sum of all possible values of \(k\) is', ['1', '−1', '2', '0'], 'D',
  model=r'\(|kA|=k^2|A|\), so \(k^2=1\), \(k=\pm1\). Sum 0.')
q(5, 307, 'standard', 1, r"\(\dfrac{d}{dx}[f(x)]=ax+b\) and \(f(0)=0\). Then \(f(x)=\)", [r'\(a+b\)', r'\(\dfrac{ax^2}2+bx\)', r'\(\dfrac{ax^2}2+bx+c\)', r'\(b\)'], 'B',
  model=r'Integrate: \(\dfrac{ax^2}2+bx+c\), and \(f(0)=0\) gives \(c=0\).')
q(6, 309, 'order-degree', 1, r'The degree of \(\sin x+\cos\left(\dfrac{dy}{dx}\right)=y^2\) is', ['2', '1', 'not defined', '0'], 'C',
  model=r"\(\cos(y')\) is not a polynomial in \(y'\).")
q(7, 309, 'linear', 1, r'The integrating factor of \((1-y^2)\dfrac{dx}{dy}+yx=ay\), \(-1<y<1\), is', [r'\(\dfrac1{y^2-1}\)', r'\(\dfrac1{\sqrt{y^2-1}}\)', r'\(\dfrac1{1-y^2}\)', r'\(\dfrac1{\sqrt{1-y^2}}\)'], 'D',
  model=r'\(\dfrac{dx}{dy}+\dfrac y{1-y^2}x=\dfrac{ay}{1-y^2}\). IF \(=e^{\int\frac y{1-y^2}dy}=e^{-\frac12\log(1-y^2)}=\dfrac1{\sqrt{1-y^2}}\).')
q(8, 310, 'basics', 1, r'The unit vector along \(\overrightarrow{PQ}\), with \(P(2,1,-1)\) and \(Q(4,4,-7)\), is',
  [r'\(2\hat i+3\hat j-6\hat k\)', r'\(-2\hat i-3\hat j+6\hat k\)', r'\(\dfrac{-2\hat i}7-\dfrac{3\hat j}7+\dfrac{6\hat k}7\)', r'\(\dfrac{2\hat i}7+\dfrac{3\hat j}7-\dfrac{6\hat k}7\)'], 'D',
  model=r'\(\overrightarrow{PQ}=2\hat i+3\hat j-6\hat k\), length 7.')
q(9, 310, 'basics', 1, r'The midpoint of \(AB\) has position vector \(3\hat i+2\hat j-3\hat k\) and \(A\) has \(2\hat i+3\hat j-4\hat k\). The position vector of \(B\) is',
  [r'\(\dfrac52\hat i+\dfrac52\hat j-\dfrac72\hat k\)', r'\(4\hat i+\hat j-2\hat k\)', r'\(5\hat i+5\hat j-7\hat k\)', r'\(\dfrac12\hat i-\dfrac12\hat j+\dfrac12\hat k\)'], 'B',
  model=r'\(\vec b=2\vec m-\vec a=(6-2)\hat i+(4-3)\hat j+(-6+4)\hat k\).')
q(10, 310, 'dot', 1, r'The projection of \(2\hat i+3\hat j\) on \(3\hat i-2\hat j\) is', ['0', '12', r'\(\dfrac{12}{\sqrt{13}}\)', r'\(\dfrac{-12}{\sqrt{13}}\)'], 'A',
  model=r'\(\dfrac{6-6}{\sqrt{13}}=0\).')
q(11, 311, 'line', 1, r'The line through \((1,1,1)\) parallel to the \(z\)-axis is',
  [r'\(\dfrac x1=\dfrac y1=\dfrac z1\)', r'\(\dfrac{x-1}1=\dfrac{y-1}1=\dfrac{z-1}1\)', r'\(\dfrac x0=\dfrac y0=\dfrac{z-1}1\)', r'\(\dfrac{x-1}0=\dfrac{y-1}0=\dfrac{z-1}1\)'], 'D',
  model=r'Point \((1,1,1)\), direction ratios \(0,0,1\).')
q(12, 313, 'conditional', 1, 'A pair of dice shows a sum of 9. The probability that one of the numbers is 4 is', [r'\(\dfrac19\)', r'\(\dfrac49\)', r'\(\dfrac1{18}\)', r'\(\dfrac12\)'], 'D',
  model=r'Sum 9: \((3,6),(6,3),(4,5),(5,4)\). Two of these four contain a 4.')
q(13, 307, 'standard', 1, r'An anti-derivative of \(\dfrac{\tan x-1}{\tan x+1}\) is',
  [r'\(\sec^2\left(\dfrac\pi4-x\right)+c\)', r'\(-\sec^2\left(\dfrac\pi4-x\right)+c\)', r'\(\log\left|\sec\left(\dfrac\pi4-x\right)\right|+c\)', r'\(-\log\left|\sec\left(\dfrac\pi4-x\right)\right|+c\)'], 'C',
  model=r'\(\dfrac{\tan x-1}{\tan x+1}=-\tan\left(\dfrac\pi4-x\right)\), and \(\dfrac{d}{dx}\log\left|\sec\left(\frac\pi4-x\right)\right|=-\tan\left(\frac\pi4-x\right)\).')
q(14, 304, 'area', 1, r'\((a,b)\), \((c,d)\), \((e,f)\) are the vertices of \(\triangle ABC\) with area \(\Delta\). Then \(\begin{vmatrix}a&c&e\\b&d&f\\1&1&1\end{vmatrix}^2=\)', [r'\(2\Delta^2\)', r'\(4\Delta^2\)', r'\(2\Delta\)', r'\(4\Delta\)'], 'B',
  model=r'The determinant is \(\pm2\Delta\) (transposing does not change it), so its square is \(4\Delta^2\).')
q(15, 305, 'continuity', 1, r'The function \(f(x)=x|x|\) is',
  [r'continuous and differentiable at \(x=0\)', r'continuous but not differentiable at \(x=0\)', r'differentiable but not continuous at \(x=0\)', r'neither differentiable nor continuous at \(x=0\)'], 'A',
  model=r'\(\dfrac{f(h)-f(0)}h=|h|\to0\) from both sides, so \(f\'(0)=0\).'.replace("\\'", "'"))
q(16, 305, 'implicit', 1, r'If \(\tan\left(\dfrac{x+y}{x-y}\right)=k\), then \(\dfrac{dy}{dx}=\)', [r'\(-\dfrac yx\)', r'\(\dfrac yx\)', r'\(\sec^2\left(\dfrac yx\right)\)', r'\(-\sec^2\left(\dfrac yx\right)\)'], 'B',
  model=r'\(\dfrac{x+y}{x-y}\) is a constant, so \(y=mx\) for a constant \(m\), and \(\dfrac{dy}{dx}=m=\dfrac yx\).')
q(17, 312, 'corner-point', 1, r'\(Z=ax+by\) has maximum 42 at \((4,6)\) and minimum 19 at \((3,2)\). Then', [r'\(a=9,\ b=1\)', r'\(a=5,\ b=2\)', r'\(a=3,\ b=5\)', r'\(a=5,\ b=3\)'], 'C',
  model=r'\(4a+6b=42\) and \(3a+2b=19\) give \(a=3\), \(b=5\).')
q(18, 312, 'corner-point', 1, r'The corner points of a bounded feasible region are \((0,4)\), \((8,0)\) and \(\left(\dfrac{20}3,\dfrac43\right)\). For \(Z=30x+24y\), (maximum of \(Z\)) − (minimum of \(Z\)) is', ['40', '96', '120', '144'], 'D',
  model=r'\(Z(0,4)=96\), \(Z(8,0)=240\), \(Z\left(\frac{20}3,\frac43\right)=200+32=232\). Difference \(240-96=144\). (No option on the board paper was correct, and CBSE gave the mark to everyone who tried; option D, printed as 136, is changed to 144 here.)')
q(19, 302, 'domain-range', 1, r'Assertion (A): The maximum value of \((\cos^{-1}x)^2\) is \(\pi^2\).<br>Reason (R): The range of the principal value branch of \(\cos^{-1}x\) is \(\left[-\dfrac\pi2,\dfrac\pi2\right]\).',
  ans='C', ar=True, model=r'\(\cos^{-1}x\in[0,\pi]\), so its square is at most \(\pi^2\) (at \(x=-1\)): (A) true. (R) gives the range of \(\sin^{-1}\), so it is false.')
q(20, 311, 'direction', 1, r'Assertion (A): If a line makes angles \(\alpha,\beta,\gamma\) with the positive axes, then \(\sin^2\alpha+\sin^2\beta+\sin^2\gamma=2\).<br>Reason (R): The sum of squares of the direction cosines of a line is 1.',
  ans='A', ar=True, model=r'\(\sum\sin^2=3-\sum\cos^2=3-1=2\). (R) is exactly the fact used.')

# Section B
q('21a', 302, 'principal-value', 2, r'Evaluate \(\sin^{-1}\left(\sin\dfrac{3\pi}4\right)+\cos^{-1}(\cos\pi)+\tan^{-1}(1)\).',
  scheme=[(r'\(\dfrac\pi4+\pi+\dfrac\pi4\)', 1.5), (r'\(\dfrac{3\pi}2\)', 0.5)],
  model=r'\(\sin\frac{3\pi}4=\sin\frac\pi4\) and \(\frac\pi4\) is in \(\left[-\frac\pi2,\frac\pi2\right]\), so the first term is \(\frac\pi4\). \(\cos^{-1}(-1)=\pi\), \(\tan^{-1}1=\frac\pi4\). Total \(\dfrac{3\pi}2\).')
q('21b', 302, 'domain-range', 2, r'Draw the graph of \(\cos^{-1}x\) for \(x\in[-1,0]\). Also write its range.',
  scheme=[(r'Correct graph from \((-1,\pi)\) to \(\left(0,\frac\pi2\right)\)', 1), (r'Range \(\left[\dfrac\pi2,\pi\right]\)', 1)],
  model=r'The decreasing arc of \(\cos^{-1}x\) from \((-1,\pi)\) to \(\left(0,\frac\pi2\right)\). Range \(\left[\dfrac\pi2,\pi\right]\).')
q(22, 306, 'rate', 2, r'A particle moves along \(3y=ax^3+1\) so that at the point with \(x\)-coordinate 1, \(y\) is changing twice as fast as \(x\). Find \(a\).',
  scheme=[(r'\(3\dfrac{dy}{dt}=3ax^2\dfrac{dx}{dt}\)', 1), (r'\(\dfrac{dy}{dt}=2\dfrac{dx}{dt}\) at \(x=1\Rightarrow a=2\)', 1)],
  model=r'\(\dfrac{dy}{dt}=ax^2\dfrac{dx}{dt}\). At \(x=1\) this is \(a\dfrac{dx}{dt}=2\dfrac{dx}{dt}\), so \(a=2\).')
q(23, 310, 'dot', 2, r'\(\vec a\), \(\vec b\), \(\vec c\) are non-zero, unequal vectors with \(\vec a\cdot\vec b=\vec a\cdot\vec c\). Find the angle between \(\vec a\) and \(\vec b-\vec c\).',
  scheme=[(r'\(\vec a\cdot(\vec b-\vec c)=0\)', 1), (r'\(\vec a\ne\vec0\), \(\vec b\ne\vec c\Rightarrow\dfrac\pi2\)', 1)],
  model=r'\(\vec a\cdot(\vec b-\vec c)=0\) with both vectors non-zero, so they are perpendicular: \(\dfrac\pi2\).')
q(24, 311, 'line', 2, r'Find the points on the line \(\dfrac x1=\dfrac{y-1}2=\dfrac{z+1}2\) at a distance \(\sqrt{11}\) from the origin.',
  scheme=[(r'General point \((k,2k+1,2k-1)\)', 0.5), (r'\(k^2+(2k+1)^2+(2k-1)^2=11\Rightarrow k=\pm1\)', 1), (r'\((1,3,1)\) and \((-1,-1,-3)\)', 0.5)],
  model=r'A point is \((k,2k+1,2k-1)\). \(k^2+(2k+1)^2+(2k-1)^2=9k^2+2=11\), \(k=\pm1\). Points \((1,3,1)\) and \((-1,-1,-3)\).')
q('25a', 305, 'second-derivative', 2, r'If \(y=\sqrt{ax+b}\), prove that \(y\dfrac{d^2y}{dx^2}+\left(\dfrac{dy}{dx}\right)^2=0\).',
  scheme=[(r"\(y^2=ax+b\Rightarrow2yy'=a\)", 1), (r"\(2yy''+2(y')^2=0\)", 1)],
  model=r"\(y^2=ax+b\). Differentiate: \(2yy'=a\). Again: \(2yy''+2(y')^2=0\), which is the result.")
q('25b', 305, 'continuity', 2, r'\(f(x)=\begin{cases}ax+b,&0<x\le1\\2x^2-x,&1<x<2\end{cases}\) is differentiable in \((0,2)\). Find \(a\) and \(b\).',
  scheme=[(r'Continuity at 1: \(a+b=1\)', 1), (r'LHD \(=a\), RHD \(=4(1)-1=3\)', 0.5), (r'\(a=3,\ b=-2\)', 0.5)],
  model=r'Continuity at \(x=1\): \(a+b=2-1=1\). Equal slopes: \(a=4x-1\big|_{x=1}=3\). So \(a=3\), \(b=-2\).')

# Section C
q('26a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{\pi/4}\log(1+\tan x)\,dx\).',
  scheme=[(r'Replace \(x\) by \(\frac\pi4-x\): \(1+\tan\left(\frac\pi4-x\right)=\dfrac2{1+\tan x}\)', 1), (r'\(2I=\displaystyle\int_0^{\pi/4}\log2\,dx\)', 1.5), (r'\(I=\dfrac\pi8\log2\)', 0.5)],
  model=r'\(1+\tan\left(\frac\pi4-x\right)=1+\dfrac{1-\tan x}{1+\tan x}=\dfrac2{1+\tan x}\). So \(I=\displaystyle\int_0^{\pi/4}\left[\log2-\log(1+\tan x)\right]dx\), giving \(2I=\dfrac\pi4\log2\) and \(I=\dfrac\pi8\log2\).')
q('26b', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{dx}{\sqrt{\sin^3x\cos(x-\alpha)}}\).',
  scheme=[(r'\(=\displaystyle\int\frac{\csc^2x\,dx}{\sqrt{\cos\alpha\cot x+\sin\alpha}}\)', 1), (r'\(t=\sin\alpha+\cos\alpha\cot x\)', 0.5), (r'\(-\dfrac2{\cos\alpha}\sqrt{\sin\alpha+\cos\alpha\cot x}+c\)', 1.5)],
  model=r'\(\sin^3x\cos(x-\alpha)=\sin^4x(\cos\alpha\cot x+\sin\alpha)\), so the integrand is \(\dfrac{\csc^2x}{\sqrt{\sin\alpha+\cos\alpha\cot x}}\). With \(t=\sin\alpha+\cos\alpha\cot x\), \(dt=-\cos\alpha\csc^2x\,dx\): \(-\dfrac1{\cos\alpha}\displaystyle\int t^{-1/2}dt=-\dfrac2{\cos\alpha}\sqrt{\sin\alpha+\cos\alpha\cot x}+c\).')
q(27, 307, 'special', 3, r'Find \(\displaystyle\int e^{\cot^{-1}x}\left(\frac{1-x+x^2}{1+x^2}\right)dx\).',
  scheme=[(r'\(t=\cot^{-1}x\), \(dx=-(1+x^2)dt\)', 1), (r'\(\displaystyle\int e^t(\cot t-\csc^2t)\,dt\)', 1), (r'\(xe^{\cot^{-1}x}+c\)', 1)],
  model=r"Split: \(\dfrac{1-x+x^2}{1+x^2}=1-\dfrac x{1+x^2}\). Note \(\dfrac{d}{dx}\left(xe^{\cot^{-1}x}\right)=e^{\cot^{-1}x}\left(1-\dfrac x{1+x^2}\right)\). So the integral is \(xe^{\cot^{-1}x}+c\).")
q(28, 307, 'definite', 3, r'Evaluate \(\displaystyle\int_{\log\sqrt2}^{\log\sqrt3}\frac{dx}{(e^x+e^{-x})(e^x-e^{-x})}\).',
  scheme=[(r'\(=\displaystyle\int\frac{e^{2x}}{e^{4x}-1}dx\); \(t=e^{2x}\), limits 2 to 3', 1.5), (r'\(\dfrac12\displaystyle\int_2^3\frac{dt}{t^2-1}=\frac14\left[\log\frac{t-1}{t+1}\right]_2^3\)', 1), (r'\(\dfrac14\log\dfrac32\)', 0.5)],
  model=r'The denominator is \(e^{2x}-e^{-2x}\), so the integrand is \(\dfrac{e^{2x}}{e^{4x}-1}\). With \(t=e^{2x}\) (from 2 to 3): \(\dfrac12\displaystyle\int_2^3\frac{dt}{t^2-1}=\frac14\left[\log\frac{t-1}{t+1}\right]_2^3=\frac14\left(\log\frac12-\log\frac13\right)=\frac14\log\frac32\).')
q('29a', 309, 'homogeneous', 3, r'Find the general solution of \((xy-x^2)\,dy=y^2\,dx\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{y^2}{xy-x^2}\); \(y=ux\)', 1), (r'\(x\dfrac{du}{dx}=\dfrac u{u-1}\)', 0.5), (r'\(u-\log|u|=\log|x|+c\Rightarrow\dfrac yx-\log|y|=c\)', 1.5)],
  model=r'With \(y=ux\): \(u+x\dfrac{du}{dx}=\dfrac{u^2}{u-1}\), so \(x\dfrac{du}{dx}=\dfrac u{u-1}\) and \(\left(1-\dfrac1u\right)du=\dfrac{dx}x\). Integrating: \(u-\log|u|=\log|x|+c\), i.e. \(\dfrac yx-\log|y|=c\).')
q('29b', 309, 'linear', 3, r'Find the general solution of \((x^2+1)\dfrac{dy}{dx}+2xy=\sqrt{x^2+4}\).',
  scheme=[(r'\(\dfrac{dy}{dx}+\dfrac{2x}{1+x^2}y=\dfrac{\sqrt{x^2+4}}{1+x^2}\)', 0.5), (r'IF \(=1+x^2\)', 1), (r'\(y(1+x^2)=\displaystyle\int\sqrt{x^2+4}\,dx\)', 0.5), (r'\(=\dfrac x2\sqrt{x^2+4}+2\log\left|x+\sqrt{x^2+4}\right|+c\)', 1)],
  model=r'The left side is \(\dfrac{d}{dx}\left[(1+x^2)y\right]\). So \((1+x^2)y=\displaystyle\int\sqrt{x^2+4}\,dx=\frac x2\sqrt{x^2+4}+2\log\left|x+\sqrt{x^2+4}\right|+c\).')
q('30a', 313, 'random-variable', 3, 'Two balls are drawn one by one with replacement from an urn with equal numbers of red and green balls. Find the probability distribution of the number of red balls, and its mean.',
  scheme=[(r'\(X=0,1,2\)', 0.5), (r'\(\dfrac14,\dfrac12,\dfrac14\)', 1.5), (r'Mean 1', 1)],
  model=r'Each draw is red with probability \(\frac12\). \(P(X=0)=\frac14\), \(P(X=1)=\frac12\), \(P(X=2)=\frac14\). Mean \(=\frac12+\frac24=1\).')
q('30b', 313, 'independent', 3, r"A and B throw a die alternately until one gets a 6 and wins. A starts. Find each player's probability of winning.",
  scheme=[(r'\(P(6)=\dfrac16\), \(P(\text{not }6)=\dfrac56\)', 1), (r'\(P(A)=\dfrac16\left(1+\left(\frac56\right)^2+\left(\frac56\right)^4+\dots\right)=\dfrac6{11}\)', 1.5), (r'\(P(B)=\dfrac5{11}\)', 0.5)],
  model=r'A wins on throws 1, 3, 5, ...: \(P(A)=\dfrac16\left[1+\left(\frac56\right)^2+\left(\frac56\right)^4+\dots\right]=\dfrac{1/6}{1-25/36}=\dfrac6{11}\). \(P(B)=\dfrac5{11}\).')
q(31, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=5x+10y\) subject to \(x+2y\le120\), \(x+y\ge60\), \(x-2y\ge0\), \(x,y\ge0\).',
  scheme=[(r'Correct graph', 2), (r'Corners \((40,20),(60,30),(120,0),(60,0)\); min 300 at \((60,0)\)', 1)],
  model=r'Corners: \((60,0)\): 300; \((120,0)\): 600; \((60,30)\): 600; \((40,20)\): 400. Minimum 300 at \(x=60\), \(y=0\).')

# Section D
q('32a', 304, 'linear-system', 5, r'\(A=\begin{bmatrix}-3&-2&-4\\2&1&2\\2&1&3\end{bmatrix}\), \(B=\begin{bmatrix}1&2&0\\-2&-1&-2\\0&-1&1\end{bmatrix}\). Find \(AB\) and use it to solve \(x-2y=3\), \(2x-y-z=2\), \(-2y+z=3\).',
  scheme=[(r'\(AB=I\Rightarrow B^{-1}=A\)', 1.5), (r"System is \(B'X=C\)", 0.5), (r"\(X=(B')^{-1}C=A'C\)", 1.5), (r'\(x=1,\ y=-1,\ z=1\)', 1.5)],
  model=r"\(AB=I\), so \(B^{-1}=A\). The coefficient matrix of the system is \(B'\), and \((B')^{-1}=(B^{-1})'=A'\). \(X=A'\begin{bmatrix}3\\2\\3\end{bmatrix}=\begin{bmatrix}-3&2&2\\-2&1&1\\-4&2&3\end{bmatrix}\begin{bmatrix}3\\2\\3\end{bmatrix}=\begin{bmatrix}1\\-1\\1\end{bmatrix}\).")
q('32b', 303, 'operations', 5, r'If \(f(\alpha)=\begin{bmatrix}\cos\alpha&-\sin\alpha&0\\\sin\alpha&\cos\alpha&0\\0&0&1\end{bmatrix}\), prove that \(f(\alpha)\cdot f(-\beta)=f(\alpha-\beta)\).',
  scheme=[(r'\(f(-\beta)=\begin{bmatrix}\cos\beta&\sin\beta&0\\-\sin\beta&\cos\beta&0\\0&0&1\end{bmatrix}\)', 1), (r'Multiply', 2), (r'Use \(\cos(\alpha-\beta)\), \(\sin(\alpha-\beta)\)', 1.5), (r'\(=f(\alpha-\beta)\)', 0.5)],
  model=r'\(f(\alpha)f(-\beta)\) has entries \(\cos\alpha\cos\beta+\sin\alpha\sin\beta=\cos(\alpha-\beta)\), \(\cos\alpha\sin\beta-\sin\alpha\cos\beta=-\sin(\alpha-\beta)\), \(\sin\alpha\cos\beta-\cos\alpha\sin\beta=\sin(\alpha-\beta)\), and so on, giving \(f(\alpha-\beta)\).')
q('33a', 311, 'line', 5, r'Find the equations of the diagonals of the parallelogram \(PQRS\) with \(P(4,2,-6)\), \(Q(5,-3,1)\), \(R(12,4,5)\), \(S(11,9,-2)\), and use them to find the point where they meet.',
  scheme=[(r'\(PR:\ \dfrac{x-4}8=\dfrac{y-2}2=\dfrac{z+6}{11}\)', 1), (r'\(QS:\ \dfrac{x-5}6=\dfrac{y+3}{12}=\dfrac{z-1}{-3}\)', 1), (r'Equate general points', 1.5), (r'\(k=t=\dfrac12\); \(\left(8,3,-\dfrac12\right)\)', 1.5)],
  model=r'\(PR\): \((8k+4,2k+2,11k-6)\); \(QS\): \((6t+5,12t-3,-3t+1)\). Equating \(x\) and \(y\): \(8k+4=6t+5\), \(2k+2=12t-3\), so \(k=t=\frac12\) (the \(z\) values agree too). They meet at \(\left(8,3,-\dfrac12\right)\), the midpoint of both diagonals.')
q('33b', 311, 'line', 5, r'Line \(l\) passes through \((-1,3,-2)\) and is perpendicular to \(\dfrac x1=\dfrac y2=\dfrac z3\) and \(\dfrac{x+2}{-3}=\dfrac{y-1}2=\dfrac{z+1}5\). Find its vector equation and its distance from the origin.',
  scheme=[(r'\(a+2b+3c=0,\ -3a+2b+5c=0\)', 1), (r'Direction \(\langle2,-7,4\rangle\)', 1), (r'\(\vec r=-\hat i+3\hat j-2\hat k+\lambda(2\hat i-7\hat j+4\hat k)\)', 1), (r'Distance \(\dfrac{|\vec a\times\vec b|}{|\vec b|}=\sqrt{\dfrac5{69}}\)', 2)],
  model=r'Direction \(\langle1,2,3\rangle\times\langle-3,2,5\rangle=\langle4,-14,8\rangle\propto\langle2,-7,4\rangle\). \(\vec r=-\hat i+3\hat j-2\hat k+\lambda(2\hat i-7\hat j+4\hat k)\). Distance from the origin \(=\dfrac{|\vec a\times\vec b|}{|\vec b|}=\dfrac{|-2\hat i+\hat k|}{\sqrt{69}}=\dfrac{\sqrt5}{\sqrt{69}}\).')
q(34, 308, 'area-curve', 5, r'Using integration, find the area bounded by the line \(y=\sqrt3x\), the curve \(y=\sqrt{4-x^2}\) and the \(y\)-axis in the first quadrant.',
  scheme=[(r'Figure; they meet at \(x=1\)', 1.5), (r'\(\displaystyle\int_0^1\left(\sqrt{4-x^2}-\sqrt3x\right)dx\)', 1.5), (r'\(\left[\dfrac x2\sqrt{4-x^2}+2\sin^{-1}\dfrac x2\right]_0^1-\dfrac{\sqrt3}2\)', 1), (r'\(\dfrac\pi3\)', 1)],
  model=r'\(\sqrt3x=\sqrt{4-x^2}\) at \(x=1\). Area \(=\displaystyle\int_0^1\sqrt{4-x^2}\,dx-\int_0^1\sqrt3x\,dx=\left(\frac{\sqrt3}2+\frac\pi3\right)-\frac{\sqrt3}2=\frac\pi3\) sq units.')
q(35, 301, 'function-types', 5, r'\(f:[-4,4]\to[0,4]\), \(f(x)=\sqrt{16-x^2}\). Show that \(f\) is onto but not one-one. Also find all \(a\) with \(f(a)=\sqrt7\).',
  scheme=[(r'For \(y\in[0,4]\), \(x=\pm\sqrt{16-y^2}\in[-4,4]\): onto', 2), (r'\(f(-1)=f(1)\): not one-one', 1.5), (r'\(16-a^2=7\Rightarrow a=\pm3\)', 1.5)],
  model=r'Onto: for any \(y\in[0,4]\), \(x=\sqrt{16-y^2}\in[0,4]\) gives \(f(x)=y\). Not one-one: \(f(-1)=f(1)=\sqrt{15}\). \(\sqrt{16-a^2}=\sqrt7\Rightarrow a^2=9\), \(a=\pm3\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Cylinder bore.</b> A cylinder open at the top (radius \(r\) cm, height \(h\) cm) is made from a metal sheet of area \(75\pi\) cm².<br>(i) Write the volume \(V\) in terms of \(r\). [1]<br>(ii) Find \(\dfrac{dV}{dr}\). [1]<br>(iii)(a) Find the radius for maximum volume. [2]<br>OR (iii)(b) "For maximum volume, \(h>r\)." True or false? Justify. [2]',
  scheme=[(r'(i) \(\pi r^2+2\pi rh=75\pi\Rightarrow V=\dfrac\pi2(75r-r^3)\)', 1), (r'(ii) \(\dfrac\pi2(75-3r^2)\)', 1), (r'(iii)(a) \(r=5\), \(V\'\'<0\) (or (b): false, \(h=r=5\))'.replace("\\'", "'"), 2)],
  model=r"(i) \(h=\dfrac{75-r^2}{2r}\), so \(V=\pi r^2h=\dfrac\pi2(75r-r^3)\). (ii) \(\dfrac{dV}{dr}=\dfrac\pi2(75-3r^2)\). (iii)(a) Zero at \(r=5\), and \(V''=-3\pi r<0\): maximum at \(r=5\) cm. (iii)(b) False: at \(r=5\), \(h=\dfrac{75-25}{10}=5=r\).")
q(37, 313, 'bayes', 4, r'<b>Left-handed children.</b> The chance of a left-handed child is 24% if both parents are left-handed (A), 22% if only the mother is (B), 17% if only the father is (C), and 9% if neither is (D). Take \(P(A)=P(B)=P(C)=P(D)=\dfrac14\); \(L\) is the event that the child is left-handed.<br>(i) Find \(P(L|C)\). [1]<br>(ii) Find \(P(\bar L|A)\). [1]<br>(iii)(a) Find \(P(A|L)\). [2]<br>OR (iii)(b) Find the probability that a child is left-handed, given that exactly one parent is left-handed. [2]',
  scheme=[(r'(i) \(0.17\)', 1), (r'(ii) \(0.76\)', 1), (r'(iii)(a) \(\dfrac{24}{24+22+17+9}=\dfrac13\) (or (b): \(\dfrac{0.22+0.17}2=0.195\))', 2)],
  model=r'(i) \(0.17\). (ii) \(1-0.24=0.76\). (iii)(a) \(P(A|L)=\dfrac{\frac14(0.24)}{\frac14(0.24+0.22+0.17+0.09)}=\dfrac{24}{72}=\dfrac13\). (iii)(b) \(P(L|B\cup C)=\dfrac{\frac14(0.22)+\frac14(0.17)}{\frac12}=0.195\). (The board key added the two chances to get 0.39, which is not a probability given \(B\cup C\).)')
q(38, 306, 'increasing', 4, r'<b>Electric vehicles.</b> The number of electric vehicles in use is \(V(t)=\dfrac15t^3-\dfrac52t^2+25t-2\), where \(t=1,2,3,\dots\) stands for 2001, 2002, 2003, ...<br>(i) Can this function estimate the number of vehicles in 2000? Justify. [2]<br>(ii) Prove that \(V(t)\) is an increasing function. [2]',
  scheme=[(r'(i) 2000 is \(t=0\), \(V(0)=-2<0\): no', 2), (r"(ii) \(V'(t)=\dfrac35t^2-5t+25=\dfrac35\left(t-\dfrac{25}6\right)^2+\dfrac{575}{36}>0\)", 2)],
  model=r"(i) No: 2000 corresponds to \(t=0\), and \(V(0)=-2\), but a count cannot be negative. (ii) \(V'(t)=\dfrac35t^2-5t+25\) has discriminant \(25-60<0\) and positive leading coefficient, so \(V'(t)>0\) for all \(t\): increasing.")
P.save()
