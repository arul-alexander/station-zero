from lib import Paper
P = Paper(2025, '65/6/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r"\(AB'\) and \(B'A\) are both defined, and \(A\) is of order \(n\times m\). The order of \(B\) is",
  [r'\(n\times n\)', r'\(n\times m\)', r'\(m\times m\)', r'\(m\times n\)'], 'B',
  model=r"Let \(B\) be \(p\times q\), so \(B'\) is \(q\times p\). \(AB'\) needs \(q=m\); \(B'A\) needs \(p=n\). So \(B\) is \(n\times m\).")
q(2, 303, 'transpose', 1, r'\(A=\begin{bmatrix}-1&0&0\\0&3&0\\0&0&5\end{bmatrix}\) is a/an',
  ['scalar matrix', 'identity matrix', 'symmetric matrix', 'skew-symmetric matrix'], 'C',
  model=r"A diagonal matrix equals its transpose, so it is symmetric. Its diagonal entries differ, so it is not scalar.")
q(3, 302, 'domain-range', 1, r'A graph shows \(y=\sin x\) drawn for all \(x\), together with its mirror image in the line \(y=x\), of which the part with \(-\dfrac\pi2\le y\le\dfrac\pi2\) is a function. The graph shows',
  [r'\(y=\sin^{-1}x\) and \(y=\cos^{-1}x\)', r'\(y=\cos^{-1}x\) and \(y=\cos x\)', r'\(y=\sin^{-1}x\) and \(y=\sin x\)', r'\(y=\cos^{-1}x\) and \(y=\sin x\)'], 'C',
  model=r'The graph of an inverse function is the mirror image of the original in \(y=x\); restricted to the principal branch, the image of \(y=\sin x\) is \(y=\sin^{-1}x\).')
q(4, 303, 'transpose', 1, 'The sum of two skew-symmetric matrices of the same order is always a/an',
  ['skew-symmetric matrix', 'symmetric matrix', 'null matrix', 'identity matrix'], 'A',
  model=r"\((A+B)'=A'+B'=-A-B=-(A+B)\).")
q(5, 302, 'principal-value', 1, r'\(\sec^{-1}(-\sqrt2)-\tan^{-1}\left(\dfrac1{\sqrt3}\right)=\)',
  [r'\(\dfrac{11\pi}{12}\)', r'\(\dfrac{5\pi}{12}\)', r'\(-\dfrac{5\pi}{12}\)', r'\(\dfrac{7\pi}{12}\)'], 'D',
  model=r'\(\sec^{-1}(-\sqrt2)=\pi-\dfrac\pi4=\dfrac{3\pi}4\) and \(\tan^{-1}\dfrac1{\sqrt3}=\dfrac\pi6\). \(\dfrac{9\pi-2\pi}{12}=\dfrac{7\pi}{12}\).')
q(6, 305, 'continuity', 1, r'\(f(x)=\begin{cases}\dfrac{\log(1+ax)+\log(1-bx)}x,&x\ne0\\k,&x=0\end{cases}\) is continuous at \(x=0\). Find \(k\).',
  ['a', r'\(a+b\)', r'\(a-b\)', 'b'], 'C',
  model=r'\(\dfrac{\log(1+ax)}x\to a\) and \(\dfrac{\log(1-bx)}x\to-b\). So \(k=a-b\).')
q(7, 305, 'implicit', 1, r'If \(\tan^{-1}(x^2-y^2)=a\), where \(a\) is a constant, then \(\dfrac{dy}{dx}=\)',
  [r'\(\dfrac xy\)', r'\(-\dfrac xy\)', r'\(\dfrac ax\)', r'\(\dfrac ay\)'], 'A',
  model=r"\(x^2-y^2=\tan a\), a constant. Differentiate: \(2x-2yy'=0\), so \(y'=\dfrac xy\).")
q(8, 305, 'second-derivative', 1, r'If \(y=a\cos(\log x)+b\sin(\log x)\), then \(x^2y_2+xy_1=\)',
  [r'\(\cot(\log x)\)', r'\(y\)', r'\(-y\)', r'\(\tan(\log x)\)'], 'C',
  model=r'\(xy_1=-a\sin(\log x)+b\cos(\log x)\). Differentiate: \(xy_2+y_1=\dfrac{-a\cos(\log x)-b\sin(\log x)}x=-\dfrac yx\). So \(x^2y_2+xy_1=-y\).')
