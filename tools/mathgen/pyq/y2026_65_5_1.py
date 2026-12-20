from lib import Paper
P = Paper(2026, '65/5/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'\(A=\begin{bmatrix}-p&q\\r&p\end{bmatrix}\) and \(A^2=I\). Then',
  [r'\(1+p^2+qr=0\)', r'\(1-p^2-qr=0\)', r'\(1-p^2+qr=0\)', r'\(1+p^2-qr=0\)'], 'B',
  model=r'\(A^2=\begin{bmatrix}p^2+qr&0\\0&qr+p^2\end{bmatrix}=I\), so \(p^2+qr=1\), i.e. \(1-p^2-qr=0\).')
q(2, 303, 'operations', 1, r'A square matrix has \(A^2=A\). Then \((A-I)^3-A=\)', [r'\(I\)', r'\(-I\)', r'\(A\)', r'\(A^2\)'], 'B',
  model=r'\((A-I)^2=A^2-2A+I=I-A\). So \((A-I)^3=(I-A)(A-I)=-(I-A)^2=-(I-A)=A-I\), and \((A-I)^3-A=-I\).')
q(3, 302, 'domain-range', 1, r'Which principal value branch is <b>not</b> correctly stated?',
  [r'\(\tan^{-1}:\mathbb R\to\left(-\dfrac\pi2,\dfrac\pi2\right)\)', r'\(\sec^{-1}:\mathbb R-(-1,1)\to[0,\pi]-\left\{\dfrac\pi2\right\}\)', r'\(\cot^{-1}:\mathbb R\to(0,\pi)\)', r'\(\csc^{-1}:\mathbb R-(-1,1)\to\left[-\dfrac\pi2,\dfrac\pi2\right]\)'], 'D',
  model=r'\(\csc^{-1}\) never takes the value 0, since \(\csc0\) is undefined. Its range is \(\left[-\dfrac\pi2,\dfrac\pi2\right]-\{0\}\).')
q(4, 303, 'operations', 1, r'\(A=\begin{bmatrix}0&-3&4\\1&0&2\end{bmatrix}\), \(B=\begin{bmatrix}-3&0&1\\2&4&0\end{bmatrix}\) and \(A+B+C=O\). Then \(C=\)',
  [r'\(\begin{bmatrix}-3&-3&5\\3&4&2\end{bmatrix}\)', r'\(\begin{bmatrix}3&3&5\\-3&-4&-2\end{bmatrix}\)', r'\(\begin{bmatrix}3&3&-5\\-3&-4&-2\end{bmatrix}\)', r'\(\begin{bmatrix}-3&-3&-5\\3&4&2\end{bmatrix}\)'], 'C',
  model=r'\(A+B=\begin{bmatrix}-3&-3&5\\3&4&2\end{bmatrix}\), so \(C=-(A+B)=\begin{bmatrix}3&3&-5\\-3&-4&-2\end{bmatrix}\).')
q(5, 304, 'inverse', 1, r'\(A\) is non-singular. Which is <b>not</b> true?',
  [r'\(\operatorname{adj}A\) is singular', r'\((\operatorname{adj}A)^{-1}=\operatorname{adj}(A^{-1})\)', r'\(|A|\ne0\)', r'\(A^{-1}\) exists'], 'A',
  model=r'\(|\operatorname{adj}A|=|A|^{n-1}\ne0\), so \(\operatorname{adj}A\) is non-singular. The other three hold.')
q(6, 305, 'continuity', 1, r'\(f(x)=\begin{cases}\dfrac{x^2-4x-5}{x+1},&x\ne-1\\k,&x=-1\end{cases}\) is continuous at \(x=-1\). Find \(k\).',
  ['any real value', '6', '−1', '−6'], 'D',
  model=r'\(x^2-4x-5=(x-5)(x+1)\), so for \(x\ne-1\), \(f(x)=x-5\to-6\). So \(k=-6\).')
q(7, 304, 'area', 1, r'\(\triangle ABC\) with \(A(3,1)\), \(B(-2,1)\), \(C(0,k)\) has area 5 sq units. Find \(k\).',
  ['3, 1', '−1, 3', '−1, 2', '0, 2'], 'B',
  model=r'Area \(=\dfrac12\left|3(1-k)-2(k-1)+0\right|=\dfrac52|1-k|=5\), so \(|1-k|=2\): \(k=-1\) or \(3\).')
q(8, 305, 'inverse-trig-derivative', 1, r'Find the derivative of \(\cos^{-1}\left(\dfrac{\sin x+\cos x}{\sqrt2}\right)\), \(-\dfrac\pi4<x<\dfrac\pi4\), with respect to \(x\).',
  ['−1', '1', r'\(\dfrac\pi4\)', r'\(-\dfrac\pi4\)'], 'A',
  model=r'\(\dfrac{\sin x+\cos x}{\sqrt2}=\cos\left(\dfrac\pi4-x\right)\) and \(\dfrac\pi4-x\in\left(0,\dfrac\pi2\right)\), so the function is \(\dfrac\pi4-x\), with derivative \(-1\).')
