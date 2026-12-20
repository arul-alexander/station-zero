from lib import Paper
P = Paper(2024, '65/5/1')
q = P.q

# Section A
q(1, 301, 'function-types', 1, r'\(f:\mathbb R\to\mathbb R\), \(f(x)=x^2-4x+5\) is',
  ['injective but not surjective', 'surjective but not injective', 'both injective and surjective', 'neither injective nor surjective'], 'D',
  model=r'\(f(x)=(x-2)^2+1\): \(f(1)=f(3)\), so not one-one; \(f(x)\ge1\), so not onto.')
q(2, 303, 'transpose', 1, r'\(A=\begin{bmatrix}a&c&-1\\b&0&5\\1&-5&0\end{bmatrix}\) is skew-symmetric. Find \(2a-(b+c)\).', ['0', '1', '−10', '10'], 'A',
  model=r'Diagonal entries of a skew-symmetric matrix are 0, so \(a=0\); and \(c=-b\), so \(b+c=0\). Answer 0.')
q(3, 304, 'properties', 1, r'\(A\) is a square matrix of order 3 with \(|\operatorname{adj}A|=8\). Then \(|A^T|\) can be', [r'\(\sqrt2\)', r'\(-\sqrt2\)', '8', r'\(2\sqrt2\)'], 'D',
  model=r'\(|\operatorname{adj}A|=|A|^{n-1}=|A|^2=8\), so \(|A|=\pm2\sqrt2\), and \(|A^T|=|A|\). Of the options only \(2\sqrt2\) fits.')
q(4, 304, 'inverse', 1, r'The inverse of \(\begin{bmatrix}7&-3&-3\\-1&1&0\\-1&0&1\end{bmatrix}\) is \(\begin{bmatrix}1&3&3\\1&\lambda&3\\1&3&4\end{bmatrix}\). Find \(\lambda\).', ['−4', '1', '3', '4'], 'D',
  model=r'Row 2 of the first times column 2 of the second must be 1: \(-3+\lambda+0=1\), so \(\lambda=4\).')
q(5, 303, 'operations', 1, r'\(\begin{bmatrix}x&2&0\end{bmatrix}\begin{bmatrix}5\\-1\\x\end{bmatrix}=\begin{bmatrix}3&1\end{bmatrix}\begin{bmatrix}-2\\x\end{bmatrix}\). Find \(x\).', ['−1', '0', '1', '2'], 'A',
  model=r'\(5x-2=-6+x\), so \(4x=-4\), \(x=-1\).')
q(6, 303, 'operations', 1, r'\(A=[a_{ij}]\) is \(2\times2\) with \(a_{ij}=\max(i,j)-\min(i,j)\). Find \(A^2\).',
  [r'\(\begin{bmatrix}0&0\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}0&1\\1&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\0&1\end{bmatrix}\)', r'\(\begin{bmatrix}1&1\\1&1\end{bmatrix}\)'], 'C',
  model=r'\(a_{ij}=|i-j|\), so \(A=\begin{bmatrix}0&1\\1&0\end{bmatrix}\) and \(A^2=I\).')
q(7, 305, 'implicit', 1, r'If \(xe^y=1\), find \(\dfrac{dy}{dx}\) at \(x=1\).', ['−1', '1', r'\(-e\)', r'\(-\dfrac1e\)'], 'A',
  model=r'\(y=-\log x\), so \(\dfrac{dy}{dx}=-\dfrac1x=-1\) at \(x=1\).')
q(8, 305, 'parametric', 1, r'The derivative of \(e^{\sin^2x}\) with respect to \(\cos x\) is',
  [r'\(\sin x\,e^{\sin^2x}\)', r'\(\cos x\,e^{\sin^2x}\)', r'\(-2\cos x\,e^{\sin^2x}\)', r'\(-2\sin^2x\cos x\,e^{\sin^2x}\)'], 'C',
  model=r'\(\dfrac{e^{\sin^2x}\cdot2\sin x\cos x}{-\sin x}=-2\cos x\,e^{\sin^2x}\).')