q(9, 305, 'continuity', 1, r'For \(f(x)=|x|\), \(x\in\mathbb R\), which statement is <b>incorrect</b>?',
  [r'\(f\) has a minimum value at \(x=0\)', r'\(f\) has no maximum value in \(\mathbb R\)', r'\(f\) is continuous at \(x=0\)', r'\(f\) is differentiable at \(x=0\)'], 'D',
  model=r'At 0 the left derivative is \(-1\) and the right derivative is \(1\), so \(|x|\) is not differentiable there.')
q(10, 307, 'standard', 1, r"\(f'(x)=3(x^2+2x)-\dfrac4{x^3}+5\) and \(f(1)=0\). Then \(f(x)=\)",
  [r'\(x^3+3x^2+\dfrac2{x^2}+5x+11\)', r'\(x^3+3x^2+\dfrac2{x^2}+5x-11\)', r'\(x^3+3x^2-\dfrac2{x^2}+5x-11\)', r'\(x^3-3x^2-\dfrac2{x^2}+5x-11\)'], 'B',
  model=r'Integrating: \(x^3+3x^2+\dfrac2{x^2}+5x+C\). \(f(1)=1+3+2+5+C=0\) gives \(C=-11\).')
q(11, 307, 'special', 1, r'\(\displaystyle\int\frac{x+5}{(x+6)^2}e^x\,dx=\)',
  [r'\(\log(x+6)+C\)', r'\(e^x+C\)', r'\(\dfrac{e^x}{x+6}+C\)', r'\(-\dfrac1{(x+6)^2}+C\)'], 'C',
  model=r'\(\dfrac{x+5}{(x+6)^2}=\dfrac1{x+6}-\dfrac1{(x+6)^2}\), which is \(f+f\'\) with \(f=\dfrac1{x+6}\). So the integral is \(\dfrac{e^x}{x+6}+C\).'.replace("\\'", "'"))
q(12, 309, 'order-degree', 1, r'The order and degree of \(-\dfrac{d^4y}{dx^4}+2e^{dy/dx}+y^2=0\) are',
  ['−4, 1', '4, not defined', '1, 1', '4, 1'], 'B',
  model=r'Highest derivative is fourth order. The term \(e^{dy/dx}\) is not a polynomial in the derivatives, so the degree is not defined.')
q(13, 309, 'separable', 1, r'The solution of \(\log\left(\dfrac{dy}{dx}\right)=3x+4y\) is',
  [r'\(3e^{4y}+4e^{-3x}+C=0\)', r'\(e^{3x+4y}+C=0\)', r'\(3e^{-3y}+4e^{4x}+12C=0\)', r'\(3e^{-4y}+4e^{3x}+12C=0\)'], 'D',
  model=r'\(\dfrac{dy}{dx}=e^{3x}e^{4y}\), so \(e^{-4y}dy=e^{3x}dx\): \(-\dfrac{e^{-4y}}4=\dfrac{e^{3x}}3+C\). Multiply by \(-12\): \(3e^{-4y}+4e^{3x}+12C=0\).')
q(14, 312, 'corner-point', 1, r'For \(Z=x+2y\), the feasible region \(PQRS\) has corners \(P\left(\frac3{13},\frac{24}{13}\right)\), \(Q\left(\frac32,\frac{15}4\right)\), \(R\left(\frac72,\frac34\right)\), \(S\left(\frac{18}7,\frac27\right)\). Which is correct?',
  [r'\(Z\) is minimum at \(S\)', r'\(Z\) is maximum at \(R\)', r'\(Z(P)>Z(Q)\)', r'\(Z(Q)<Z(R)\)'], 'A',
  model=r'\(Z(P)=\dfrac{51}{13}\approx3.92\), \(Z(Q)=9\), \(Z(R)=5\), \(Z(S)=\dfrac{22}7\approx3.14\). Minimum at \(S\), maximum at \(Q\).')
q(15, 312, 'corner-point', 1, r'Maximise \(Z=2x+5y\) subject to \(x+y\le4\), \(3x+3y\ge18\), \(x,y\ge0\). The solution',
  ['lies in the shaded unbounded region', r'lies in \(\triangle AOB\)', 'does not exist', r'lies in the combined region of \(\triangle AOB\) and the unbounded region'], 'C',
  model=r'\(3x+3y\ge18\) means \(x+y\ge6\), which cannot hold together with \(x+y\le4\). The feasible region is empty, so there is no solution.')