q(9, 306, 'absolute-extrema', 1, r'The absolute minimum value of \(f(x)=(x-2)^2+5\) on \([-3,2]\) is', ['−3', '2', '5', '30'], 'C',
  model=r'\((x-2)^2\ge0\), with 0 at \(x=2\), which is in the interval. Minimum value \(5\).')
q(10, 307, 'standard', 1, r'\(\displaystyle\int\frac{dx}{\sqrt{1+\cos2x}}=\)',
  [r'\(\log\cos x+C\)', r'\(\dfrac1{\sqrt2}\log|\sec x+\tan x|+C\)', r'\(\dfrac1{\sqrt2}\log|\sec x-\tan x|+C\)', r'\(\log\sin2x+C\)'], 'B',
  model=r'\(1+\cos2x=2\cos^2x\), so the integrand is \(\dfrac1{\sqrt2}\sec x\) (where \(\cos x>0\)), giving \(\dfrac1{\sqrt2}\log|\sec x+\tan x|+C\).')
q(11, 307, 'definite', 1, r'\(\displaystyle\int_{-5}^{-1}\frac1x\,dx=\)', [r'\(-\log5\)', r'\(x^6\)', r'\(\log(-5)\)', r'\(x^{-6}\)'], 'A',
  model=r'\(\left[\log|x|\right]_{-5}^{-1}=\log1-\log5=-\log5\).')
q(12, 308, 'area-curve', 1, r'An ant crawls along the line \(y=2x-4\). Find the area bounded by this line, the \(y\)-axis, the \(x\)-axis and \(x=1\).',
  ['1 sq unit', '3 sq units', '2 sq units', '4 sq units'], 'B',
  model=r'On \([0,1]\) the line is below the \(x\)-axis (from \(-4\) to \(-2\)). Area \(=\displaystyle\int_0^1(4-2x)dx=4-1=3\).')
q(13, 309, 'order-degree', 1, r'Find the order and degree of \(1+\left(\dfrac{d^3y}{dx^3}\right)^3=\lambda\dfrac{d^2y}{dx^2}\).',
  ['order 3, degree 3', 'order 2, degree 2', 'order 3, degree 1', 'order 2, degree 1'], 'A',
  model=r'Highest derivative is \(\dfrac{d^3y}{dx^3}\) (order 3), raised to power 3 (degree 3).')
q(14, 309, 'separable', 1, r'The general solution of \(\dfrac{dy}{dx}=e^{3x-y}\) is',
  [r'\(3e^y=e^{3x}+C\)', r'\(\log(3x-y)=C\)', r'\(e^{3x-y}=C\)', r'\(-e^y+3e^{3x}=C\)'], 'A',
  model=r'\(e^ydy=e^{3x}dx\) gives \(e^y=\dfrac{e^{3x}}3+c\), i.e. \(3e^y=e^{3x}+C\).')
q(15, 312, 'corner-point', 1, r'The corner points of a feasible region are \((0,0)\), \((0,40)\), \((20,40)\), \((60,20)\), \((60,0)\). For \(Z=4x+3y\), the maximum value is',
  ['200', '300', '240', '120'], 'B',
  model=r'\(Z\): 0, 120, 200, 300, 240. Maximum 300 at \((60,20)\).')
q(16, 310, 'basics', 1, r'The point \((24,n)\) has position vector \(\vec p\) with \(|\vec p|=25\). Find \(n\).',
  [r'\(\pm49\)', r'\(\pm5\)', r'\(\pm1\)', r'\(\pm7\)'], 'D',
  model=r'\(24^2+n^2=625\), so \(n^2=49\) and \(n=\pm7\).')
q(17, 310, 'dot', 1, r'The two strips of a Red Cross sign (perpendicular to each other) lie along \(\vec a=3\hat i+2\hat j+\lambda\hat k\) and \(\vec b=2\hat i-4\hat j+5\hat k\). Find \(\lambda\).',
  ['1', r'\(\dfrac52\)', r'\(\dfrac25\)', '0'], 'C',
  model=r'Perpendicular: \(\vec a\cdot\vec b=6-8+5\lambda=0\), so \(\lambda=\dfrac25\).')
