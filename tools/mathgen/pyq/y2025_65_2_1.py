from lib import Paper
P = Paper(2025, '65/2/1')
q = P.q

# Section A
q(1, 310, 'dot', 1, r'The projection vector of \(\vec a\) on \(\vec b\) is',
  [r'\(\left(\dfrac{\vec a\cdot\vec b}{|\vec b|^2}\right)\vec b\)', r'\(\dfrac{\vec a\cdot\vec b}{|\vec b|}\)', r'\(\dfrac{\vec a\cdot\vec b}{|\vec a|}\)', r'\(\left(\dfrac{\vec a\cdot\vec b}{|\vec a|^2}\right)\vec b\)'], 'A',
  model=r'The scalar projection is \(\dfrac{\vec a\cdot\vec b}{|\vec b|}\); times the unit vector \(\dfrac{\vec b}{|\vec b|}\) gives the projection vector \(\dfrac{\vec a\cdot\vec b}{|\vec b|^2}\vec b\).')
q(2, 306, 'increasing', 1, r'\(f(x)=x^2-4x+6\) is increasing on',
  [r'\((0,2)\)', r'\((-\infty,2]\)', r'\([1,2]\)', r'\([2,\infty)\)'], 'D',
  model=r"\(f'(x)=2x-4\ge0\) for \(x\ge2\).")
q(3, 307, 'properties', 1, r'If \(f(2a-x)=f(x)\), then \(\displaystyle\int_0^{2a}f(x)\,dx=\)',
  [r'\(\displaystyle\int_0^{2a}f\left(\frac x2\right)dx\)', r'\(\displaystyle\int_0^af(x)\,dx\)', r'\(2\displaystyle\int_a^0f(x)\,dx\)', r'\(2\displaystyle\int_0^af(x)\,dx\)'], 'D',
  model=r'\(\displaystyle\int_0^{2a}f=\int_0^af+\int_0^af(2a-x)dx\), and with \(f(2a-x)=f(x)\) this is \(2\displaystyle\int_0^af(x)dx\).')
q(4, 303, 'transpose', 1, r'\(A=\begin{bmatrix}1&12&4y\\6x&5&2x\\8x&4&6\end{bmatrix}\) is symmetric. Find \(2x+y\).', ['−8', '0', '6', '8'], 'D',
  model=r'\(6x=12\Rightarrow x=2\); \(4y=8x=16\Rightarrow y=4\); and \(2x=4\) checks. \(2x+y=8\).')
q(5, 302, 'domain-range', 1, r'If \(y=\sin^{-1}x\), \(-1\le x\le0\), the range of \(y\) is',
  [r'\(\left(-\dfrac\pi2,0\right)\)', r'\(\left[-\dfrac\pi2,0\right]\)', r'\(\left[-\dfrac\pi2,0\right)\)', r'\(\left(-\dfrac\pi2,0\right]\)'], 'B',
  model=r'\(\sin^{-1}\) is increasing, with \(\sin^{-1}(-1)=-\dfrac\pi2\) and \(\sin^{-1}0=0\): range \(\left[-\dfrac\pi2,0\right]\).')
q(6, 311, 'direction', 1, r'A line makes angles \(\dfrac{3\pi}4\) and \(\dfrac\pi3\) with the positive \(x\)- and \(y\)-axes, and \(\theta\) with the positive \(z\)-axis. Then \(\theta\) is',
  [r'\(-\dfrac\pi3\) only', r'\(\dfrac\pi3\) only', r'\(\dfrac\pi6\)', r'\(\dfrac\pi3\) or \(\dfrac{2\pi}3\)'], 'D',
  model=r'\(\cos^2\dfrac{3\pi}4+\cos^2\dfrac\pi3+\cos^2\theta=1\): \(\dfrac12+\dfrac14+\cos^2\theta=1\), so \(\cos\theta=\pm\dfrac12\) and \(\theta=\dfrac\pi3\) or \(\dfrac{2\pi}3\). (No option on the board paper was correct, and CBSE gave the mark for attempting; option D is corrected here.)')
q(7, 313, 'conditional', 1, r"\(P(E)>0\) and \(P(F)\ne1\). Then \(P(E'|F')=\)",
  [r"\(\dfrac{P(E')}{P(F')}\)", r"\(1-P(E'|F)\)", r'\(1-P(E|F)\)', r"\(\dfrac{1-P(E\cup F)}{P(F')}\)"], 'D',
  model=r"\(P(E'|F')=\dfrac{P(E'\cap F')}{P(F')}=\dfrac{P((E\cup F)')}{P(F')}=\dfrac{1-P(E\cup F)}{P(F')}\).")