q(16, 310, 'basics', 1, r'\(|\vec a|=5\) and \(-2\le\lambda\le1\). The range of \(|\lambda\vec a|\) is',
  [r'\([0,10]\)', r'\([-2,5]\)', r'\([-2,1]\)', r'\([-10,5]\)'], 'A',
  model=r'\(|\lambda\vec a|=5|\lambda|\), and \(|\lambda|\) runs from 0 (at \(\lambda=0\)) to 2 (at \(\lambda=-2\)). Range \([0,10]\). (No option on the board paper was correct, and CBSE gave the mark for any attempt; option A is corrected here.)')
q(17, 308, 'area-curve', 1, r'The area of the region bounded by \(y^2=x\) between \(x=0\) and \(x=1\) is',
  [r'\(\dfrac32\)', r'\(\dfrac23\)', '3', r'\(\dfrac43\)'], 'D',
  model=r'The parabola has two halves, \(y=\pm\sqrt x\). Area \(=2\displaystyle\int_0^1\sqrt x\,dx=\dfrac43\).')
q(18, 313, 'independent', 1, r'A box has 4 green, 8 blue and 3 red pens. A pen is picked, its colour noted and it is put back; this is done 3 times. The probability that at least one pen picked was red is',
  [r'\(\dfrac{124}{125}\)', r'\(\dfrac1{125}\)', r'\(\dfrac{61}{125}\)', r'\(\dfrac{64}{125}\)'], 'C',
  model=r'Not red on one pick: \(\dfrac{12}{15}=\dfrac45\). \(1-\left(\dfrac45\right)^3=1-\dfrac{64}{125}=\dfrac{61}{125}\).')
q(19, 310, 'cross', 1, r'Assertion (A): If \(|\vec a\times\vec b|^2+|\vec a\cdot\vec b|^2=256\) and \(|\vec b|=8\), then \(|\vec a|=2\).<br>Reason (R): \(\sin^2\theta+\cos^2\theta=1\), \(|\vec a\times\vec b|=|\vec a||\vec b|\sin\theta\) and \(\vec a\cdot\vec b=|\vec a||\vec b|\cos\theta\).',
  ans='A', ar=True,
  model=r'By (R), the left side is \(|\vec a|^2|\vec b|^2=64|\vec a|^2=256\), so \(|\vec a|=2\). (R) is exactly the reason.')
q(20, 301, 'function-types', 1, r'Assertion (A): \(f(x)=e^x\) and \(g(x)=\log x\). Then \((f+g)(x)=e^x+\log x\), with domain \(\mathbb R\).<br>Reason (R): \(\operatorname{Dom}(f+g)=\operatorname{Dom}(f)\cap\operatorname{Dom}(g)\).',
  ans='D', ar=True,
  model=r'(R) is true. By it, the domain is \(\mathbb R\cap(0,\infty)=(0,\infty)\), not \(\mathbb R\), so (A) is false.')

# Section B
q(21, 302, 'domain-range', 2, r'Find the domain of \(f(x)=\sin^{-1}(-x^2)\).',
  scheme=[(r'\(-1\le-x^2\le1\Rightarrow0\le x^2\le1\)', 1), (r'\(-1\le x\le1\)', 1)],
  model=r'Need \(-1\le-x^2\le1\); since \(-x^2\le0\) always, this is \(x^2\le1\): domain \([-1,1]\).')
q('22a', 305, 'chain', 2, r'Differentiate \(\sqrt{e^{\sqrt{2x}}}\) with respect to \(e^{\sqrt{2x}}\), for \(x>0\).',
  scheme=[(r'\(u=\sqrt v\) with \(v=e^{\sqrt{2x}}\)', 0.5), (r'\(\dfrac{du}{dv}=\dfrac1{2\sqrt v}\)', 1), (r'\(=\dfrac1{2\sqrt{e^{\sqrt{2x}}}}\)', 0.5)],
  model=r'Let \(v=e^{\sqrt{2x}}\); then the function is \(\sqrt v\), whose derivative with respect to \(v\) is \(\dfrac1{2\sqrt v}=\dfrac1{2\sqrt{e^{\sqrt{2x}}}}\).')
q('22b', 305, 'log-diff', 2, r'If \(x^y=y^x\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(y\log x=x\log y\)', 0.5), (r"\(\dfrac yx+\log x\,y'=\dfrac xy\,y'+\log y\)", 1), (r"\(y'=\dfrac{y(x\log y-y)}{x(y\log x-x)}\)", 0.5)],
  model=r"Logs: \(y\log x=x\log y\). Differentiate: \(y'\log x+\dfrac yx=\log y+\dfrac xyy'\). So \(\dfrac{dy}{dx}=\dfrac{\log y-\frac yx}{\log x-\frac xy}=\dfrac{y(x\log y-y)}{x(y\log x-x)}\).")