q(18, 313, 'conditional', 1, r'\(3P(A)=P(B)=\dfrac35\) and \(P(A|B)=\dfrac13\). Then \(P(A\cup B)=\)',
  [r'\(\dfrac35\)', r'\(\dfrac15\)', r'\(\dfrac2{15}\)', r'\(\dfrac25\)'], 'A',
  model=r'\(P(A)=\dfrac15\), \(P(B)=\dfrac35\), \(P(A\cap B)=P(A|B)P(B)=\dfrac15\). \(P(A\cup B)=\dfrac15+\dfrac35-\dfrac15=\dfrac35\). (The board paper gave \(P(A|B)=\dfrac23\), which makes \(P(A\cap B)=\dfrac25\) larger than \(P(A)=\dfrac15\), which is impossible; its key was \(\dfrac25\). The data is changed here so the question is consistent.)')
q(19, 301, 'equivalence', 1, r'Assertion (A): The relation \(R=\{(1,1),(1,2),(2,1),(2,2),(3,3)\}\) on \(\{1,2,3\}\) is an equivalence relation.<br>Reason (R): A relation that is reflexive, symmetric and transitive is an equivalence relation.',
  ans='A', ar=True,
  model=r'\(R\) contains all \((a,a)\), is symmetric (\((1,2)\) and \((2,1)\)), and is transitive (its classes are \(\{1,2\}\) and \(\{3\}\)). (R) is the definition used to show (A).')
q(20, 312, 'corner-point', 1, r'Assertion (A): Minimise \(Z=x+2y\) subject to \(2x+y\ge3\), \(x+2y\ge6\), \(x,y\ge0\). The corner points are \((0,3)\) and \((6,0)\), and \(Z\) is minimum at infinitely many points.<br>Reason (R): If two corner points give the same minimum value of \(Z\), every point on the segment joining them gives that minimum too.',
  ans='A', ar=True,
  model=r'\(Z(0,3)=6=Z(6,0)\), and \(Z\ge6\) on the region (it is the constraint \(x+2y\ge6\)). By (R), every point of the segment from \((0,3)\) to \((6,0)\) gives the minimum 6, so (R) explains (A).')

# Section B
q(21, 302, 'principal-value', 2, r'Evaluate \(\sin\left[\tan^{-1}\left(\tan\dfrac{3\pi}4\right)\right]\).',
  scheme=[(r'\(\tan\dfrac{3\pi}4=-1\), \(\tan^{-1}(-1)=-\dfrac\pi4\)', 1), (r'\(\sin\left(-\dfrac\pi4\right)\)', 0.5), (r'\(-\dfrac1{\sqrt2}\)', 0.5)],
  model=r'\(\tan\dfrac{3\pi}4=-1\), and the principal value \(\tan^{-1}(-1)=-\dfrac\pi4\) (not \(\frac{3\pi}4\)). So the answer is \(\sin\left(-\dfrac\pi4\right)=-\dfrac1{\sqrt2}\).')
q('22a', 305, 'log-diff', 2, r'Differentiate \(x^x\) with respect to \(x\log x\).',
  scheme=[(r'\(u=x^x,\ v=x\log x\)', 0.5), (r'\(\dfrac{du}{dx}=x^x(1+\log x)\)', 0.5), (r'\(\dfrac{dv}{dx}=1+\log x\)', 0.5), (r'\(\dfrac{du}{dv}=x^x\)', 0.5)],
  model=r'\(\dfrac{d}{dx}x^x=x^x(1+\log x)\) and \(\dfrac{d}{dx}(x\log x)=1+\log x\). Dividing: \(\dfrac{du}{dv}=x^x\).')
q('22b', 305, 'second-derivative', 2, r'If \(y=P\cos ux+Q\sin ux\), show that \(\dfrac{d^2y}{dx^2}+u^2y=0\).',
  scheme=[(r"\(y'=-Pu\sin ux+Qu\cos ux\)", 0.5), (r"\(y''=-Pu^2\cos ux-Qu^2\sin ux\)", 0.5), (r"\(y''=-u^2y\)", 0.5), (r"\(y''+u^2y=0\)", 0.5)],
  model=r"\(y'=-Pu\sin ux+Qu\cos ux\), \(y''=-u^2(P\cos ux+Q\sin ux)=-u^2y\). So \(y''+u^2y=0\).")
q(23, 306, 'increasing', 2, r'Find the values of \(x\) for which \(f(x)=\dfrac{x-3}{x+1}\), \(x\ne-1\), is increasing.',
  scheme=[(r"\(f'(x)=\dfrac{(x+1)-(x-3)}{(x+1)^2}\)", 1), (r"\(=\dfrac4{(x+1)^2}>0\)", 0.5), (r'Increasing for all \(x\in\mathbb R-\{-1\}\)', 0.5)],
  model=r"\(f'(x)=\dfrac{4}{(x+1)^2}>0\) for every \(x\ne-1\). So \(f\) is increasing on \((-\infty,-1)\) and on \((-1,\infty)\), i.e. for all \(x\in\mathbb R-\{-1\}\) (on each piece separately).")