q(9, 306, 'maxima-minima', 1, r'\(f(x)=\dfrac x2+\dfrac2x\) has a local minimum at \(x=\)', ['2', '1', '0', '−2'], 'A',
  model=r"\(f'(x)=\dfrac12-\dfrac2{x^2}=0\) at \(x=\pm2\); \(f''=\dfrac4{x^3}>0\) at \(x=2\).")
q(10, 306, 'rate', 1, r'On \(y=7x-x^3\), \(x\) increases at 2 units/s. The rate of change of the slope when \(x=5\) is', ['−60 units/s', '60 units/s', '−70 units/s', '−140 units/s'], 'A',
  model=r'Slope \(m=7-3x^2\), \(\dfrac{dm}{dt}=-6x\dfrac{dx}{dt}=-6(5)(2)=-60\).')
q(11, 307, 'substitution', 1, r'\(\displaystyle\int\frac{dx}{x(\log x)^2}=\)',
  [r'\(2\log(\log x)+c\)', r'\(-\dfrac1{\log x}+c\)', r'\(\dfrac{(\log x)^3}3+c\)', r'\(\dfrac3{(\log x)^3}+c\)'], 'B',
  model=r'With \(t=\log x\): \(\displaystyle\int t^{-2}dt=-\frac1t+c\).')
q(12, 307, 'properties', 1, r'\(\displaystyle\int_{-1}^1x|x|\,dx=\)', [r'\(\dfrac16\)', r'\(\dfrac13\)', r'\(-\dfrac16\)', '0'], 'D',
  model=r'\(x|x|\) is odd, so the integral over \([-1,1]\) is 0.')
q(13, 308, 'area-curve', 1, r'The area bounded by \(y^2=4x\) and the \(x\)-axis between \(x=0\) and \(x=1\) is', [r'\(\dfrac23\)', r'\(\dfrac83\)', '3', r'\(\dfrac43\)'], 'D',
  model=r'Using the upper branch: \(\displaystyle\int_0^12\sqrt x\,dx=\frac43\).')
q(14, 309, 'order-degree', 1, r'The order of \(\dfrac{d^4y}{dx^4}-\sin\left(\dfrac{d^2y}{dx^2}\right)=5\) is', ['4', '3', '2', 'not defined'], 'A',
  model='The highest derivative is the fourth. (The degree is not defined, but the order is.)')
q(15, 310, 'basics', 1, r'\(P\) and \(Q\) have position vectors \(\vec p\) and \(\vec q\). \(R\) divides \(PQ\) in the ratio \(3:1\) and \(S\) is the midpoint of \(PR\). The position vector of \(S\) is',
  [r'\(\dfrac{\vec p+3\vec q}4\)', r'\(\dfrac{\vec p+3\vec q}8\)', r'\(\dfrac{5\vec p+3\vec q}4\)', r'\(\dfrac{5\vec p+3\vec q}8\)'], 'D',
  model=r'\(\vec r=\dfrac{3\vec q+\vec p}4\), so \(\vec s=\dfrac12\left(\vec p+\dfrac{\vec p+3\vec q}4\right)=\dfrac{5\vec p+3\vec q}8\).')
q(16, 311, 'direction', 1, r'The angle the line \(\dfrac x1=\dfrac y{-1}=\dfrac z0\) makes with the positive \(y\)-axis is',
  [r'\(\dfrac{5\pi}6\)', r'\(\dfrac{3\pi}4\)', r'\(\dfrac{5\pi}4\)', r'\(\dfrac{7\pi}4\)'], 'B',
  model=r'Direction cosines \(\left(\frac1{\sqrt2},-\frac1{\sqrt2},0\right)\): \(\cos\beta=-\frac1{\sqrt2}\), \(\beta=\dfrac{3\pi}4\).')
q(17, 311, 'line', 1, r'The Cartesian equation of the line through \((1,-3,2)\) parallel to \(\vec r=(2+\lambda)\hat i+\lambda\hat j+(2\lambda-1)\hat k\) is',
  [r'\(\dfrac{x-1}2=\dfrac{y+3}0=\dfrac{z-2}{-1}\)', r'\(\dfrac{x+1}1=\dfrac{y-3}1=\dfrac{z+2}2\)', r'\(\dfrac{x+1}2=\dfrac{y-3}0=\dfrac{z+2}{-1}\)', r'\(\dfrac{x-1}1=\dfrac{y+3}1=\dfrac{z-2}2\)'], 'D',
  model=r'The given line has direction \(\langle1,1,2\rangle\) (the coefficients of \(\lambda\)).')