q(23, 306, 'increasing', 2, r'Is \(f(x)=\dfrac{x-4}{x+1}\), \(x\ne-1\), increasing or decreasing?',
  scheme=[(r"\(f'(x)=\dfrac{5}{(x+1)^2}>0\)", 1.5), (r'Increasing on its domain', 0.5)],
  model=r"\(f'(x)=\dfrac{(x+1)-(x-4)}{(x+1)^2}=\dfrac5{(x+1)^2}>0\) for \(x\ne-1\). So \(f\) is increasing on \((-\infty,-1)\) and on \((-1,\infty)\).")
q('24a', 310, 'basics', 2, r'\(\vec a\) and \(\vec b\) are the position vectors of \(A\) and \(B\). Find the position vector of \(C\) on \(BA\) produced such that \(BC=3BA\).',
  scheme=[(r'\(C\) divides \(BA\) externally in the ratio \(3:2\)', 1), (r'\(\vec c=3\vec a-2\vec b\)', 1)],
  model=r'\(\overrightarrow{BC}=3\overrightarrow{BA}\): \(\vec c-\vec b=3(\vec a-\vec b)\), so \(\vec c=3\vec a-2\vec b\).')
q('24b', 310, 'basics', 2, r'\(\vec r\) is inclined at equal angles to the three axes and \(|\vec r|=5\sqrt3\). Find \(\vec r\).',
  scheme=[(r'Unit vector \(\dfrac1{\sqrt3}(\hat i+\hat j+\hat k)\)', 1), (r'\(\vec r=5\hat i+5\hat j+5\hat k\) (or \(-5\hat i-5\hat j-5\hat k\))', 1)],
  model=r'Equal direction cosines with \(3l^2=1\): \(l=\pm\dfrac1{\sqrt3}\). \(\vec r=\pm5\sqrt3\cdot\dfrac{\hat i+\hat j+\hat k}{\sqrt3}=\pm(5\hat i+5\hat j+5\hat k)\).')
q(25, 311, 'shortest-distance', 2, r'Do the lines \(\vec r=(\hat i+\hat j-\hat k)+\lambda(3\hat i-\hat j)\) and \(\vec r=(4\hat i-\hat k)+\mu(2\hat i+3\hat k)\) intersect?',
  scheme=[(r'\(\vec a_2-\vec a_1=3\hat i-\hat j\)', 0.5), (r'\(\vec b_1\times\vec b_2=-3\hat i-9\hat j+2\hat k\)', 1), (r'Dot product 0: they intersect', 0.5)],
  model=r'\(\vec b_1\times\vec b_2=\begin{vmatrix}\hat i&\hat j&\hat k\\3&-1&0\\2&0&3\end{vmatrix}=-3\hat i-9\hat j+2\hat k\). \((3\hat i-\hat j)\cdot(-3\hat i-9\hat j+2\hat k)=-9+9=0\). Not parallel and the shortest distance is 0, so they intersect.')

# Section C
q(26, 303, 'operations', 3, r'\(A=\begin{bmatrix}1\\4\\-2\end{bmatrix}\) and \(C=\begin{bmatrix}3&4&2\\12&16&8\\-6&-8&-4\end{bmatrix}\). Find \(B\) such that \(AB=C\).',
  scheme=[(r'\(B=[x\ \ y\ \ z]\)', 0.5), (r'\(AB=\begin{bmatrix}x&y&z\\4x&4y&4z\\-2x&-2y&-2z\end{bmatrix}=C\)', 2), (r'\(B=[3\ \ 4\ \ 2]\)', 0.5)],
  model=r'\(A\) is \(3\times1\) and \(C\) is \(3\times3\), so \(B\) is \(1\times3\), say \([x\ y\ z]\). The first row of \(AB\) is \([x\ y\ z]=[3\ 4\ 2]\), and the other rows (times 4 and \(-2\)) match. \(B=[3\ \ 4\ \ 2]\).')
q('27a', 305, 'inverse-trig-derivative', 3, r'Differentiate \(y=\sin^{-1}(3x-4x^3)\) for \(x\in\left[-\dfrac12,\dfrac12\right]\).',
  scheme=[(r'\(x=\sin t\Rightarrow y=\sin^{-1}(\sin3t)=3t\)', 2), (r'\(\dfrac{dy}{dx}=\dfrac3{\sqrt{1-x^2}}\)', 1)],
  model=r'With \(x=\sin t\), \(t\in\left[-\frac\pi6,\frac\pi6\right]\): \(3x-4x^3=\sin3t\) and \(3t\in\left[-\frac\pi2,\frac\pi2\right]\), so \(y=3t=3\sin^{-1}x\) and \(\dfrac{dy}{dx}=\dfrac3{\sqrt{1-x^2}}\).')