q(8, 303, 'transpose', 1, 'Which matrix can be both symmetric and skew-symmetric?',
  ['unit matrix', 'diagonal matrix', 'null matrix', 'row matrix'], 'C',
  model=r"\(A'=A\) and \(A'=-A\) give \(A=-A\), so \(A=O\).")
q(9, 311, 'line', 1, r'The line parallel to \(3\hat i+\hat j+2\hat k\) through \((4,-3,7)\) is',
  [r'\(x=4t+3,\ y=-3t+1,\ z=7t+2\)', r'\(x=3t+4,\ y=t+3,\ z=2t+7\)', r'\(x=3t+4,\ y=t-3,\ z=2t+7\)', r'\(x=3t+4,\ y=-t+3,\ z=2t+7\)'], 'C',
  model=r'\((x,y,z)=(4,-3,7)+t(3,1,2)\).')
q(10, 303, 'operations', 1, r'Four friends simplify \(4AB+3(AB+BA)-4BA\) for \(2\times2\) matrices \(A,B\) (with \(A\ne B\ne I\), \(A^{-1}\ne B\)). Abhay: \(6AB\); Bina: \(7AB-BA\); Chhaya: \(8AB\); Devesh: \(7BA-AB\). Who is right?',
  ['Abhay', 'Bina', 'Chhaya', 'Devesh'], 'B',
  model=r'\(4AB+3AB+3BA-4BA=7AB-BA\). \(AB\) and \(BA\) cannot be combined, since in general \(AB\ne BA\).')
q(11, 306, 'rate', 1, r'A cylindrical tank of radius 10 cm is filled with sugar at \(100\pi\) cm³/s. How fast is the height of sugar rising?',
  ['0.1 cm/s', '0.5 cm/s', '1 cm/s', '1.1 cm/s'], 'C',
  model=r'\(V=\pi r^2h=100\pi h\), so \(\dfrac{dV}{dt}=100\pi\dfrac{dh}{dt}=100\pi\) and \(\dfrac{dh}{dt}=1\) cm/s.')
q(12, 310, 'dot', 1, r'\(\vec p\), \(\vec q\) are unit vectors at angle \(\alpha\). For which \(\alpha\) is \(\vec p+\vec q\) a unit vector?',
  [r'\(\dfrac\pi4\)', r'\(\dfrac\pi3\)', r'\(\dfrac\pi2\)', r'\(\dfrac{2\pi}3\)'], 'D',
  model=r'\(|\vec p+\vec q|^2=1+1+2\cos\alpha=1\) gives \(\cos\alpha=-\dfrac12\), \(\alpha=\dfrac{2\pi}3\).')
q(13, 311, 'line', 1, r'The line \(x=1+5\mu\), \(y=-5+\mu\), \(z=-6-3\mu\) passes through',
  [r'\((1,-5,6)\)', r'\((1,5,6)\)', r'\((1,-5,-6)\)', r'\((-1,-5,6)\)'], 'C',
  model=r'At \(\mu=0\) the point is \((1,-5,-6)\).')
q(14, 305, 'continuity', 1, r'\(A\) is the set of continuous functions and \(B\) the set of differentiable functions. Which Venn diagram is right?',
  [r'\(A\) drawn inside \(B\)', r'\(B\) drawn inside \(A\)', r'\(A\) and \(B\) overlapping, neither inside the other', r'\(A\) and \(B\) disjoint'], 'B',
  model=r'Every differentiable function is continuous, but not conversely (e.g. \(|x|\)). So \(B\subset A\).')
q(15, 308, 'area-curve', 1, r'The region between \(y=x^2\) (\(0\le x\le2\)) and the \(y\)-axis, from \(y=0\) to \(y=4\), is shaded. Its area is',
  [r'\(\displaystyle\int_0^2x^2\,dx\)', r'\(\displaystyle\int_0^2\sqrt y\,dy\)', r'\(\displaystyle\int_0^4x^2\,dx\)', r'\(\displaystyle\int_0^4\sqrt y\,dy\)'], 'D',
  model=r'Slice horizontally: at height \(y\) the strip runs from the \(y\)-axis to \(x=\sqrt y\), for \(0\le y\le4\). Area \(=\displaystyle\int_0^4\sqrt y\,dy=\dfrac{16}3\).')