q(18, 313, 'conditional', 1, r'\(P(A|B)=P(B|A)\ne0\). Then', [r'\(A\subset B\), but \(A\ne B\)', r'\(A=B\)', r'\(A\cap B=\phi\)', r'\(P(A)=P(B)\)'], 'D',
  model=r'\(\dfrac{P(A\cap B)}{P(B)}=\dfrac{P(A\cap B)}{P(A)}\) with \(P(A\cap B)\ne0\), so \(P(A)=P(B)\).')
q(19, 302, 'domain-range', 1, r'Assertion (A): The domain of \(y=\cos^{-1}x\) is \([-1,1]\).<br>Reason (R): The range of the principal value branch of \(y=\cos^{-1}x\) is \([0,\pi]-\left\{\dfrac\pi2\right\}\).',
  ans='C', ar=True, model=r'(A) is true. The range is all of \([0,\pi]\) (\(\cos^{-1}0=\frac\pi2\)), so (R) is false.')
q(20, 310, 'basics', 1, r'Assertion (A): The vectors \(\vec a=6\hat i+2\hat j-8\hat k\), \(\vec b=10\hat i-2\hat j-6\hat k\), \(\vec c=4\hat i-4\hat j+2\hat k\) represent the sides of a right-angled triangle.<br>Reason (R): Three non-zero vectors, no two collinear, form a triangle if their resultant is zero or the sum of two of them equals the third.',
  ans='B', ar=True, model=r'\(\vec a+\vec c=\vec b\), so they form a triangle, and \(\vec a\cdot\vec c=24-8-16=0\): right-angled. (R) is true but only explains the triangle, not the right angle.')

# Section B
q(21, 302, 'principal-value', 2, r'Find \(k\) if \(\sin^{-1}\left[k\tan\left(2\cos^{-1}\dfrac{\sqrt3}2\right)\right]=\dfrac\pi3\).',
  scheme=[(r'\(\cos^{-1}\dfrac{\sqrt3}2=\dfrac\pi6\), so \(k\tan\dfrac\pi3=\sin\dfrac\pi3\)', 1), (r'\(k\sqrt3=\dfrac{\sqrt3}2\Rightarrow k=\dfrac12\)', 1)],
  model=r'\(2\cos^{-1}\frac{\sqrt3}2=\frac\pi3\), so \(k\sqrt3=\sin\frac\pi3=\frac{\sqrt3}2\): \(k=\dfrac12\).')
q('22a', 305, 'continuity', 2, r'Is \(f(x)=\begin{cases}x\sin\dfrac1x,&x\ne0\\0,&x=0\end{cases}\) continuous at \(x=0\)?',
  scheme=[(r'\(\displaystyle\lim_{x\to0}x\sin\frac1x=0\) (bounded times 0)', 1.5), (r'\(=f(0)\): continuous', 0.5)],
  model=r'\(\left|x\sin\frac1x\right|\le|x|\to0\), so the limit is 0, which equals \(f(0)\). Continuous.')
q('22b', 305, 'continuity', 2, r'Check the differentiability of \(f(x)=|x-5|\) at \(x=5\).',
  scheme=[(r'LHD \(=-1\)', 1), (r'RHD \(=1\)', 0.5), (r'Not differentiable', 0.5)],
  model=r'Left: \(\dfrac{|{-h}|}{-h}=-1\). Right: \(\dfrac{|h|}h=1\). They differ, so \(f\) is not differentiable at \(x=5\).')
q(23, 306, 'rate', 2, r'The area of a circle increases at 2 cm²/s. How fast is the circumference increasing when \(r=5\) cm?',
  scheme=[(r'\(2\pi r\dfrac{dr}{dt}=2\Rightarrow\dfrac{dr}{dt}=\dfrac1{\pi r}\)', 1), (r'\(\dfrac{dC}{dt}=2\pi\dfrac{dr}{dt}=\dfrac2r=\dfrac25\) cm/s', 1)],
  model=r'\(\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}=2\), so \(\dfrac{dr}{dt}=\dfrac1{\pi r}\). \(\dfrac{dC}{dt}=2\pi\cdot\dfrac1{\pi r}=\dfrac2r=\dfrac25\) cm/s.')