q('24a', 310, 'dot', 2, r'Three honey bees fly along \(\vec a=2\hat i-3\hat j+\hat k\), \(\vec b=4\hat j-2\hat k\) and \(\vec c=3\hat i+2\hat k\). Find \(\lambda\) so that \(\vec a+\lambda\vec b\) is perpendicular to \(\vec c\).',
  scheme=[(r'\((\vec a+\lambda\vec b)\cdot\vec c=0\)', 0.5), (r'\(8+\lambda(-4)=0\)', 1), (r'\(\lambda=2\)', 0.5)],
  model=r'\(\vec a\cdot\vec c=6+0+2=8\) and \(\vec b\cdot\vec c=0+0-4=-4\). So \(8-4\lambda=0\), \(\lambda=2\).')
q('24b', 310, 'cross', 2, r'\(A\), \(B\), \(C\) are non-collinear with \(\overrightarrow{AB}=\hat i+2\hat j-\hat k\) and \(\overrightarrow{AC}=2\hat i-3\hat j\). Find the area of \(\triangle ABC\).',
  scheme=[(r'\(\dfrac12|\overrightarrow{AB}\times\overrightarrow{AC}|=\dfrac12|-3\hat i-2\hat j-7\hat k|\)', 1), (r'\(\dfrac{\sqrt{62}}2\)', 1)],
  model=r'\(\overrightarrow{AB}\times\overrightarrow{AC}=\begin{vmatrix}\hat i&\hat j&\hat k\\1&2&-1\\2&-3&0\end{vmatrix}=-3\hat i-2\hat j-7\hat k\), magnitude \(\sqrt{62}\). Area \(\dfrac{\sqrt{62}}2\) sq units.')
q(25, 311, 'angle', 2, r'Find the angle between the lines \(\dfrac{x-2}3=\dfrac{y+5}2=\dfrac{1-z}{-6}\) and \(\dfrac{x-7}1=\dfrac y2=\dfrac{6-z}{-2}\).',
  scheme=[(r'Direction ratios \(\langle3,2,6\rangle\) and \(\langle1,2,2\rangle\)', 0.5), (r'\(\cos\theta=\dfrac{3+4+12}{7\times3}\)', 1), (r'\(\theta=\cos^{-1}\dfrac{19}{21}\)', 0.5)],
  model=r'\(\dfrac{1-z}{-6}=\dfrac{z-1}6\) and \(\dfrac{6-z}{-2}=\dfrac{z-6}2\), so the direction ratios are \(\langle3,2,6\rangle\) (length 7) and \(\langle1,2,2\rangle\) (length 3). \(\cos\theta=\dfrac{19}{21}\), \(\theta=\cos^{-1}\dfrac{19}{21}\).')

# Section C
q(26, 306, 'rate', 3, r'A spherical balloon loses air so that its volume decreases at a rate proportional to its surface area. Show that its radius decreases at a constant rate.',
  scheme=[(r'\(\dfrac{dV}{dt}=-k(4\pi r^2)\), \(k>0\)', 1), (r'\(4\pi r^2\dfrac{dr}{dt}=-4k\pi r^2\)', 1), (r'\(\dfrac{dr}{dt}=-k\), a constant', 1)],
  model=r'\(V=\dfrac43\pi r^3\), so \(\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}\). Given \(\dfrac{dV}{dt}=-k\cdot4\pi r^2\), we get \(\dfrac{dr}{dt}=-k\): the radius falls at the constant rate \(k\).')
q('27a', 307, 'parts', 3, r'Find \(\displaystyle\int\frac{x-\sin x}{1-\cos x}\,dx\).',
  scheme=[(r'Split: \(\displaystyle\int\frac{x}{2\sin^2\frac x2}dx-\int\frac{2\sin\frac x2\cos\frac x2}{2\sin^2\frac x2}dx\)', 1.5), (r'By parts: \(-x\cot\dfrac x2+\displaystyle\int\cot\frac x2dx-\int\cot\frac x2dx\)', 1), (r'\(-x\cot\dfrac x2+C\)', 0.5)],
  model=r'\(1-\cos x=2\sin^2\frac x2\) and \(\sin x=2\sin\frac x2\cos\frac x2\). So the integrand is \(\dfrac x2\csc^2\dfrac x2-\cot\dfrac x2\). By parts, \(\displaystyle\int\frac x2\csc^2\frac x2dx=-x\cot\frac x2+\int\cot\frac x2dx\). The \(\cot\frac x2\) terms cancel: \(-x\cot\dfrac x2+C\).')