q('27b', 305, 'inverse-trig-derivative', 3, r'Differentiate \(y=\cos^{-1}\left(\dfrac{1-x^2}{1+x^2}\right)\) for \(x\in(0,1)\).',
  scheme=[(r'\(x=\tan t\Rightarrow y=\cos^{-1}(\cos2t)=2t\)', 2), (r'\(\dfrac{dy}{dx}=\dfrac2{1+x^2}\)', 1)],
  model=r'With \(x=\tan t\), \(t\in\left(0,\frac\pi4\right)\): \(\dfrac{1-x^2}{1+x^2}=\cos2t\) and \(2t\in\left(0,\frac\pi2\right)\), so \(y=2\tan^{-1}x\) and \(\dfrac{dy}{dx}=\dfrac2{1+x^2}\).')
q('28a', 301, 'relation-types', 3, r'A student pairs natural numbers satisfying \(2x+y=41\), \(x,y\in\mathbb N\). Find the domain and range of this relation. Is it reflexive, symmetric, transitive? Is it an equivalence relation?',
  scheme=[(r'Domain \(\{1,2,\dots,20\}\), range \(\{1,3,\dots,39\}\)', 1), (r'Not reflexive: \((1,1)\notin R\)', 0.5), (r'Not symmetric: \((1,39)\in R\), \((39,1)\notin R\)', 0.5), (r'Not transitive: \((11,19),(19,3)\in R\), \((11,3)\notin R\); not an equivalence', 1)],
  model=r'\(R=\{(1,39),(2,37),\dots,(20,1)\}\). Domain \(\{1,\dots,20\}\), range the odd numbers \(\{1,3,\dots,39\}\). Not reflexive (\(2+1\ne41\)); not symmetric (\((1,39)\in R\) but \(78+1\ne41\)); not transitive (\((11,19)\) and \((19,3)\) are in \(R\), \((11,3)\) is not). So not an equivalence relation.')
q('28b', 301, 'function-types', 3, r'Show that \(f:\mathbb N\to\mathbb N\), \(f(n)=n-1\) if \(n\) is even and \(n+1\) if \(n\) is odd, is a bijection.',
  scheme=[(r'One-one: same parity gives \(x=y\)', 0.5), (r'Mixed parity: \(x+1=y-1\) impossible (odd \(-\) even \(\ne-2\))', 1), (r'Onto: \(y\) odd \(\to x=y+1\); \(y\) even \(\to x=y-1\)', 1), (r'Bijective', 0.5)],
  model=r'One-one: if both are even or both odd, \(f(x)=f(y)\) gives \(x=y\). If \(x\) is odd and \(y\) even, \(f(x)=x+1\) is even and \(f(y)=y-1\) is odd, so they cannot be equal. Onto: an odd \(y\) comes from the even \(y+1\); an even \(y\) comes from the odd \(y-1\). So \(f\) is a bijection (it swaps 1 and 2, 3 and 4, and so on).')
q(29, 312, 'corner-point', 3, r'Draw the feasible region and find the minimum of \(Z=x+4y\) subject to \(2x+y\ge1000\), \(x+2y\ge800\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and shading', 1.5), (r'Corners \((800,0),(400,200),(0,1000)\) with \(Z\)', 1), (r'\(x+4y<800\) misses the region: min 800 at \((800,0)\)', 0.5)],
  model=r'The region is unbounded with corners \((0,1000)\): 4000; \((400,200)\): 1200; \((800,0)\): 800. The half-plane \(x+4y<800\) has no point in the region, so the minimum is 800 at \((800,0)\).')
q('30a', 311, 'line', 3, r'Find the distance of \(P(2,4,-1)\) from the line \(\dfrac{x+5}1=\dfrac{y+3}4=\dfrac{z-6}{-9}\).',
  scheme=[(r'\(\vec a_2-\vec a_1=7\hat i+7\hat j-7\hat k\)', 0.5), (r'\((\vec a_2-\vec a_1)\times\vec b=-35\hat i+56\hat j+21\hat k\)', 1.5), (r'\(d=\dfrac{49\sqrt2}{7\sqrt2}=7\)', 1)],
  model=r'The line passes through \((-5,-3,6)\) with \(\vec b=\hat i+4\hat j-9\hat k\), \(|\vec b|=7\sqrt2\). The vector to \(P\) is \(7\hat i+7\hat j-7\hat k\); its cross product with \(\vec b\) is \(-35\hat i+56\hat j+21\hat k\), of length \(49\sqrt2\). Distance \(=\dfrac{49\sqrt2}{7\sqrt2}=7\).')