q('24a', 307, 'substitution', 2, r'Find \(\displaystyle\int\cos^3x\,e^{\log\sin x}\,dx\).',
  scheme=[(r'\(e^{\log\sin x}=\sin x\); \(t=\cos x\)', 1), (r'\(-\dfrac{\cos^4x}4+C\)', 1)],
  model=r'\(e^{\log\sin x}=\sin x\). With \(t=\cos x\): \(-\displaystyle\int t^3dt=-\frac{\cos^4x}4+C\).')
q('24b', 307, 'special', 2, r'Find \(\displaystyle\int\frac{dx}{5+4x-x^2}\).',
  scheme=[(r'\(5+4x-x^2=3^2-(x-2)^2\)', 1), (r'\(\dfrac16\log\left|\dfrac{1+x}{5-x}\right|+C\)', 1)],
  model=r'\(\displaystyle\int\frac{dx}{3^2-(x-2)^2}=\frac1{6}\log\left|\frac{3+(x-2)}{3-(x-2)}\right|+C=\frac16\log\left|\frac{1+x}{5-x}\right|+C\).')
q(25, 311, 'line', 2, r'Find the vector equation of the line through \((2,3,-5)\) making equal angles with the coordinate axes.',
  scheme=[(r'\(3l^2=1\): direction cosines \(\dfrac1{\sqrt3}(1,1,1)\)', 1), (r'\(\vec r=2\hat i+3\hat j-5\hat k+\lambda(\hat i+\hat j+\hat k)\)', 1)],
  model=r'Equal angles give equal direction cosines, \(l=m=n=\frac1{\sqrt3}\), so direction ratios \(1,1,1\). \(\vec r=2\hat i+3\hat j-5\hat k+\lambda(\hat i+\hat j+\hat k)\).')

# Section C
q('26a', 305, 'log-diff', 3, r'Find \(\dfrac{dy}{dx}\) if \((\cos x)^y=(\cos y)^x\).',
  scheme=[(r'\(y\log\cos x=x\log\cos y\)', 1), (r"\(y'\log\cos x-y\tan x=\log\cos y-x\tan y\,y'\)", 1.5), (r'\(\dfrac{dy}{dx}=\dfrac{\log\cos y+y\tan x}{\log\cos x+x\tan y}\)', 0.5)],
  model=r"Take logs: \(y\log\cos x=x\log\cos y\). Differentiate: \(y'\log\cos x-y\tan x=\log\cos y-x\tan y\,y'\). So \(\dfrac{dy}{dx}=\dfrac{\log\cos y+y\tan x}{\log\cos x+x\tan y}\).")
q('26b', 305, 'implicit', 3, r'If \(\sqrt{1-x^2}+\sqrt{1-y^2}=a(x-y)\), prove that \(\dfrac{dy}{dx}=\sqrt{\dfrac{1-y^2}{1-x^2}}\).',
  scheme=[(r'\(x=\sin A\), \(y=\sin B\): \(\cos A+\cos B=a(\sin A-\sin B)\)', 0.5), (r'\(\cot\dfrac{A-B}2=a\Rightarrow\sin^{-1}x-\sin^{-1}y=2\cot^{-1}a\)', 1.5), (r'Differentiate', 1)],
  model=r'Put \(x=\sin A\), \(y=\sin B\): \(2\cos\frac{A+B}2\cos\frac{A-B}2=2a\cos\frac{A+B}2\sin\frac{A-B}2\), so \(\cot\frac{A-B}2=a\) and \(\sin^{-1}x-\sin^{-1}y=2\cot^{-1}a\), a constant. Differentiating: \(\dfrac1{\sqrt{1-x^2}}-\dfrac{y\'}{\sqrt{1-y^2}}=0\), which gives the result.'.replace("\\'", "'"))