q(16, 312, 'corner-point', 1, r'A factory makes products X and Y; profit is \(Z=5x+7y\), where \(x,y\) are the units sold. Which is correct?',
  ['it maximises the difference of the profits from X and Y', 'it measures the total production of X and Y', 'it maximises the combined profit from selling X and Y', 'it ensures more of X is produced than Y'], 'C',
  model=r'\(5x\) is the profit from X and \(7y\) from Y, so \(Z\) is the combined profit.')
q(17, 303, 'operations', 1, r'\(A\), \(B\) are square matrices of order \(m\) with \(A^2-B^2=(A-B)(A+B)\). Which is always true?',
  [r'\(A=B\)', r'\(AB=BA\)', r'\(A=O\) or \(B=O\)', r'\(A=I\) or \(B=I\)'], 'B',
  model=r'\((A-B)(A+B)=A^2+AB-BA-B^2\). Equal to \(A^2-B^2\) exactly when \(AB=BA\).')
q(18, 309, 'order-degree', 1, r'\(p\) and \(q\) are the order and degree of \(\dfrac{d}{dx}\left(\dfrac{dy}{dx}\right)^3=0\). Find \(p-q\).', ['0', '1', '2', '3'], 'B',
  model=r"\(\dfrac{d}{dx}(y')^3=3(y')^2y''=0\): order 2, degree 1 (the highest derivative \(y''\) has power 1). \(p-q=1\).")
q(19, 303, 'operations', 1, r'Assertion (A): \(A=\operatorname{diag}[3\ \ 5\ \ 2]\) is a scalar matrix of order \(3\times3\).<br>Reason (R): A diagonal matrix whose diagonal elements are all equal is a scalar matrix.',
  ans='D', ar=True,
  model=r'(R) is the definition of a scalar matrix, so it is true. (A) is false: the diagonal entries 3, 5, 2 are not equal.')
q(20, 312, 'corner-point', 1, r'Assertion (A): Every point of the feasible region of a linear programming problem is an optimal solution.<br>Reason (R): If an optimal value exists, it is attained at a corner point of the feasible region (possibly at more than one).',
  ans='D', ar=True,
  model=r'(A) is false: in general only some points (a corner, or an edge between two optimal corners) are optimal. (R) is the corner point theorem, which is true.')

# Section B
q('21a', 310, 'basics', 2, r'A vector \(\vec a\) makes equal angles with all three axes and has magnitude \(5\sqrt3\). Find \(\vec a\).',
  scheme=[(r'\(3\cos^2\alpha=1\Rightarrow\cos\alpha=\dfrac1{\sqrt3}\)', 1), (r'Unit vector \(\dfrac1{\sqrt3}(\hat i+\hat j+\hat k)\)', 0.5), (r'\(\vec a=5(\hat i+\hat j+\hat k)\)', 0.5)],
  model=r'Equal angles: \(l=m=n\) with \(3l^2=1\), so \(l=\pm\dfrac1{\sqrt3}\). Then \(\vec a=5\sqrt3\cdot\dfrac1{\sqrt3}(\hat i+\hat j+\hat k)=5\hat i+5\hat j+5\hat k\) (or its negative, which also makes equal angles).')
q('21b', 310, 'basics', 2, r'\(\vec\alpha\) and \(\vec\beta\) are the position vectors of \(P\) and \(Q\). Find the position vector of \(R\) on \(QP\) produced such that \(QR=\dfrac32QP\).',
  scheme=[(r'\(R\) lies beyond \(P\): it divides \(PQ\) externally in the ratio \(1:3\)', 1), (r'\(\vec r=\dfrac{3\vec\alpha-\vec\beta}2\)', 1)],
  model=r'\(\overrightarrow{QR}=\dfrac32\overrightarrow{QP}\), so \(\vec r=\vec\beta+\dfrac32(\vec\alpha-\vec\beta)=\dfrac{3\vec\alpha-\vec\beta}2\).')
q(22, 307, 'definite', 2, r'Evaluate \(\displaystyle\int_0^{\pi/4}\sqrt{1+\sin2x}\,dx\).',
  scheme=[(r'\(\sqrt{(\sin x+\cos x)^2}=\sin x+\cos x\)', 1), (r'\(\left[-\cos x+\sin x\right]_0^{\pi/4}=1\)', 1)],
  model=r'\(1+\sin2x=(\sin x+\cos x)^2\), and \(\sin x+\cos x>0\) on \(\left[0,\frac\pi4\right]\). \(\left[\sin x-\cos x\right]_0^{\pi/4}=0-(-1)=1\).')