q('30b', 311, 'line', 3, r'\(A\), \(B\), \(C\) have position vectors \(3\hat i-\hat j-2\hat k\), \(\hat i+2\hat j-\hat k\), \(\hat i+5\hat j+3\hat k\). Find the vector and Cartesian equations of the line through \(A\) parallel to \(BC\).',
  scheme=[(r'\(\overrightarrow{BC}=3\hat j+4\hat k\)', 1), (r'\(\vec r=3\hat i-\hat j-2\hat k+\mu(3\hat j+4\hat k)\)', 1), (r'\(\dfrac{x-3}0=\dfrac{y+1}3=\dfrac{z+2}4\)', 1)],
  model=r'\(\overrightarrow{BC}=0\hat i+3\hat j+4\hat k\). Line: \(\vec r=3\hat i-\hat j-2\hat k+\mu(3\hat j+4\hat k)\); Cartesian \(\dfrac{x-3}0=\dfrac{y+1}3=\dfrac{z+2}4\) (that is, \(x=3\) and \(\dfrac{y+1}3=\dfrac{z+2}4\)).')
q(31, 313, 'independent', 3, r'A person heads two independent selection committees. The probability of a wrong selection is 0.03 in committee I and 0.01 in committee II. Find the probability that the person decides correctly (i) in both committees; (ii) in only one committee.',
  scheme=[(r'(i) \(0.97\times0.99=0.9603\)', 1.5), (r'(ii) \(0.03\times0.99+0.97\times0.01=0.0394\)', 1.5)],
  model=r'(i) \(0.97\times0.99=0.9603\). (ii) Right in exactly one: \(0.03(0.99)+0.97(0.01)=0.0297+0.0097=0.0394\).')

# Section D
q('32a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{x^2+1}{(x-1)^2(x+3)}\,dx\).',
  scheme=[(r'\(\dfrac A{x-1}+\dfrac B{(x-1)^2}+\dfrac C{x+3}\); \(A=\dfrac38,B=\dfrac12,C=\dfrac58\)', 3), (r'\(\dfrac38\log|x-1|-\dfrac1{2(x-1)}+\dfrac58\log|x+3|+C\)', 2)],
  model=r'\(x^2+1=A(x-1)(x+3)+B(x+3)+C(x-1)^2\). \(x=1\): \(B=\dfrac12\). \(x=-3\): \(C=\dfrac{10}{16}=\dfrac58\). \(x^2\): \(A+C=1\Rightarrow A=\dfrac38\). Integral: \(\dfrac38\log|x-1|-\dfrac1{2(x-1)}+\dfrac58\log|x+3|+C\).')
q('32b', 307, 'properties', 5, r'Evaluate \(\displaystyle\int_0^{\pi/2}\frac{x}{\sin x+\cos x}\,dx\).',
  scheme=[(r'Using \(x\to\frac\pi2-x\): \(I=\displaystyle\int_0^{\pi/2}\frac{\frac\pi2-x}{\cos x+\sin x}dx\)', 1), (r'\(2I=\dfrac\pi2\displaystyle\int_0^{\pi/2}\frac{dx}{\sin x+\cos x}\)', 1), (r'\(=\dfrac\pi{2\sqrt2}\displaystyle\int_0^{\pi/2}\csc\left(x+\frac\pi4\right)dx\)', 1), (r'\(\dfrac\pi{2\sqrt2}\log\left|\csc\left(x+\frac\pi4\right)-\cot\left(x+\frac\pi4\right)\right|\) evaluated', 1), (r'\(I=\dfrac\pi{4\sqrt2}\log\dfrac{\sqrt2+1}{\sqrt2-1}\)', 1)],
  model=r'Adding \(I\) to its reflected form: \(2I=\dfrac\pi2\displaystyle\int_0^{\pi/2}\frac{dx}{\sin x+\cos x}\). Since \(\sin x+\cos x=\sqrt2\sin\left(x+\frac\pi4\right)\), \(\displaystyle\int_0^{\pi/2}\csc\left(x+\frac\pi4\right)dx=\log\frac{\tan(3\pi/8)}{\tan(\pi/8)}=\log\frac{\sqrt2+1}{\sqrt2-1}\). So \(I=\dfrac\pi{4\sqrt2}\log\dfrac{\sqrt2+1}{\sqrt2-1}=\dfrac\pi{2\sqrt2}\log(\sqrt2+1)\).')