q(27, 305, 'second-derivative', 3, r'If \(x=a\sin^3\theta\), \(y=b\cos^3\theta\), find \(\dfrac{d^2y}{dx^2}\) at \(\theta=\dfrac\pi4\).',
  scheme=[(r'\(\dfrac{dx}{d\theta}=3a\sin^2\theta\cos\theta\), \(\dfrac{dy}{d\theta}=-3b\cos^2\theta\sin\theta\)', 1), (r'\(\dfrac{dy}{dx}=-\dfrac ba\cot\theta\)', 1), (r'\(\dfrac{d^2y}{dx^2}=\dfrac b{3a^2}\sec\theta\csc^4\theta=\dfrac{4\sqrt2b}{3a^2}\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac{-3b\cos^2\theta\sin\theta}{3a\sin^2\theta\cos\theta}=-\dfrac ba\cot\theta\). \(\dfrac{d^2y}{dx^2}=\dfrac ba\csc^2\theta\cdot\dfrac1{3a\sin^2\theta\cos\theta}=\dfrac b{3a^2}\sec\theta\csc^4\theta\). At \(\frac\pi4\): \(\dfrac b{3a^2}\cdot\sqrt2\cdot4=\dfrac{4\sqrt2\,b}{3a^2}\).')
q('28a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^\pi\frac{e^{\cos x}}{e^{\cos x}+e^{-\cos x}}\,dx\).',
  scheme=[(r'Replace \(x\) by \(\pi-x\): \(I=\displaystyle\int_0^\pi\frac{e^{-\cos x}}{e^{-\cos x}+e^{\cos x}}dx\)', 1.5), (r'\(2I=\pi\Rightarrow I=\dfrac\pi2\)', 1.5)],
  model=r'Since \(\cos(\pi-x)=-\cos x\), the same integral equals \(\displaystyle\int_0^\pi\frac{e^{-\cos x}}{e^{-\cos x}+e^{\cos x}}dx\). Adding, \(2I=\displaystyle\int_0^\pi dx=\pi\), so \(I=\dfrac\pi2\).')
q('28b', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{2x+1}{(x+1)^2(x-1)}\,dx\).',
  scheme=[(r'\(-\dfrac3{4(x+1)}+\dfrac1{2(x+1)^2}+\dfrac3{4(x-1)}\)', 1.5), (r'\(\dfrac34\log\left|\dfrac{x-1}{x+1}\right|-\dfrac1{2(x+1)}+C\)', 1.5)],
  model=r'\(\dfrac{2x+1}{(x+1)^2(x-1)}=\dfrac{-3/4}{x+1}+\dfrac{1/2}{(x+1)^2}+\dfrac{3/4}{x-1}\). Integrating: \(\dfrac34\log\left|\dfrac{x-1}{x+1}\right|-\dfrac1{2(x+1)}+C\).')
q('29a', 309, 'linear', 3, r'Find the particular solution of \(\dfrac{dy}{dx}-2xy=3x^2e^{x^2}\), \(y(0)=5\).',
  scheme=[(r'IF \(=e^{-x^2}\)', 1), (r'\(ye^{-x^2}=\displaystyle\int3x^2dx=x^3+C\)', 1), (r'\(C=5\): \(y=(x^3+5)e^{x^2}\)', 1)],
  model=r'\(P=-2x\), IF \(=e^{-x^2}\). \(ye^{-x^2}=\displaystyle\int3x^2\,dx=x^3+C\). \(y(0)=5\Rightarrow C=5\): \(y=(x^3+5)e^{x^2}\).')
q('29b', 309, 'homogeneous', 3, r'Solve \(x^2\,dy+y(x+y)\,dx=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=-\dfrac yx-\dfrac{y^2}{x^2}\); \(y=vx\)', 1), (r'\(\displaystyle\int\frac{dv}{v(v+2)}=-\int\frac{dx}x\)', 1), (r'\(\dfrac12\log\left|\dfrac v{v+2}\right|=\log\dfrac C{x}\Rightarrow x^2y=k(y+2x)\)', 1)],
  model=r'With \(y=vx\): \(x\dfrac{dv}{dx}=-v^2-2v\). \(\displaystyle\int\frac{dv}{v(v+2)}=\frac12\log\left|\frac v{v+2}\right|=-\log|x|+c\). So \(\dfrac{y}{y+2x}=\dfrac k{x^2}\), i.e. \(x^2y=k(y+2x)\).')