q('27b', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_0^2\frac{dx}{\sqrt{x^2+2x+3}}\).',
  scheme=[(r'\(x^2+2x+3=(x+1)^2+2\)', 1), (r'\(\left[\log\left|x+1+\sqrt{x^2+2x+3}\right|\right]_0^2\)', 1), (r'\(\log\dfrac{3+\sqrt{11}}{1+\sqrt3}\)', 1)],
  model=r'\(\displaystyle\int\frac{dx}{\sqrt{(x+1)^2+(\sqrt2)^2}}=\log\left|x+1+\sqrt{x^2+2x+3}\right|\). At 2: \(\log(3+\sqrt{11})\); at 0: \(\log(1+\sqrt3)\). Answer \(\log\dfrac{3+\sqrt{11}}{1+\sqrt3}\).')
q(28, 309, 'linear', 3, r'Solve \((x+2y^3)\,dy=y\,dx\).',
  scheme=[(r'\(\dfrac{dx}{dy}-\dfrac xy=2y^2\)', 0.5), (r'IF \(=\dfrac1y\)', 1), (r'\(\dfrac xy=\displaystyle\int2y\,dy+C\)', 1), (r'\(x=y^3+Cy\)', 0.5)],
  model=r'Treat \(x\) as a function of \(y\): \(\dfrac{dx}{dy}=\dfrac{x}y+2y^2\). IF \(=e^{-\int\frac{dy}y}=\dfrac1y\). Then \(\dfrac xy=\displaystyle\int2y\,dy=y^2+C\), so \(x=y^3+Cy\).')
q(29, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=\dfrac{2x}5+\dfrac{3y}{10}\) subject to \(2x+y\le1000\), \(x+y\le800\), \(x,y\ge0\).',
  scheme=[(r'Correct lines and shading', 1.5), (r'Corner points \((0,0),(500,0),(200,600),(0,800)\) with \(Z\)', 1), (r'Max \(Z=260\) at \((200,600)\)', 0.5)],
  model=r'\(2x+y=1000\) and \(x+y=800\) meet at \((200,600)\). \(Z\): \((0,0)\) 0; \((500,0)\) 200; \((200,600)\) \(80+180=260\); \((0,800)\) 240. Maximum 260 at \(x=200,\ y=600\).')
q('30a', 310, 'basics', 3, r'Toys \(A\), \(B\), \(C\) lie on one straight line, with position vectors \(55\hat i-2\hat j\), \(5\hat i+8\hat j\) and \(a\hat i-52\hat j\). Find \(a\).',
  scheme=[(r'\(\overrightarrow{AB}=-50\hat i+10\hat j\), \(\overrightarrow{BC}=(a-5)\hat i-60\hat j\)', 1), (r'Collinear: \(\dfrac{-50}{a-5}=\dfrac{10}{-60}\)', 1), (r'\(a=305\)', 1)],
  model=r'\(\overrightarrow{AB}=-50\hat i+10\hat j\) and \(\overrightarrow{BC}=(a-5)\hat i-60\hat j\) must be parallel: \(\dfrac{a-5}{-50}=\dfrac{-60}{10}=-6\), so \(a-5=300\) and \(a=305\).')
q('30b', 310, 'dot', 3, r'\(\vec a\), \(\vec b\), \(\vec c\) are unit vectors. Prove that \(|\vec a-\vec b|^2+|\vec b-\vec c|^2+|\vec c-\vec a|^2\le9\).',
  scheme=[(r'\(|\vec a|=|\vec b|=|\vec c|=1\)', 0.5), (r'Sum \(=6-2(\vec a\cdot\vec b+\vec b\cdot\vec c+\vec c\cdot\vec a)\)', 1.5), (r'\(=9-|\vec a+\vec b+\vec c|^2\)', 0.5), (r'\(\le9\)', 0.5)],
  model=r'Expanding, the sum is \(6-2(\vec a\cdot\vec b+\vec b\cdot\vec c+\vec c\cdot\vec a)\). Also \(|\vec a+\vec b+\vec c|^2=3+2(\vec a\cdot\vec b+\vec b\cdot\vec c+\vec c\cdot\vec a)\). So the sum is \(9-|\vec a+\vec b+\vec c|^2\le9\).')
q('31a', 313, 'conditional', 3, r'A die is rolled. \(A=\{1,2,5\}\), \(B=\{3,5\}\), \(C=\{2,3,4,5\}\). Find (i) \(P(A|C)\) and \(P(C|A)\); (ii) \(P(A\cap B|C)\) and \(P(A\cup B|C)\).',
  scheme=[(r'(i) \(P(A|C)=\dfrac24=\dfrac12\)', 1), (r'\(P(C|A)=\dfrac23\)', 0.5), (r'(ii) \(P(A\cap B|C)=\dfrac14\)', 1), (r'\(P(A\cup B|C)=\dfrac34\)', 0.5)],
  model=r'\(A\cap C=\{2,5\}\): \(P(A|C)=\dfrac24=\dfrac12\), \(P(C|A)=\dfrac23\). \(A\cap B=\{5\}\): \(P(A\cap B|C)=\dfrac14\). \(A\cup B=\{1,2,3,5\}\), and its overlap with \(C\) is \(\{2,3,5\}\): \(P(A\cup B|C)=\dfrac34\).')