q(23, 306, 'increasing', 2, r'Find the values of \(a\) for which \(f(x)=\sin x-ax+b\) is increasing on \(\mathbb R\).',
  scheme=[(r"\(f'(x)=\cos x-a\ge0\Rightarrow\cos x\ge a\) for all \(x\)", 1), (r'\(a\le-1\)', 1)],
  model=r"\(f'(x)=\cos x-a\) must be \(\ge0\) for every \(x\). The smallest value of \(\cos x\) is \(-1\), so \(a\le-1\) (\(a\in(-\infty,-1]\)).")
q(24, 310, 'basics', 2, r'\(\vec a\) and \(\vec b\) are non-collinear. Find \(x\) such that \(\vec\alpha=(x-2)\vec a+\vec b\) and \(\vec\beta=(3+2x)\vec a-2\vec b\) are collinear.',
  scheme=[(r'\(\dfrac{x-2}{3+2x}=\dfrac1{-2}\)', 1.5), (r'\(x=\dfrac14\)', 0.5)],
  model=r'Collinear means the coefficients are proportional: \(\dfrac{x-2}{3+2x}=\dfrac{1}{-2}\), so \(-2x+4=3+2x\) and \(x=\dfrac14\).')
q('25a', 305, 'implicit', 2, r'If \(x=e^{x/y}\), prove that \(\dfrac{dy}{dx}=\dfrac{x-y}{x\log x}\).',
  scheme=[(r'\(y\log x=x\)', 0.5), (r"\(\dfrac yx+\log x\,y'=1\)", 1), (r"\(y'=\dfrac{x-y}{x\log x}\)", 0.5)],
  model=r"Take logs: \(\log x=\dfrac xy\), i.e. \(y\log x=x\). Differentiate: \(y'\log x+\dfrac yx=1\), so \(\dfrac{dy}{dx}=\dfrac{1-y/x}{\log x}=\dfrac{x-y}{x\log x}\).")
q('25b', 305, 'continuity', 2, r'\(f(x)=\begin{cases}2x-3,&-3\le x\le-2\\x+1,&-2<x\le0\end{cases}\). Check whether \(f\) is differentiable at \(x=-2\).',
  scheme=[(r'LHD \(=2\)', 1), (r'RHD \(=\lim\dfrac{6+h}h\) does not exist: not differentiable', 1)],
  model=r'\(f(-2)=-7\). From the right, \(f\to-1\ne-7\), so \(f\) is not even continuous at \(-2\); the right derivative \(\lim_{h\to0}\dfrac{(-1+h)-(-7)}h=\lim\dfrac{6+h}h\) does not exist. So \(f\) is not differentiable at \(x=-2\).')

# Section C
q('26a', 309, 'separable', 3, r'Solve \(2(y+3)-xy\dfrac{dy}{dx}=0\), given \(y(1)=-2\).',
  scheme=[(r'\(\dfrac y{y+3}dy=\dfrac2xdx\)', 1), (r'\(y-3\log|y+3|=2\log|x|+C\)', 1.5), (r'\(C=-2\)', 0.5)],
  model=r'Separate: \(\dfrac{y}{y+3}dy=\dfrac2xdx\), and \(\dfrac y{y+3}=1-\dfrac3{y+3}\). So \(y-3\log|y+3|=2\log|x|+C\). At \(x=1,y=-2\): \(-2-0=0+C\). Solution: \(y-3\log|y+3|=2\log|x|-2\).')
q('26b', 309, 'linear', 3, r'Solve \((1+x^2)\dfrac{dy}{dx}+2xy=4x^2\).',
  scheme=[(r'\(\dfrac{dy}{dx}+\dfrac{2x}{1+x^2}y=\dfrac{4x^2}{1+x^2}\); IF \(=1+x^2\)', 1), (r'\(y(1+x^2)=\displaystyle\int4x^2dx\)', 1), (r'\(y(1+x^2)=\dfrac43x^3+C\)', 1)],
  model=r'IF \(=e^{\int\frac{2x}{1+x^2}dx}=1+x^2\). The left side is already \(\dfrac{d}{dx}\left[y(1+x^2)\right]\), so \(y(1+x^2)=\dfrac43x^3+C\), i.e. \(y=\dfrac{4x^3}{3(1+x^2)}+\dfrac C{1+x^2}\).')
q(27, 301, 'relation-types', 3, r'On \(\mathbb N\), \(mRn\) if and only if \(m\) is a multiple of \(n\). Is \(R\) reflexive, symmetric, transitive?',
  scheme=[(r'Reflexive: \(x\) is a multiple of itself', 1), (r'Not symmetric: \(8R2\) but not \(2R8\)', 1), (r'Transitive: \(x=my,\ y=nz\Rightarrow x=(mn)z\)', 1)],
  model=r'Reflexive: \(x=1\cdot x\). Not symmetric: 8 is a multiple of 2, but 2 is not a multiple of 8. Transitive: if \(x=my\) and \(y=nz\), then \(x=(mn)z\).')