q(30, 310, 'cross', 3, r'Find a vector of magnitude 4 perpendicular to both \(2\hat i-\hat j+\hat k\) and \(\hat i+\hat j-\hat k\), and verify your answer.',
  scheme=[(r'\(\vec a\times\vec b=3\hat j+3\hat k\)', 1), (r'\(4\cdot\dfrac{3\hat j+3\hat k}{3\sqrt2}=2\sqrt2\hat j+2\sqrt2\hat k\)', 1), (r'Verify: magnitude 4, dot products 0', 1)],
  model=r'\(\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\2&-1&1\\1&1&-1\end{vmatrix}=0\hat i+3\hat j+3\hat k\), magnitude \(3\sqrt2\). Answer \(\pm(2\sqrt2\hat j+2\sqrt2\hat k)\). Check: \(\sqrt{8+8}=4\); with \(\vec a\): \(-2\sqrt2+2\sqrt2=0\); with \(\vec b\): \(2\sqrt2-2\sqrt2=0\).')
q(31, 313, 'random-variable', 3, r'\(X\) takes values 1, 2, 3, 4, 5 with probabilities \(0.2, a, a, 0.2, b\). If \(E(X)=3\), find \(a\) and \(b\), and \(P(X\ge3)\).',
  scheme=[(r'\(2a+b=0.6\)', 1), (r'\(E(X)=1+5a+5b=3\)', 1), (r'\(a=b=\dfrac15\); \(P(X\ge3)=\dfrac35\)', 1)],
  model=r'Total: \(0.4+2a+b=1\Rightarrow2a+b=0.6\). Mean: \(0.2+2a+3a+0.8+5b=3\Rightarrow a+b=0.4\). So \(a=0.2\), \(b=0.2\). \(P(X\ge3)=1-0.2-0.2=\dfrac35\).')

# Section D
q('32a', 304, 'linear-system', 5, r'\(A=\begin{bmatrix}1&2&-3\\2&0&-3\\1&2&0\end{bmatrix}\). Find \(A^{-1}\) and solve \(x+2y-3z=1\), \(2x-3z=2\), \(x+2y=3\).',
  scheme=[(r'\(|A|=-12\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}6&-6&-6\\-3&3&-3\\4&0&-4\end{bmatrix}\)', 2), (r'\(A^{-1}=-\dfrac1{12}\operatorname{adj}A\)', 0.5), (r'\(x=2,\ y=\dfrac12,\ z=\dfrac23\)', 1.5)],
  model=r'\(|A|=1(6)-2(3)-3(4)=-12\). \(A^{-1}=-\dfrac1{12}\begin{bmatrix}6&-6&-6\\-3&3&-3\\4&0&-4\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}1\\2\\3\end{bmatrix}=-\dfrac1{12}\begin{bmatrix}-24\\-6\\-8\end{bmatrix}\): \(x=2\), \(y=\dfrac12\), \(z=\dfrac23\).')
q('32b', 304, 'linear-system', 5, r'Find \(\begin{bmatrix}1&2&-3\\2&3&2\\3&-3&-4\end{bmatrix}\begin{bmatrix}-6&17&13\\14&5&-8\\-15&9&-1\end{bmatrix}\) and hence solve \(x+2y-3z=-4\), \(2x+3y+2z=2\), \(3x-3y-4z=11\).',
  scheme=[(r'Product \(=67I\)', 2), (r'So \(A^{-1}=\dfrac1{67}\begin{bmatrix}-6&17&13\\14&5&-8\\-15&9&-1\end{bmatrix}\)', 1), (r'\(x=3,\ y=-2,\ z=1\)', 2)],
  model=r'The product is \(67I\), so the inverse of the first matrix is \(\dfrac1{67}\) times the second. \(X=\dfrac1{67}\begin{bmatrix}-6&17&13\\14&5&-8\\-15&9&-1\end{bmatrix}\begin{bmatrix}-4\\2\\11\end{bmatrix}=\dfrac1{67}\begin{bmatrix}201\\-134\\67\end{bmatrix}\): \(x=3\), \(y=-2\), \(z=1\).')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the region bounded by \(4x^2+y^2=36\).',
  scheme=[(r'Ellipse \(\dfrac{x^2}9+\dfrac{y^2}{36}=1\); figure', 1), (r'Area \(=4\displaystyle\int_0^32\sqrt{9-x^2}\,dx\)', 1.5), (r'\(8\left[\dfrac x2\sqrt{9-x^2}+\dfrac92\sin^{-1}\dfrac x3\right]_0^3\)', 1.5), (r'\(18\pi\) sq units', 1)],
  model=r'\(y=2\sqrt{9-x^2}\) in the first quadrant. Area \(=4\displaystyle\int_0^32\sqrt{9-x^2}\,dx=8\left[\frac x2\sqrt{9-x^2}+\frac92\sin^{-1}\frac x3\right]_0^3=8\cdot\frac{9\pi}4=18\pi\) sq units (the same as \(\pi ab=\pi\cdot3\cdot6\)).')