q(33, 308, 'area-curve', 5, r'Sketch \(y=2+|x+1|\). Using integration, find the area bounded by this curve, \(x=-4\), \(x=3\) and \(y=0\).',
  scheme=[(r'Correct graph', 1), (r'Area \(=\displaystyle\int_{-4}^{-1}(1-x)dx+\int_{-1}^3(3+x)dx\)', 2), (r'Evaluating', 1), (r'\(\dfrac{21}2+16=\dfrac{53}2\)', 1)],
  model=r'For \(x<-1\), \(y=1-x\); for \(x\ge-1\), \(y=3+x\); the curve is above the \(x\)-axis. \(\displaystyle\int_{-4}^{-1}(1-x)dx=\frac{21}2\) and \(\displaystyle\int_{-1}^3(3+x)dx=16\). Area \(\dfrac{53}2\) sq units.')
q('34a', 309, 'homogeneous', 5, r'Solve \(x^2y\,dx-(x^3+y^3)\,dy=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{x^2y}{x^3+y^3}\); put \(y=vx\)', 1.5), (r'\(x\dfrac{dv}{dx}=-\dfrac{v^4}{1+v^3}\)', 1), (r'\(\displaystyle\int\left(\frac1{v^4}+\frac1v\right)dv=-\int\frac{dx}x\)', 1), (r'\(-\dfrac1{3v^3}+\log|v|=-\log|x|+C\)', 1), (r'\(-\dfrac{x^3}{3y^3}+\log|y|=C\)', 0.5)],
  model=r'With \(y=vx\): \(v+xv\'=\dfrac v{1+v^3}\), so \(xv\'=-\dfrac{v^4}{1+v^3}\) and \(\left(\dfrac1{v^4}+\dfrac1v\right)dv=-\dfrac{dx}x\). Integrating: \(-\dfrac1{3v^3}+\log|v|+\log|x|=C\), i.e. \(-\dfrac{x^3}{3y^3}+\log|y|=C\).'.replace("\\'", "'"))
q('34b', 309, 'linear', 5, r'Solve \((1+x^2)\dfrac{dy}{dx}+2xy-4x^2=0\), given \(y(0)=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}+\dfrac{2x}{1+x^2}y=\dfrac{4x^2}{1+x^2}\)', 1), (r'IF \(=1+x^2\)', 1), (r'\(y(1+x^2)=\displaystyle\int4x^2dx+C\)', 1), (r'\(y(1+x^2)=\dfrac{4x^3}3+C\)', 1), (r'\(C=0\)', 1)],
  model=r'IF \(=1+x^2\), and \(\dfrac{d}{dx}[y(1+x^2)]=4x^2\). So \(y(1+x^2)=\dfrac43x^3+C\); \(y(0)=0\) gives \(C=0\). Solution \(y=\dfrac{4x^3}{3(1+x^2)}\).')
q(35, 311, 'line', 5, r'A mirror\'s polished side lies along \(\dfrac x1=\dfrac{1-y}{-2}=\dfrac{2z-4}6\). Find the image of \(P(1,6,3)\) in it and the distance between \(P\) and its image.'.replace("\\'", "'"),
  scheme=[(r'Line \(\dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\)', 1), (r'Point \((\lambda,2\lambda+1,3\lambda+2)\)', 0.5), (r'Perpendicular: \(\lambda=1\)', 1.5), (r'Foot \((1,3,5)\), image \((1,0,7)\)', 1.5), (r'Distance \(2\sqrt{13}\)', 0.5)],
  model=r'Standard form: \(\dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\). For \(M(\lambda,2\lambda+1,3\lambda+2)\), \(\overrightarrow{PM}\cdot\langle1,2,3\rangle=(\lambda-1)+2(2\lambda-5)+3(3\lambda-1)=14\lambda-14=0\), so the foot is \((1,3,5)\). The image is \(2M-P=(1,0,7)\). Distance \(\sqrt{0+36+16}=2\sqrt{13}\).')