q(28, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=x-5y\) subject to \(x-y\ge0\), \(-x+2y\ge2\), \(x\ge3\), \(y\le4\), \(y\ge0\).',
  scheme=[(r'Correct graph and shading', 1.5), (r'Corners \((3,2.5),(3,3),(4,4),(6,4)\) with \(Z\)', 1), (r'Min \(-16\) at \((4,4)\)', 0.5)],
  model=r'The region is bounded, with corners \(A(3,2.5)\): \(-9.5\); \(B(3,3)\): \(-12\); \(C(4,4)\): \(-16\); \(D(6,4)\): \(-14\). Minimum \(Z=-16\) at \(x=4,\ y=4\).')
q('29a', 305, 'second-derivative', 3, r'If \(y=\log\left(\sqrt x+\dfrac1{\sqrt x}\right)^2\), show that \(x(x+1)^2y_2+(x+1)^2y_1=2\).',
  scheme=[(r'\(y=2\log(x+1)-\log x\), \((x+1)y_1=1-\dfrac1x\)', 1), (r'\((x+1)y_2+y_1=\dfrac1{x^2}\)', 1), (r'Multiply by \(x(x+1)\) and use \(\dfrac1x=1-(x+1)y_1\)', 1)],
  model=r'\(\left(\sqrt x+\frac1{\sqrt x}\right)^2=\dfrac{(x+1)^2}x\), so \(y=2\log(x+1)-\log x\) and \(y_1=\dfrac{x-1}{x(x+1)}\), i.e. \((x+1)y_1=1-\dfrac1x\). Differentiating: \((x+1)y_2+y_1=\dfrac1{x^2}\). Multiply by \(x(x+1)\): \(x(x+1)^2y_2+x(x+1)y_1=1+\dfrac1x=2-(x+1)y_1\). So \(x(x+1)^2y_2+(x+1)^2y_1=2\).')
q('29b', 305, 'implicit', 3, r'If \(x\sqrt{1+y}+y\sqrt{1+x}=0\), \(-1<x<1\), \(x\ne y\), prove that \(\dfrac{dy}{dx}=-\dfrac1{(1+x)^2}\).',
  scheme=[(r'\(x^2(1+y)=y^2(1+x)\)', 0.5), (r'\((x-y)(x+y+xy)=0\)', 1), (r'\(x\ne y\Rightarrow y=-\dfrac x{1+x}\)', 0.5), (r'\(\dfrac{dy}{dx}=-\dfrac1{(1+x)^2}\)', 1)],
  model=r'Move one term across and square: \(x^2(1+y)=y^2(1+x)\), i.e. \((x-y)(x+y)+xy(x-y)=0\), so \((x-y)(x+y+xy)=0\). As \(x\ne y\), \(y(1+x)=-x\), \(y=-\dfrac x{1+x}\). Then \(\dfrac{dy}{dx}=-\dfrac{(1+x)-x}{(1+x)^2}=-\dfrac1{(1+x)^2}\).')
q('30a', 313, 'random-variable', 3, r'A biased die has \(P(2)=\dfrac3{10}\), with the other numbers equally likely. It is thrown twice. Find the mean of the number of times 2 appears.',
  scheme=[(r'\(X=0,1,2\)', 1), (r'\(P(X)=\dfrac{49}{100},\dfrac{42}{100},\dfrac9{100}\)', 1.5), (r'Mean \(=0.6\)', 0.5)],
  model=r'\(P(2)=0.3\), \(P(\text{not }2)=0.7\). \(P(X=0)=0.49\), \(P(X=1)=2(0.3)(0.7)=0.42\), \(P(X=2)=0.09\). Mean \(=0(0.49)+1(0.42)+2(0.09)=0.6\).')