q('34a', 311, 'line', 5, r'Find the foot of the perpendicular from \((2,3,-8)\) to the line \(\dfrac{4-x}2=\dfrac y6=\dfrac{1-z}3\), and the perpendicular distance.',
  scheme=[(r'Standard form \(\dfrac{x-4}{-2}=\dfrac y6=\dfrac{z-1}{-3}\)', 0.5), (r'Foot \(B(-2\lambda+4,6\lambda,-3\lambda+1)\)', 0.5), (r'\(\overrightarrow{AB}\cdot\langle-2,6,-3\rangle=0\Rightarrow\lambda=1\)', 2), (r'\(B(2,6,-2)\)', 1), (r'Distance \(3\sqrt5\)', 1)],
  model=r'Direction \(\langle-2,6,-3\rangle\), point \((4,0,1)\). \(\overrightarrow{AB}=\langle2-2\lambda,6\lambda-3,9-3\lambda\rangle\); dotting with the direction: \(49\lambda-49=0\), \(\lambda=1\). Foot \((2,6,-2)\). \(\overrightarrow{AB}=\langle0,3,6\rangle\), distance \(3\sqrt5\) units.')
q('34b', 311, 'shortest-distance', 5, r'Find the shortest distance between \(L_1\), the line through \((2,-1,1)\) parallel to \(\dfrac x1=\dfrac y1=\dfrac z3\), and \(L_2:\ \vec r=\hat i+(2\mu+1)\hat j-(\mu+2)\hat k\).',
  scheme=[(r'\(L_1:\ \vec r=2\hat i-\hat j+\hat k+\lambda(\hat i+\hat j+3\hat k)\)', 1), (r'\(L_2:\ \vec r=\hat i+\hat j-2\hat k+\mu(2\hat j-\hat k)\)', 0.5), (r'\(\vec a_2-\vec a_1=-\hat i+2\hat j-3\hat k\), \(\vec b_1\times\vec b_2=-7\hat i+\hat j+2\hat k\)', 2), (r'\(\dfrac{3}{3\sqrt6}=\dfrac1{\sqrt6}\)', 1.5)],
  model=r'\(L_2=\hat i+\hat j-2\hat k+\mu(2\hat j-\hat k)\). \(\vec b_1\times\vec b_2=\langle1,1,3\rangle\times\langle0,2,-1\rangle=\langle-7,1,2\rangle\), magnitude \(3\sqrt6\). \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=\langle-1,2,-3\rangle\cdot\langle-7,1,2\rangle=3\). SD \(=\dfrac1{\sqrt6}\) units.')
q(35, 312, 'corner-point', 5, r'Solve graphically: maximise \(Z=60x+40y\) subject to \(x+2y\le12\), \(2x+y\le12\), \(4x+5y\ge20\), \(x,y\ge0\).',
  scheme=[(r'Correct graph', 3.5), (r'Corners \((0,4),(0,6),(4,4),(6,0),(5,0)\) with \(Z\)', 1), (r'Max 400 at \((4,4)\)', 0.5)],
  model=r'Corners: \((0,4)\): 160; \((0,6)\): 240; \((4,4)\) (where \(x+2y=12\) meets \(2x+y=12\)): 400; \((6,0)\): 360; \((5,0)\): 300. Maximum 400 at \(x=4\), \(y=4\).')