q('31b', 313, 'independent', 3, r'A box has 6 cards numbered 1 to 6. A student picks two cards one by one with replacement. \(A\): the sum is 10; \(B\): the first card is not 4. Find \(P(A\cap B)\), and decide whether \(A\) and \(B\) are independent.',
  scheme=[(r'\(A=\{(4,6),(6,4),(5,5)\}\), \(n(B)=30\)', 1), (r'\(n(A\cap B)=2\): \(P(A\cap B)=\dfrac2{36}\)', 0.5), (r'\(P(A)=\dfrac1{12},\ P(B)=\dfrac56\)', 1), (r'\(P(A)P(B)=\dfrac5{72}\ne\dfrac1{18}\): not independent', 0.5)],
  model=r'36 equally likely pairs. \(A=\{(4,6),(6,4),(5,5)\}\), \(P(A)=\dfrac1{12}\). \(P(B)=\dfrac{30}{36}=\dfrac56\). \(A\cap B=\{(6,4),(5,5)\}\), \(P(A\cap B)=\dfrac1{18}\). Since \(\dfrac1{12}\cdot\dfrac56=\dfrac5{72}\ne\dfrac1{18}\), \(A\) and \(B\) are not independent.')

# Section D
q(32, 304, 'linear-system', 5, r'4 apples, 3 oranges and 2 bananas cost ₹60; 2 apples, 4 oranges and 6 bananas cost ₹90; 6 apples, 2 oranges and 3 bananas cost ₹70. Using the matrix method, find the cost of one fruit of each kind.',
  scheme=[(r'\(4x+3y+2z=60,\ 2x+4y+6z=90,\ 6x+2y+3z=70\)', 1), (r'\(|A|=50\ne0\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}0&-5&10\\30&0&-20\\-20&10&10\end{bmatrix}\)', 1.5), (r'\(A^{-1}=\dfrac1{50}\operatorname{adj}A\)', 0.5), (r'\(x=5,\ y=8,\ z=8\)', 1)],
  model=r'\(A=\begin{bmatrix}4&3&2\\2&4&6\\6&2&3\end{bmatrix}\), \(|A|=4(0)-3(-30)+2(-20)=50\). \(A^{-1}=\dfrac1{50}\begin{bmatrix}0&-5&10\\30&0&-20\\-20&10&10\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}60\\90\\70\end{bmatrix}=\dfrac1{50}\begin{bmatrix}250\\400\\400\end{bmatrix}\): an apple costs ₹5, an orange ₹8 and a banana ₹8.')
q('33a', 305, 'implicit', 5, r'If \(y\sqrt{x^2+1}=\log\left(\sqrt{x^2+1}-x\right)\), show that \((x^2+1)\dfrac{dy}{dx}+xy+1=0\).',
  scheme=[(r"\(\sqrt{x^2+1}\,y'+\dfrac{xy}{\sqrt{x^2+1}}=\dfrac{1}{\sqrt{x^2+1}-x}\left(\dfrac x{\sqrt{x^2+1}}-1\right)\)", 2), (r'Right side \(=-\dfrac1{\sqrt{x^2+1}}\)', 1), (r'Multiply by \(\sqrt{x^2+1}\): \((x^2+1)y\'+xy=-1\)'.replace("\\'", "'"), 2)],
  model=r"Differentiate: \(\sqrt{x^2+1}\,y'+\dfrac{xy}{\sqrt{x^2+1}}=\dfrac{\frac{x}{\sqrt{x^2+1}}-1}{\sqrt{x^2+1}-x}=\dfrac{x-\sqrt{x^2+1}}{\sqrt{x^2+1}\left(\sqrt{x^2+1}-x\right)}=-\dfrac1{\sqrt{x^2+1}}\). Multiplying by \(\sqrt{x^2+1}\): \((x^2+1)y'+xy=-1\), i.e. \((x^2+1)\dfrac{dy}{dx}+xy+1=0\).")