q('30b', 313, 'independent', 3, r'Two dice are thrown. \(A=\{(x,y):x+y=9\}\), \(B=\{(x,y):x\ne3\}\). Are \(A\) and \(B\) independent? Mutually exclusive?',
  scheme=[(r'\(P(A)=\dfrac4{36}=\dfrac19,\ P(B)=\dfrac56\)', 1), (r'\(P(A\cap B)=\dfrac3{36}=\dfrac1{12}\)', 0.5), (r'\(P(A)P(B)=\dfrac5{54}\ne\dfrac1{12}\): not independent', 1), (r'\(A\cap B\ne\emptyset\): not mutually exclusive', 0.5)],
  model=r'\(A=\{(3,6),(4,5),(5,4),(6,3)\}\), \(P(A)=\dfrac19\). \(P(B)=\dfrac{30}{36}=\dfrac56\). \(A\cap B\) drops \((3,6)\): \(P(A\cap B)=\dfrac3{36}=\dfrac1{12}\). \(\dfrac19\cdot\dfrac56=\dfrac5{54}\ne\dfrac1{12}\): not independent. \(A\cap B\) is not empty: not mutually exclusive.')
q(31, 307, 'special', 3, r'Find \(\displaystyle\int\frac1x\sqrt{\frac{x+a}{x-a}}\,dx\) (\(x>a>0\)).',
  scheme=[(r'\(\displaystyle\int\frac{x+a}{x\sqrt{x^2-a^2}}dx=\int\frac{dx}{\sqrt{x^2-a^2}}+a\int\frac{dx}{x\sqrt{x^2-a^2}}\)', 1), (r'\(\log\left|x+\sqrt{x^2-a^2}\right|+\sec^{-1}\dfrac xa+C\)', 2)],
  model=r'Multiply top and bottom by \(\sqrt{x+a}\): the integrand is \(\dfrac{x+a}{x\sqrt{x^2-a^2}}\). Split: \(\displaystyle\int\frac{dx}{\sqrt{x^2-a^2}}=\log|x+\sqrt{x^2-a^2}|\) and \(a\displaystyle\int\frac{dx}{x\sqrt{x^2-a^2}}=\sec^{-1}\frac xa\). Answer: \(\log\left|x+\sqrt{x^2-a^2}\right|+\sec^{-1}\dfrac xa+C\).')

# Section D
q(32, 308, 'area-curve', 5, r'Using integration, find the area bounded by \(y=5x+2\), the \(x\)-axis and the ordinates \(x=-2\) and \(x=2\).',
  scheme=[(r'Correct sketch and shading', 2), (r'\(\left|\displaystyle\int_{-2}^{-2/5}(5x+2)dx\right|+\int_{-2/5}^2(5x+2)dx\)', 1), (r'\(\left[\dfrac{(5x+2)^2}{10}\right]\) evaluated', 1), (r'\(\dfrac{64}{10}+\dfrac{144}{10}=\dfrac{104}5\)', 1)],
  model=r'The line crosses the \(x\)-axis at \(x=-\dfrac25\). Below it: \(\left|\displaystyle\int_{-2}^{-2/5}(5x+2)dx\right|=\dfrac{64}{10}\); above: \(\displaystyle\int_{-2/5}^2(5x+2)dx=\dfrac{144}{10}\). Total \(\dfrac{208}{10}=\dfrac{104}5\) sq units.')
q(33, 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{x^2+x+1}{(x+2)(x^2+1)}\,dx\).',
  scheme=[(r'\(\dfrac A{x+2}+\dfrac{Bx+C}{x^2+1}\)', 2), (r'\(A=\dfrac35,\ B=\dfrac25,\ C=\dfrac15\)', 1.5), (r'\(\dfrac35\log|x+2|+\dfrac15\log(x^2+1)+\dfrac15\tan^{-1}x+C\)', 1.5)],
  model=r'\(x^2+x+1=A(x^2+1)+(Bx+C)(x+2)\). \(x=-2\): \(5A=3\). \(x^2\): \(A+B=1\Rightarrow B=\dfrac25\). Constant: \(A+2C=1\Rightarrow C=\dfrac15\). Integrate: \(\dfrac35\log|x+2|+\dfrac15\log(x^2+1)+\dfrac15\tan^{-1}x+C\).')
q('34a', 311, 'shortest-distance', 5, r'Find the shortest distance between \(\dfrac{x+1}2=\dfrac{y-1}1=\dfrac{z-9}{-3}\) and \(\dfrac{x-3}2=\dfrac{y+15}{-7}=\dfrac{z-9}5\).',
  scheme=[(r'\(\vec a_1=-\hat i+\hat j+9\hat k,\ \vec a_2=3\hat i-15\hat j+9\hat k\), \(\vec b_1,\vec b_2\)', 1), (r'\(\vec a_2-\vec a_1=4\hat i-16\hat j\)', 1), (r'\(\vec b_1\times\vec b_2=-16\hat i-16\hat j-16\hat k\)', 2), (r'S.D. \(=\dfrac{192}{16\sqrt3}=4\sqrt3\)', 1)],
  model=r'\(\vec b_1\times\vec b_2=\begin{vmatrix}\hat i&\hat j&\hat k\\2&1&-3\\2&-7&5\end{vmatrix}=-16\hat i-16\hat j-16\hat k\), magnitude \(16\sqrt3\). \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=-64+256=192\). Shortest distance \(=\dfrac{192}{16\sqrt3}=4\sqrt3\).')