# Section E
q(36, 301, 'equivalence', 4, r'<b>Rail lines.</b> \(L\) is the set of rail lines on a track and \(R=\{(l_1,l_2):l_1\parallel l_2\}\) on \(L\).<br>(i) Is \(R\) symmetric? [1]<br>(ii) Is \(R\) transitive? [1]<br>(iii)(a) One line is \(y=3x+2\). Find the set of lines related to it by \(R\). [2]<br>OR (iii)(b) For \(S=\{(l_1,l_2):l_1\perp l_2\}\), check whether \(S\) is symmetric and transitive. [2]',
  scheme=[(r'(i) Yes: \(l_1\parallel l_2\Rightarrow l_2\parallel l_1\)', 1), (r'(ii) Yes: \(l_1\parallel l_2\), \(l_2\parallel l_3\Rightarrow l_1\parallel l_3\)', 1), (r'(iii)(a) \(\{y=3x+c:c\in\mathbb R\}\) (or (b): symmetric, not transitive)', 2)],
  model=r'(i) Symmetric: parallel is a two-way relation. (ii) Transitive: lines parallel to the same line are parallel. (iii)(a) All lines of slope 3: \(\{y=3x+c:c\in\mathbb R\}\). (iii)(b) \(S\) is symmetric, but not transitive: \(l_1\perp l_2\) and \(l_2\perp l_3\) give \(l_1\parallel l_3\), not perpendicular. (The board paper printed this case with parts (a) and (b) as alternatives; it is arranged here in the usual (iii) OR pattern.)')
q(37, 306, 'maxima-minima', 4, r'<b>Visiting card.</b> A rectangular card must hold 24 cm² of printed matter, \(x\) cm wide and \(y\) cm high. The top and bottom margins are 1 cm and the left and right margins 1.5 cm.<br>(i) Write the area of the card in terms of \(x\). [2]<br>(ii) Find the dimensions of the card of least area. [2]',
  scheme=[(r'(i) \(A=(x+3)(y+2)\), \(xy=24\): \(A(x)=2x+\dfrac{72}x+30\)', 2), (r"(ii) \(A'=2-\dfrac{72}{x^2}=0\Rightarrow x=6\), \(A''>0\)", 1.5), (r'Card 9 cm by 6 cm', 0.5)],
  model=r"(i) Card \((x+3)\) by \((y+2)\) with \(y=\dfrac{24}x\): \(A(x)=(x+3)\left(\dfrac{24}x+2\right)=2x+\dfrac{72}x+30\). (ii) \(A'(x)=2-\dfrac{72}{x^2}=0\Rightarrow x=6\), \(A''=\dfrac{144}{x^3}>0\): minimum. \(y=4\), so the card is 9 cm by 6 cm.")
q(38, 313, 'bayes', 4, r'<b>Paying bills.</b> 70% of customers pay their first monthly bill on time. A customer who pays on time pays the next bill on time with probability 0.8; one who does not, with probability 0.4.<br>(i) \(E_1\), \(E_2\): the customer pays / does not pay the first bill on time. Find \(P(E_1)\), \(P(E_2)\). [1]<br>(ii) \(A\): the second bill is paid on time. Find \(P(A|E_1)\) and \(P(A|E_2)\). [1]<br>(iii)(a) Find the probability that the second bill is paid on time. [2]<br>OR (iii)(b) Given the second bill was paid on time, find the probability that the first was paid on time. [2]',
  scheme=[(r'(i) 0.7, 0.3', 1), (r'(ii) 0.8, 0.4', 1), (r'(iii)(a) \(0.56+0.12=0.68\) (or (b): \(\dfrac{0.56}{0.68}=\dfrac{14}{17}\))', 2)],
  model=r'(i) \(P(E_1)=0.7\), \(P(E_2)=0.3\). (ii) \(0.8\) and \(0.4\). (iii)(a) \(P(A)=0.7(0.8)+0.3(0.4)=0.68=\dfrac{17}{25}\). (iii)(b) \(P(E_1|A)=\dfrac{0.56}{0.68}=\dfrac{14}{17}\).')
P.save()