q('33b', 305, 'log-diff', 5, r'Differentiate \(x^{\cot x}+\dfrac{2x^2-3}{2x^2-x+2}\) with respect to \(x\).',
  scheme=[(r'\(u=x^{\cot x}\), \(\log u=\cot x\log x\)', 1), (r'\(\dfrac{du}{dx}=x^{\cot x}\left(\dfrac{\cot x}x-\csc^2x\log x\right)\)', 1.5), (r'\(\dfrac{dv}{dx}=\dfrac{(2x^2-x+2)(4x)-(2x^2-3)(4x-1)}{(2x^2-x+2)^2}\)', 1), (r'\(=\dfrac{-2x^2+20x-3}{(2x^2-x+2)^2}\)', 1), (r'Sum of the two', 0.5)],
  model=r'For \(u=x^{\cot x}\): \(\dfrac1u\dfrac{du}{dx}=\dfrac{\cot x}x-\csc^2x\log x\). For the quotient: numerator \((2x^2-x+2)(4x)-(2x^2-3)(4x-1)=-2x^2+20x-3\). Answer: \(x^{\cot x}\left(\dfrac{\cot x}x-\csc^2x\log x\right)+\dfrac{-2x^2+20x-3}{(2x^2-x+2)^2}\).')
q(34, 308, 'area-curve', 5, r'Sketch the curve \(100x^2+25y^2=2500\) and find the area it encloses, using integration.',
  scheme=[(r'Ellipse \(\dfrac{x^2}{25}+\dfrac{y^2}{100}=1\) sketched', 1.5), (r'Area \(=4\displaystyle\int_0^5\frac{10}5\sqrt{25-x^2}\,dx\)', 1.5), (r'\(8\left[\dfrac x2\sqrt{25-x^2}+\dfrac{25}2\sin^{-1}\dfrac x5\right]_0^5\)', 1), (r'\(50\pi\) sq units', 1)],
  model=r'Dividing by 2500: \(\dfrac{x^2}{25}+\dfrac{y^2}{100}=1\), an ellipse with semi-axes 5 (along \(x\)) and 10 (along \(y\)). In the first quadrant \(y=2\sqrt{25-x^2}\). Area \(=4\displaystyle\int_0^52\sqrt{25-x^2}dx=8\left[\frac x2\sqrt{25-x^2}+\frac{25}2\sin^{-1}\frac x5\right]_0^5=8\cdot\frac{25\pi}4=50\pi\) sq units.')
q('35a', 311, 'line', 5, r'Find the foot of the perpendicular from \((0,2,3)\) to the line \(\dfrac{-x-3}{-5}=\dfrac{1-y}{-2}=\dfrac{3z+12}9\), and hence the length of the perpendicular.',
  scheme=[(r'Line: \(\dfrac{x+3}5=\dfrac{y-1}2=\dfrac{z+4}3\)', 1), (r'General point \((5\lambda-3,2\lambda+1,3\lambda-4)\)', 0.5), (r'Direction of perpendicular \(\langle5\lambda-3,2\lambda-1,3\lambda-7\rangle\)', 0.5), (r'\(5(5\lambda-3)+2(2\lambda-1)+3(3\lambda-7)=0\Rightarrow\lambda=1\)', 1), (r'Foot \((2,3,-1)\)', 1), (r'Length \(\sqrt{21}\)', 1)],
  model=r'Standard form: \(\dfrac{x+3}5=\dfrac{y-1}2=\dfrac{z+4}3\). A point on it: \((5\lambda-3,\,2\lambda+1,\,3\lambda-4)\); the vector from \((0,2,3)\) is \(\langle5\lambda-3,\,2\lambda-1,\,3\lambda-7\rangle\). Perpendicular to \(\langle5,2,3\rangle\): \(38\lambda-38=0\), \(\lambda=1\). Foot \((2,3,-1)\); length \(\sqrt{4+1+16}=\sqrt{21}\).')
q('35b', 311, 'shortest-distance', 5, r'Find \(p\) if the shortest distance between \(\vec r=(\hat i+2\hat j+\hat k)+\lambda(\hat i-\hat j+\hat k)\) and \(\vec r=(p\hat i-\hat j-\hat k)+\mu(2\hat i+\hat j+2\hat k)\) is \(\dfrac3{\sqrt2}\) units.',
  scheme=[(r'\(\vec a_2-\vec a_1=(p-1)\hat i-3\hat j-2\hat k\)', 1), (r'\(\vec b_1\times\vec b_2=-3\hat i+3\hat k\)', 1.5), (r'\(\left|\dfrac{-3p-3}{3\sqrt2}\right|=\dfrac3{\sqrt2}\)', 1.5), (r'\(p=-4\) or \(2\)', 1)],
  model=r'\(\vec b_1\times\vec b_2=\begin{vmatrix}\hat i&\hat j&\hat k\\1&-1&1\\2&1&2\end{vmatrix}=-3\hat i+3\hat k\), magnitude \(3\sqrt2\). \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=-3(p-1)-6=-3p-3\). So \(\dfrac{|3p+3|}{3\sqrt2}=\dfrac3{\sqrt2}\), \(|p+1|=3\): \(p=2\) or \(p=-4\).')