q('34b', 311, 'line', 5, r'Find the image \(A\'\) of \(A(2,1,2)\) in the line \(\vec r=4\hat i+2\hat j+2\hat k+\lambda(\hat i-\hat j-\hat k)\). Also find the equation of line \(AA\'\) and the foot of the perpendicular from \(A\).'.replace("\\'", "'"),
  scheme=[(r'Foot \(P(\lambda+4,-\lambda+2,-\lambda+2)\)', 0.5), (r'\(\overrightarrow{AP}\perp\) line: \(3\lambda+1=0\), \(\lambda=-\dfrac13\)', 1.5), (r'\(P\left(\dfrac{11}3,\dfrac73,\dfrac73\right)\)', 0.5), (r"\(A'\left(\dfrac{16}3,\dfrac{11}3,\dfrac83\right)\)", 1.5), (r"\(AA'\): \(\dfrac{x-2}5=\dfrac{y-1}4=\dfrac{z-2}1\)", 1)],
  model=r"\(\overrightarrow{AP}=\langle\lambda+2,\,1-\lambda,\,-\lambda\rangle\) must be perpendicular to \(\langle1,-1,-1\rangle\): \(3\lambda+1=0\), \(\lambda=-\dfrac13\), foot \(P\left(\dfrac{11}3,\dfrac73,\dfrac73\right)\). \(P\) is the midpoint of \(AA'\): \(A'=\left(\dfrac{16}3,\dfrac{11}3,\dfrac83\right)\). \(\overrightarrow{AA'}=\dfrac13\langle10,8,2\rangle\), so \(AA'\): \(\dfrac{x-2}5=\dfrac{y-1}4=\dfrac{z-2}1\).")
q('35a', 304, 'linear-system', 5, r'\(A=\begin{bmatrix}-4&4&4\\-7&1&3\\5&-3&-1\end{bmatrix}\), \(B=\begin{bmatrix}1&-1&1\\1&-2&-2\\2&1&3\end{bmatrix}\). Find \(AB\), and hence solve \(x-y+z=4\), \(x-2y-2z=9\), \(2x+y+3z=1\).',
  scheme=[(r'\(AB=8I\)', 2), (r'System is \(BX=C\)', 0.5), (r'\(B^{-1}=\dfrac18A\)', 1), (r'\(x=3,\ y=-2,\ z=-1\)', 1.5)],
  model=r'\(AB=\begin{bmatrix}8&0&0\\0&8&0\\0&0&8\end{bmatrix}=8I\), so \(B^{-1}=\dfrac18A\). The system is \(BX=C\) with \(C=\begin{bmatrix}4\\9\\1\end{bmatrix}\): \(X=\dfrac18AC=\dfrac18\begin{bmatrix}24\\-16\\-8\end{bmatrix}\), so \(x=3,\ y=-2,\ z=-1\).')
q('35b', 304, 'linear-system', 5, r'\(A=\begin{bmatrix}1&2&0\\-2&-1&-2\\0&-1&1\end{bmatrix}\). Find \(A^{-1}\), and hence solve \(x-2y=10\), \(2x-y-z=8\), \(-2y+z=7\).',
  scheme=[(r'\(|A|=1\ne0\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}-3&-2&-4\\2&1&2\\2&1&3\end{bmatrix}=A^{-1}\)', 1.5), (r"System is \(A'X=B\): \(X=(A^{-1})'B\)", 1), (r'\(x=0,\ y=-5,\ z=-3\)', 1.5)],
  model=r"\(|A|=1(-1-2)-2(-2)=1\), and \(A^{-1}=\operatorname{adj}A=\begin{bmatrix}-3&-2&-4\\2&1&2\\2&1&3\end{bmatrix}\). The coefficient matrix of the system is \(A'\), so \(X=(A')^{-1}B=(A^{-1})'B=\begin{bmatrix}-3&2&2\\-2&1&1\\-4&2&3\end{bmatrix}\begin{bmatrix}10\\8\\7\end{bmatrix}=\begin{bmatrix}0\\-5\\-3\end{bmatrix}\).")