# Section E
q(36, 304, 'linear-system', 4, r'<b>Stationery.</b> Neha buys 4 pens, 3 notepads and 2 erasers for ₹60; Rani buys 2 pens, 4 notepads and 6 erasers for ₹90; Sam pays ₹70 for 6 pens, 2 notepads and 3 erasers.<br>(i) Write the equations in matrix form \(AX=B\). [1]<br>(ii) Find \(|A|\); is \(A^{-1}\) possible? [1]<br>(iii)(a) Find \(A^{-1}\) and write the formula for \(X\). [2]<br>OR (iii)(b) Find \(A^2-8I\). [2]',
  scheme=[(r'(i) \(\begin{bmatrix}4&3&2\\2&4&6\\6&2&3\end{bmatrix}\begin{bmatrix}x\\y\\z\end{bmatrix}=\begin{bmatrix}60\\90\\70\end{bmatrix}\)', 1), (r'(ii) \(|A|=50\ne0\)', 1), (r'(iii)(a) \(A^{-1}=\dfrac1{50}\begin{bmatrix}0&-5&10\\30&0&-20\\-20&10&10\end{bmatrix}\), \(X=A^{-1}B\) (or (b): \(\begin{bmatrix}26&28&32\\52&26&46\\46&32&25\end{bmatrix}\))', 2)],
  model=r'(ii) \(|A|=4(12-12)-3(6-36)+2(4-24)=50\ne0\), so \(A^{-1}\) exists. (iii)(a) \(A^{-1}=\dfrac1{50}\begin{bmatrix}0&-5&10\\30&0&-20\\-20&10&10\end{bmatrix}\) and \(X=A^{-1}B\) (giving ₹5, ₹8, ₹8). (iii)(b) \(A^2=\begin{bmatrix}34&28&32\\52&34&46\\46&32&33\end{bmatrix}\), so \(A^2-8I=\begin{bmatrix}26&28&32\\52&26&46\\46&32&25\end{bmatrix}\).')
q(37, 306, 'maxima-minima', 4, r'<b>Ladder.</b> A ladder of fixed length \(h\) leans on a wall; its top is at height \(x\) and its foot is \(y\) from the wall.<br>(i) Express \(y\) in terms of \(h\) and \(x\), and the area \(A\) of the right triangle in terms of \(h\) and \(x\). [1]<br>(ii) Find \(\dfrac{dA}{dx}\) and its critical point. [1]<br>(iii)(a) Show that \(A\) is maximum at the critical point. [2]<br>OR (iii)(b) A 5 m ladder\'s foot is pulled towards the wall at 2 m/s. How fast is the top rising when the foot is 3 m from the wall? [2]'.replace("\\'", "'"),
  scheme=[(r'(i) \(y=\sqrt{h^2-x^2}\), \(A=\dfrac12x\sqrt{h^2-x^2}\)', 1), (r'(ii) \(\dfrac{dA}{dx}=\dfrac{h^2-2x^2}{2\sqrt{h^2-x^2}}\), zero at \(x=\dfrac h{\sqrt2}\)', 1), (r"(iii)(a) \(A''<0\) at \(x=\dfrac h{\sqrt2}\): maximum (or (b): 1.5 m/s)", 2)],
  model=r"(i) \(y=\sqrt{h^2-x^2}\), \(A=\dfrac12x\sqrt{h^2-x^2}\). (ii) \(A'=\dfrac12\sqrt{h^2-x^2}-\dfrac{x^2}{2\sqrt{h^2-x^2}}=\dfrac{h^2-2x^2}{2\sqrt{h^2-x^2}}\), zero at \(x=\dfrac h{\sqrt2}\). (iii)(a) \(A'\) changes from positive to negative there (equivalently \(A''<0\)), so \(A\) is greatest. (iii)(b) \(x^2+y^2=25\); at \(y=3\), \(x=4\). \(2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt}=0\) with \(\dfrac{dy}{dt}=-2\): \(4\dfrac{dx}{dt}=6\), so the top rises at 1.5 m/s.")
q(38, 313, 'bayes', 4, r'<b>Smartphones.</b> A shop stocks phones from companies A, B, C (25%, 35%, 40% of stock), which are defective with probabilities 5%, 4% and 2%. A person buys a phone.<br>(i) Find the probability that it is defective. [2]<br>(ii) It is defective. Find the probability that company B made it. [2]',
  scheme=[(r'(i) \(0.25(0.05)+0.35(0.04)+0.40(0.02)\)', 1.5), (r'\(=0.0345\)', 0.5), (r'(ii) \(\dfrac{0.35\times0.04}{0.0345}\)', 1.5), (r'\(=\dfrac{28}{69}\)', 0.5)],
  model=r'(i) \(0.0125+0.014+0.008=0.0345\). (ii) \(P(B|D)=\dfrac{0.014}{0.0345}=\dfrac{140}{345}=\dfrac{28}{69}\).')
P.save()