# Section E
q(36, 301, 'equivalence', 4, r'<b>Sustainability project.</b> Seven students are chosen: girls \(A=\{G_1,G_2,G_3,G_4\}\) and boys \(B=\{B_1,B_2,B_3\}\).<br>(i) How many relations are possible from \(A\) to \(B\)? [1]<br>(ii) \(R=\{(G_1,B_1),(G_2,B_2),(G_3,B_2),(G_4,B_3),(G_1,B_2)\}\). Is \(R\) an injective function? Justify. [1]<br>(iii)(a) On \(A\), \(R=\{(x,y):x\) and \(y\) live in the same colony\(\}\). Is \(R\) an equivalence relation? [2]<br>OR (iii)(b) Can any function \(f:B\to A\) be bijective? Give a reason. [2]',
  scheme=[(r'(i) \(2^{12}=4096\)', 1), (r'(ii) No: \(G_1\) has two images, so \(R\) is not even a function', 1), (r'(iii)(a) Reflexive, symmetric and transitive: equivalence (or (b): no, since \(n(B)\ne n(A)\))', 2)],
  model=r'(i) \(A\times B\) has \(4\times3=12\) pairs, so there are \(2^{12}=4096\) relations. (ii) \(G_1\) is paired with both \(B_1\) and \(B_2\), so \(R\) is not a function at all, let alone injective. (iii)(a) Each student lives in their own colony (reflexive); "same colony" works both ways (symmetric); if \(x,y\) and \(y,z\) share a colony, so do \(x,z\) (transitive). So it is an equivalence relation. (iii)(b) No: \(B\) has 3 elements and \(A\) has 4, so \(f:B\to A\) cannot be onto.')
q(37, 313, 'bayes', 4, r'<b>Vaccines.</b> 25% of the population got vaccine \(A_1\), 35% got \(A_2\) and 40% got \(A_3\). The vaccines protect against the infection with probabilities 60%, 55% and 50%.<br>(i) Find the probability that a person who took \(A_2\) gets infected. [1]<br>(ii) Find the probability that a randomly chosen person is protected. [1]<br>(iii)(a) A randomly chosen person is infected. Find the probability that they had vaccine \(A_1\). [2]<br>OR (iii)(b) A randomly chosen person is not infected. Find the probability that they had vaccine \(A_3\). [2]',
  scheme=[(r'(i) \(0.45\)', 1), (r'(ii) \(0.25(0.6)+0.35(0.55)+0.4(0.5)=0.5425\)', 1), (r'(iii)(a) \(\dfrac{0.25\times0.4}{0.4575}=\dfrac{40}{183}\) (or (b): \(\dfrac{0.4\times0.5}{0.5425}=\dfrac{80}{217}\))', 2)],
  model=r'(i) \(1-0.55=0.45\). (ii) \(0.15+0.1925+0.2=0.5425\). (iii)(a) \(P(\text{infected})=1-0.5425=0.4575\); \(P(A_1|\text{inf})=\dfrac{0.25\times0.4}{0.4575}=\dfrac{1000}{4575}=\dfrac{40}{183}\). (iii)(b) \(P(A_3|\text{not inf})=\dfrac{0.4\times0.5}{0.5425}=\dfrac{2000}{5425}=\dfrac{80}{217}\).')
q(38, 306, 'maxima-minima', 4, r'<b>Tumblers.</b> A company makes cylindrical tumblers open at the top, all with the same fixed surface area \(S\). A tumbler has base radius \(r\), height \(h\) and volume \(V\).<br>(i) Find \(\dfrac{dV}{dr}\), with \(S\) constant. [2]<br>(ii) For the largest volume, find the relation between \(h\) and \(r\). [2]',
  scheme=[(r'\(S=2\pi rh+\pi r^2\)', 0.5), (r'\(V=\pi r^2h=\dfrac{Sr-\pi r^3}2\)', 1), (r'(i) \(\dfrac{dV}{dr}=\dfrac{S-3\pi r^2}2\)', 0.5), (r"(ii) \(V'=0\Rightarrow S=3\pi r^2\)", 1), (r"\(V''=-3\pi r<0\): maximum", 0.5), (r'\(h=\dfrac{3\pi r^2-\pi r^2}{2\pi r}=r\)', 0.5)],
  model=r"Open top: \(S=\pi r^2+2\pi rh\), so \(h=\dfrac{S-\pi r^2}{2\pi r}\) and \(V=\pi r^2h=\dfrac{Sr-\pi r^3}2\). (i) \(\dfrac{dV}{dr}=\dfrac{S-3\pi r^2}2\). (ii) \(\dfrac{dV}{dr}=0\) gives \(S=3\pi r^2\), and \(\dfrac{d^2V}{dr^2}=-3\pi r<0\): a maximum. Then \(h=\dfrac{3\pi r^2-\pi r^2}{2\pi r}=r\): height equals radius.")
P.save()