# Section E
q(36, 301, 'function-types', 4, r'<b>Debate judges.</b> Speakers \(S=\{S_1,S_2,S_3,S_4\}\) are judged by judges \(J=\{J_1,J_2,J_3\}\); each speaker gets one judge. \(R=\{(x,y):\) speaker \(x\) is judged by judge \(y\}\).<br>(i) How many relations are there from \(S\) to \(J\)? [1]<br>(ii) \(f=\{(S_1,J_1),(S_2,J_2),(S_3,J_2),(S_4,J_3)\}\). Is it bijective? [1]<br>(iii)(a) How many one-one functions are there from \(S\) to \(J\)? [2]<br>OR (iii)(b) \(R_1=\{(S_1,S_2),(S_2,S_1)\}\) on \(S\). Write the fewest ordered pairs to add so that \(R_1\) is reflexive but not symmetric. [2]',
  scheme=[(r'(i) \(2^{12}\)', 1), (r'(ii) \(S_2,S_3\) share \(J_2\): not one-one, so not bijective', 1), (r'(iii)(a) 0 since \(n(S)>n(J)\) (or (b): see model)', 2)],
  model=r'(i) \(|S\times J|=12\), so \(2^{12}\) relations. (ii) \(S_2\) and \(S_3\) both map to \(J_2\): not one-one, hence not bijective. (iii)(a) A one-one map from 4 speakers to 3 judges is impossible: 0. (iii)(b) Reflexive needs \((S_1,S_1),(S_2,S_2),(S_3,S_3),(S_4,S_4)\). With these four added, \(R_1\) is still symmetric, so it also needs one pair without its reverse, e.g. \((S_1,S_3)\). (The board key listed only the four diagonal pairs, which leaves \(R_1\) symmetric.)')
q(37, 313, 'bayes', 4, r'<b>Electric cars.</b> Amber, Bonzi and Comet make cars running on petrol or battery. Their market shares are 60%, 30% and 10%; of their cars, 20%, 10% and 5% are electric.<br>(i)(a) Find the probability that a randomly chosen car is electric. [2]<br>OR (i)(b) Find the probability that a randomly chosen car is a petrol car. [2]<br>(ii) A random car is electric. Find the probability that Comet made it. [1]<br>(iii) A random car is electric. Find the probability that Amber or Bonzi made it. [1]',
  scheme=[(r'(i)(a) \(0.6(0.2)+0.3(0.1)+0.1(0.05)=\dfrac{31}{200}\) (or (b): \(\dfrac{169}{200}\))', 2), (r'(ii) \(\dfrac{0.005}{0.155}=\dfrac1{31}\)', 1), (r'(iii) \(1-\dfrac1{31}=\dfrac{30}{31}\)', 1)],
  model=r'(i)(a) \(P(E)=0.12+0.03+0.005=0.155=\dfrac{31}{200}\). (i)(b) \(1-\dfrac{31}{200}=\dfrac{169}{200}\). (ii) \(P(C|E)=\dfrac{0.1\times0.05}{0.155}=\dfrac1{31}\). (iii) \(1-\dfrac1{31}=\dfrac{30}{31}\).')
q(38, 306, 'increasing', 4, r'<b>Street lights.</b> The light intensity \(x\) m from the start of a street is \(f(x)=e^x\sin x\).<br>(i) Find the intervals on which \(f\) is increasing or decreasing, \(x\in[0,\pi]\). [2]<br>(ii) Check whether each critical point in \([0,\pi]\) is a local maximum, local minimum or point of inflexion. [2]',
  scheme=[(r"\(f'(x)=e^x(\cos x+\sin x)=0\Rightarrow x=\dfrac{3\pi}4\)", 1), (r'(i) increasing on \(\left[0,\dfrac{3\pi}4\right]\), decreasing on \(\left[\dfrac{3\pi}4,\pi\right]\)', 1), (r"(ii) \(f''(x)=2e^x\cos x\), \(f''\left(\dfrac{3\pi}4\right)<0\)", 1.5), (r'Local maximum at \(\dfrac{3\pi}4\)', 0.5)],
  model=r"\(f'(x)=e^x(\sin x+\cos x)\), zero in \((0,\pi)\) only at \(x=\dfrac{3\pi}4\). It is positive before and negative after: increasing on \(\left[0,\dfrac{3\pi}4\right]\), decreasing on \(\left[\dfrac{3\pi}4,\pi\right]\). \(f''(x)=2e^x\cos x\), negative at \(\dfrac{3\pi}4\): a local maximum.")
P.save()
