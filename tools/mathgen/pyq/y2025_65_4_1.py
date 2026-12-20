from lib import Paper
P = Paper(2025, '65/4/1')
q = P.q

# Section A
q(1, 302, 'principal-value', 1, r'The principal value of \(\sin^{-1}\left(\sin\left(-\dfrac{10\pi}3\right)\right)\) is',
  [r'\(-\dfrac{2\pi}3\)', r'\(-\dfrac\pi3\)', r'\(\dfrac\pi3\)', r'\(\dfrac{2\pi}3\)'], 'C',
  model=r'\(-\dfrac{10\pi}3=-4\pi+\dfrac{2\pi}3\), so \(\sin\left(-\dfrac{10\pi}3\right)=\sin\dfrac{2\pi}3=\dfrac{\sqrt3}2\), and \(\sin^{-1}\dfrac{\sqrt3}2=\dfrac\pi3\).')
q(2, 303, 'operations', 1, r'Square matrices \(A\), \(B\) of the same order have \(AB=A\) and \(BA=B\). Then \(A^2+B^2=\)',
  [r'\(A+B\)', r'\(BA\)', r'\(2(A+B)\)', r'\(2BA\)'], 'A',
  model=r'\(A^2=(AB)A=A(BA)=AB=A\) and \(B^2=(BA)B=B(AB)=BA=B\). So \(A^2+B^2=A+B\).')
q(3, 301, 'function-types', 1, r'For real \(x\), \(f(x)=x^3+5x+1\). Then',
  [r'\(f\) is one-one but not onto \(\mathbb R\)', r'\(f\) is onto \(\mathbb R\) but not one-one', r'\(f\) is one-one and onto \(\mathbb R\)', r'\(f\) is neither one-one nor onto \(\mathbb R\)'], 'C',
  model=r"\(f'(x)=3x^2+5>0\), so \(f\) is strictly increasing (one-one). As a cubic it goes from \(-\infty\) to \(\infty\) continuously, so it takes every real value (onto).")
q(4, 305, 'second-derivative', 1, r'If \(y=\sin^{-1}x\), then \((1-x^2)\dfrac{d^2y}{dx^2}=\)',
  [r'\(x\dfrac{dy}{dx}\)', r'\(-x\dfrac{dy}{dx}\)', r'\(x^2\dfrac{dy}{dx}\)', r'\(-x^2\dfrac{dy}{dx}\)'], 'A',
  model=r"\(y'=\dfrac1{\sqrt{1-x^2}}\), \(y''=\dfrac{x}{(1-x^2)^{3/2}}\). So \((1-x^2)y''=\dfrac x{\sqrt{1-x^2}}=xy'\).")
q(5, 306, 'increasing', 1, r'For which \(\lambda\) is \(f(x)=\sin x-\cos x-\lambda x+C\) decreasing for all real \(x\)?',
  [r'\(1<\lambda<\sqrt2\)', r'\(\lambda\ge1\)', r'\(\lambda\ge\sqrt2\)', r'\(\lambda<1\)'], 'C',
  model=r"\(f'(x)=\cos x+\sin x-\lambda\le0\) for all \(x\). The largest value of \(\cos x+\sin x\) is \(\sqrt2\), so \(\lambda\ge\sqrt2\).")
q(6, 311, 'line', 1, r'\(P\) lies on the segment joining \((3,6,-1)\) and \((6,2,-2)\), and its \(y\)-coordinate is 4. Its \(z\)-coordinate is',
  [r'\(-\dfrac32\)', '0', '1', r'\(\dfrac32\)'], 'A',
  model=r'Points are \((3+3t,\,6-4t,\,-1-t)\). \(6-4t=4\) gives \(t=\dfrac12\), so \(z=-\dfrac32\).')
q(7, 304, 'properties', 1, r'\(M\), \(N\) are square matrices of order 3 with \(\det M=m\) and \(MN=mI\). Then \(\det N=\)',
  ['−1', '1', r'\(-m^2\)', r'\(m^2\)'], 'D',
  model=r'\(\det(MN)=\det(mI)=m^3\), so \(m\det N=m^3\) and \(\det N=m^2\).')
q(8, 305, 'continuity', 1, r'\(f(x)=\begin{cases}3x-2,&0<x\le1\\2x^2+ax,&1<x<2\end{cases}\) is continuous on \((0,2)\). Find \(a\).',
  ['−4', r'\(-\dfrac72\)', '−2', '−1'], 'D',
  model=r'At \(x=1\): \(3-2=1\) must equal \(2+a\), so \(a=-1\).')
q(9, 301, 'function-types', 1, r'\(f:\mathbb N\to W\), \(f(n)=\dfrac n2\) if \(n\) is even, \(0\) if \(n\) is odd. Then \(f\) is',
  ['injective only', 'surjective only', 'a bijection', 'neither surjective nor injective'], 'B',
  model=r'Every whole number is hit: 0 by any odd \(n\), and \(k\ge1\) by \(n=2k\). Not injective: \(f(1)=f(3)=0\).')
q(10, 303, 'transpose', 1, r'The matrix \(\begin{bmatrix}0&1&-2\\-1&0&-7\\2&7&0\end{bmatrix}\) is',
  ['a diagonal matrix', 'a symmetric matrix', 'a skew-symmetric matrix', 'a scalar matrix'], 'C',
  model=r"Zero diagonal and \(a_{ji}=-a_{ij}\): \(A'=-A\).")
q(11, 310, 'basics', 1, r'Sides \(AB\) and \(AC\) of \(\triangle ABC\) are \(\hat j+\hat k\) and \(3\hat i-\hat j+4\hat k\). The length of the median through \(A\) is',
  [r'\(2\sqrt2\)', r'\(\sqrt{18}\)', r'\(\dfrac{\sqrt{34}}2\)', r'\(\dfrac{\sqrt{48}}2\)'], 'C',
  model=r'Median \(=\dfrac{\overrightarrow{AB}+\overrightarrow{AC}}2=\dfrac{3\hat i+5\hat k}2\), length \(\dfrac{\sqrt{34}}2\).')
q(12, 305, 'continuity', 1, r'\(f(x)=\begin{cases}x,&x\le1\\5,&x>1\end{cases}\) is <b>not</b> continuous at', [r'\(x=0\)', r'\(x=1\)', r'\(x=2\)', r'\(x=5\)'], 'B',
  model=r'At \(x=1\) the left value is 1 and the right limit is 5.')
q(13, 306, 'increasing', 1, r'If \(f(x)=2x+\cos x\), then \(f\)',
  [r'has a maximum at \(x=\pi\)', r'has a minimum at \(x=\pi\)', 'is an increasing function', 'is a decreasing function'], 'C',
  model=r"\(f'(x)=2-\sin x\ge1>0\) for all \(x\).")
q(14, 307, 'standard', 1, r'\(\displaystyle\int\frac{\cos2x-\cos2\alpha}{\cos x-\cos\alpha}\,dx=\)',
  [r'\(2(\sin x+x\cos\alpha)+C\)', r'\(2(\sin x-x\cos\alpha)+C\)', r'\(2(\sin x+2x\cos\alpha)+C\)', r'\(2(\sin x+\sin\alpha)+C\)'], 'A',
  model=r'\(\cos2x-\cos2\alpha=2(\cos^2x-\cos^2\alpha)\), so the integrand is \(2(\cos x+\cos\alpha)\), giving \(2(\sin x+x\cos\alpha)+C\).')
q(15, 307, 'definite', 1, r'\(\displaystyle\int_0^1\frac{dx}{e^x+e^{-x}}=\)',
  [r'\(-\dfrac\pi4\)', r'\(\dfrac\pi4\)', r'\(\tan^{-1}e-\dfrac\pi4\)', r'\(\tan^{-1}e\)'], 'C',
  model=r'\(\displaystyle\int\frac{e^x}{1+e^{2x}}dx=\tan^{-1}e^x\); from 0 to 1: \(\tan^{-1}e-\dfrac\pi4\).')
q(16, 309, 'order-degree', 1, r'The order and degree of \(\left(\dfrac{d^2y}{dx^2}\right)^2+\left(\dfrac{dy}{dx}\right)^2=x\sin\left(\dfrac{dy}{dx}\right)\) are',
  ['order 2, degree 2', 'order 2, degree 1', 'order 2, degree not defined', 'order 1, degree not defined'], 'C',
  model=r"Order 2 (\(y''\)). The term \(\sin(y')\) means it is not a polynomial in the derivatives, so the degree is not defined.")
q(17, 308, 'area-curve', 1, r'The area enclosed by \(y=\sqrt x\), \(x=0\), \(x=4\) and the \(x\)-axis is',
  [r'\(\dfrac{16}9\)', r'\(\dfrac{32}9\)', r'\(\dfrac{16}3\)', r'\(\dfrac{32}3\)'], 'C',
  model=r'\(\displaystyle\int_0^4\sqrt x\,dx=\frac23\cdot8=\frac{16}3\).')
q(18, 312, 'corner-point', 1, r'The corner points of a feasible region are \((0,2)\), \((3,0)\), \((6,0)\), \((6,8)\), \((0,5)\). For \(Z=ax+by\) (\(a,b>0\)), the minimum of \(Z\) occurs at both \((0,2)\) and \((3,0)\). Then',
  [r'\(a=b\)', r'\(a=3b\)', r'\(b=6a\)', r'\(3a=2b\)'], 'D',
  model=r'\(Z(0,2)=2b\) and \(Z(3,0)=3a\) must be equal: \(3a=2b\). The other corners then give larger values. (The board paper said "maximum", but with \(a,b>0\) the corner \((6,8)\) always gives a larger \(Z\); "minimum" makes the question consistent.)')
q(19, 313, 'independent', 1, r'Assertion (A): If \(P(A\cap B)=0\), then \(A\) and \(B\) are independent.<br>Reason (R): Two events are independent if the occurrence of one does not affect the occurrence of the other.',
  ans='D', ar=True,
  model=r'(A) is false: independence needs \(P(A\cap B)=P(A)P(B)\); with \(P(A),P(B)>0\), \(P(A\cap B)=0\) means they are mutually exclusive, hence dependent. (R) describes independence correctly.')
q(20, 312, 'corner-point', 1, r'Assertion (A): If the feasible region of an LPP is empty, the LPP has no solution.<br>Reason (R): The feasible region is the region that satisfies all the constraints.',
  ans='B', ar=True,
  model=r'Both are true. (R) is the definition of the feasible region; (A) follows because an optimal solution must be feasible, which (R) alone does not state.')

# Section B
q(21, 304, 'properties', 2, r'\(A\), \(B\) are square matrices of order 3 with \(\det A=3\) and \(\det B=-4\). Find \(\det(-6AB)\).',
  scheme=[(r'\(|-6AB|=(-6)^3|A||B|\)', 1), (r'\(=-216\times3\times(-4)=2592\)', 1)],
  model=r'\(|kM|=k^3|M|\) for order 3, and \(|AB|=|A||B|\). So \(\det(-6AB)=(-216)(3)(-4)=2592\).')
q('22a', 306, 'increasing', 2, r'For which values of \(a\) is \(f(x)=2x^2-ax+3\) increasing on \([2,4]\)? Is there a least such value?',
  scheme=[(r"\(f'(x)=4x-a\ge8-a\) on \([2,4]\)", 1), (r'\(8-a\ge0\Rightarrow a\le8\)', 0.5), (r'No least value of \(a\)', 0.5)],
  model=r"\(f'(x)=4x-a\), smallest at \(x=2\): \(8-a\). Need \(8-a\ge0\), so \(a\le8\). Every smaller \(a\) also works, so there is no least value (the greatest is 8).")
q('22b', 306, 'increasing', 2, r'If \(f(x)=x+\dfrac1x\), \(x\ge1\), show that \(f\) is increasing.',
  scheme=[(r"\(f'(x)=1-\dfrac1{x^2}=\dfrac{x^2-1}{x^2}\)", 1), (r'\(\ge0\) for \(x\ge1\): increasing', 1)],
  model=r"\(f'(x)=\dfrac{x^2-1}{x^2}\ge0\) for \(x\ge1\) (zero only at \(x=1\)), so \(f\) is increasing.")
q('23a', 302, 'properties', 2, r'Simplify \(\sin^{-1}\left(\dfrac{x}{\sqrt{1+x^2}}\right)\).',
  scheme=[(r'Put \(x=\tan\theta\)', 0.5), (r'\(\sin^{-1}\left(\dfrac{\tan\theta}{\sec\theta}\right)=\sin^{-1}(\sin\theta)\)', 1), (r'\(=\tan^{-1}x\)', 0.5)],
  model=r'With \(x=\tan\theta\), \(\theta\in\left(-\frac\pi2,\frac\pi2\right)\): \(\sqrt{1+x^2}=\sec\theta\), so the expression is \(\sin^{-1}(\sin\theta)=\theta=\tan^{-1}x\).')
q('23b', 302, 'domain-range', 2, r'Find the domain of \(\sin^{-1}\sqrt{x-1}\).',
  scheme=[(r'\(0\le\sqrt{x-1}\le1\)', 1), (r'\(1\le x\le2\)', 1)],
  model=r'Need \(x-1\ge0\) and \(\sqrt{x-1}\le1\), so \(0\le x-1\le1\): domain \([1,2]\).')
q(24, 308, 'area-curve', 2, r'Using integration, find the area bounded by the curve \(\dfrac{x^2}9+\dfrac{y^2}4=1\) and the \(x\)-axis (the upper half).',
  scheme=[(r'Correct figure', 0.5), (r'\(2\times\dfrac23\displaystyle\int_0^3\sqrt{9-x^2}dx\)', 0.5), (r'\(\dfrac43\left[\dfrac x2\sqrt{9-x^2}+\dfrac92\sin^{-1}\dfrac x3\right]_0^3\)', 0.5), (r'\(3\pi\)', 0.5)],
  model=r'Upper half: \(y=\dfrac23\sqrt{9-x^2}\). Area \(=2\displaystyle\int_0^3\frac23\sqrt{9-x^2}dx=\frac43\cdot\frac92\cdot\frac\pi2=3\pi\) sq units.')
q(25, 306, 'rate', 2, r'For \(y=5x-2x^3\), \(x\) increases at 2 units/s. How fast is the slope of the curve changing when \(x=2\)?',
  scheme=[(r'Slope \(m=5-6x^2\)', 0.5), (r'\(\dfrac{dm}{dt}=-12x\dfrac{dx}{dt}=-24x\)', 1), (r'At \(x=2\): \(-48\); decreasing at 48 units/s', 0.5)],
  model=r'\(m=\dfrac{dy}{dx}=5-6x^2\), \(\dfrac{dm}{dt}=-12x\dfrac{dx}{dt}=-24x\). At \(x=2\): \(-48\). The slope is decreasing at 48 units per second.')

# Section C
q('26a', 301, 'function-types', 3, r'\(f:\mathbb R^+\to\mathbb R\), \(f(x)=\log_ax\) (\(a>0\), \(a\ne1\)). Prove that \(f\) is a bijection.',
  scheme=[(r'One-one: \(\log_ax_1=\log_ax_2\Rightarrow x_1=x_2\)', 1.5), (r'Onto: for each \(y\in\mathbb R\), \(x=a^y\in\mathbb R^+\)', 1.5)],
  model=r'One-one: \(\log_ax_1=\log_ax_2\) gives \(a^{\log_ax_1}=a^{\log_ax_2}\), so \(x_1=x_2\). Onto: for any real \(y\), \(x=a^y>0\) and \(\log_a(a^y)=y\). So \(f\) is a bijection.')
q('26b', 301, 'function-types', 3, r'\(A=\{1,2,3\}\), \(B=\{4,5,6\}\), \(R=\{(x,y):x+y=6,\ x\in A,\ y\in B\}\). (i) Write the elements of \(R\). (ii) Is \(R\) a function? (iii) Find its domain and range.',
  scheme=[(r'(i) \(R=\{(1,5),(2,4)\}\)', 1), (r'(ii) Not a function: 3 has no image', 1), (r'(iii) Domain \(\{1,2\}\), range \(\{4,5\}\)', 1)],
  model=r'(i) \(1+5=6\), \(2+4=6\), and \(3+3\) needs \(3\in B\), which fails: \(R=\{(1,5),(2,4)\}\). (ii) Not a function from \(A\) to \(B\), since 3 has no image. (iii) Domain \(\{1,2\}\), range \(\{4,5\}\).')
q('27a', 305, 'continuity', 3, r'Find \(k\) so that \(f(x)=\begin{cases}\dfrac{x^2-2x-3}{x+1},&x\ne-1\\k,&x=-1\end{cases}\) is continuous at \(x=-1\).',
  scheme=[(r'\(\lim\dfrac{(x-3)(x+1)}{x+1}=-4\)', 2), (r'\(f(-1)=k\)', 0.5), (r'\(k=-4\)', 0.5)],
  model=r'\(x^2-2x-3=(x-3)(x+1)\), so the limit at \(-1\) is \(-4\). Continuity needs \(k=-4\).')
q('27b', 305, 'continuity', 3, r'Check whether \(f(x)=x|x|\) is differentiable at \(x=0\).',
  scheme=[(r'\(f(x)=-x^2\) (\(x\le0\)), \(x^2\) (\(x>0\))', 1), (r'LHD \(=\lim\dfrac{-h^2}{-h}=0\)', 1), (r'RHD \(=0\); equal, so differentiable', 1)],
  model=r'Left: \(\dfrac{f(-h)-f(0)}{-h}=\dfrac{-h^2}{-h}=h\to0\). Right: \(\dfrac{h^2}h=h\to0\). Both are 0, so \(f\) is differentiable at 0 with \(f\'(0)=0\).'.replace("\\'", "'"))
q(28, 307, 'definite', 3, r'Evaluate \(\displaystyle\int_{\pi/2}^{\pi}e^x\left(\frac{1-\sin x}{1-\cos x}\right)dx\).',
  scheme=[(r'\(\dfrac{1-\sin x}{1-\cos x}=\dfrac12\csc^2\dfrac x2-\cot\dfrac x2\)', 1), (r'\(I=-\left[e^x\cot\dfrac x2\right]_{\pi/2}^{\pi}\)', 1), (r'\(e^{\pi/2}\)', 1)],
  model=r'\(\dfrac{1-2\sin\frac x2\cos\frac x2}{2\sin^2\frac x2}=\dfrac12\csc^2\dfrac x2-\cot\dfrac x2\). With \(f=-\cot\frac x2\), \(f\'=\frac12\csc^2\frac x2\), so the integrand is \(e^x(f+f\')\) and the integral is \(\left[-e^x\cot\dfrac x2\right]_{\pi/2}^{\pi}=0+e^{\pi/2}\cot\dfrac\pi4=e^{\pi/2}\).'.replace("\\'", "'"))
q('29a', 313, 'random-variable', 3, r'Find the probability distribution of the number of boys in families with three children, assuming a boy and a girl are equally likely.',
  scheme=[(r'\(X=0,1,2,3\)', 0.5), (r'\(P(\text{boy})=P(\text{girl})=\dfrac12\)', 0.5), (r'\(P(X)=\dfrac18,\dfrac38,\dfrac38,\dfrac18\)', 2)],
  model=r'The 8 equally likely families GGG, GGB, ... give \(P(X=0)=\dfrac18\), \(P(X=1)=\dfrac38\), \(P(X=2)=\dfrac38\), \(P(X=3)=\dfrac18\).')
q('29b', 313, 'random-variable', 3, r'A coin is tossed twice. \(X\) = number of heads minus number of tails. Find the probability distribution of \(X\) and its mean.',
  scheme=[(r'\(X=-2,0,2\)', 0.5), (r'\(P=\dfrac14,\dfrac12,\dfrac14\)', 1.5), (r'Mean \(=0\)', 1)],
  model=r'TT gives \(-2\), HT or TH gives 0, HH gives 2: \(P(X=-2)=\dfrac14\), \(P(X=0)=\dfrac12\), \(P(X=2)=\dfrac14\). Mean \(=-\dfrac12+0+\dfrac12=0\).')
q(30, 311, 'line', 3, r'Find the distance of \((-1,-5,-10)\) from the point of intersection of \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}4\) and \(\dfrac{x-4}5=\dfrac{y-1}2=z\).',
  scheme=[(r'General points \((2\lambda+1,3\lambda+2,4\lambda+3)\) and \((5\mu+4,2\mu+1,\mu)\)', 1), (r'\(\lambda=\mu=-1\)', 1), (r'Point \((-1,-1,-1)\)', 0.5), (r'Distance \(\sqrt{97}\)', 0.5)],
  model=r'\(2\lambda+1=5\mu+4\) and \(3\lambda+2=2\mu+1\) give \(\lambda=\mu=-1\), and \(4\lambda+3=\mu\) checks: the lines meet at \((-1,-1,-1)\). Distance to \((-1,-5,-10)\): \(\sqrt{0+16+81}=\sqrt{97}\).')
q(31, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=100x+50y\) subject to \(3x+y\le600\), \(x+y\le300\), \(y\le x+200\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and shading', 1.5), (r'Corner table', 1), (r'Max \(22500\) at \((150,150)\)', 0.5)],
  model=r'Corners: \(O(0,0)\): 0; \(A(0,200)\): 10000; \(B(50,250)\) (\(y=x+200\) meets \(x+y=300\)): 17500; \(C(150,150)\) (\(x+y=300\) meets \(3x+y=600\)): 22500; \(D(200,0)\): 20000. Maximum 22500 at \(x=150,\ y=150\).')

# Section D
q(32, 304, 'inverse', 5, r'If \(A\) is a \(3\times3\) invertible matrix, show that \((kA)^{-1}=\dfrac1kA^{-1}\) for any scalar \(k\ne0\). Hence find \((3A)^{-1}\) for \(A=\begin{bmatrix}2&-1&1\\-1&2&-1\\1&-1&2\end{bmatrix}\).',
  scheme=[(r'\((kA)\left(\dfrac1kA^{-1}\right)=I\)', 1), (r'\(|A|=4\ne0\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}3&1&-1\\1&3&1\\-1&1&3\end{bmatrix}\)', 2), (r'\(A^{-1}=\dfrac14\operatorname{adj}A\)', 0.5), (r'\((3A)^{-1}=\dfrac1{12}\operatorname{adj}A\)', 0.5)],
  model=r'\((kA)\left(\dfrac1kA^{-1}\right)=\dfrac kk(AA^{-1})=I\), so \((kA)^{-1}=\dfrac1kA^{-1}\). Here \(|A|=2(3)+1(-1)+1(-1)=4\), \(\operatorname{adj}A=\begin{bmatrix}3&1&-1\\1&3&1\\-1&1&3\end{bmatrix}\), so \((3A)^{-1}=\dfrac13\cdot\dfrac14\operatorname{adj}A=\dfrac1{12}\begin{bmatrix}3&1&-1\\1&3&1\\-1&1&3\end{bmatrix}\).')
q(33, 306, 'maxima-minima', 5, r'A plant\'s height \(y\) cm after \(x\) days of sunlight is \(y=4x-\dfrac12x^2\). (i) Find the rate of growth with respect to sunlight. (ii) After how many days is the plant tallest, and what is the maximum height?'.replace("\\'", "'"),
  scheme=[(r"(i) \(\dfrac{dy}{dx}=4-x\) cm/day", 2), (r"(ii) \(\dfrac{dy}{dx}=0\Rightarrow x=4\)", 1), (r"\(\dfrac{d^2y}{dx^2}=-1<0\)", 1), (r'Max height \(y(4)=8\) cm', 1)],
  model=r"(i) \(\dfrac{dy}{dx}=4-x\) cm per day. (ii) Zero at \(x=4\), and \(\dfrac{d^2y}{dx^2}=-1<0\): a maximum after 4 days, of height \(16-8=8\) cm.")
q('34a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{\cos x}{(4+\sin^2x)(5-4\cos^2x)}\,dx\).',
  scheme=[(r'\(5-4\cos^2x=1+4\sin^2x\)', 1), (r'Put \(\sin x=t\)', 0.5), (r'\(-\dfrac1{15}\displaystyle\int\frac{dt}{4+t^2}+\frac4{15}\int\frac{dt}{1+4t^2}\)', 2), (r'\(-\dfrac1{30}\tan^{-1}\dfrac t2+\dfrac2{15}\tan^{-1}2t\)', 1), (r'In terms of \(x\)', 0.5)],
  model=r'\(5-4\cos^2x=1+4\sin^2x\). With \(t=\sin x\): \(\dfrac1{(4+t^2)(1+4t^2)}=-\dfrac{1/15}{4+t^2}+\dfrac{4/15}{1+4t^2}\) (treat \(t^2\) as one unknown). Integrating: \(-\dfrac1{30}\tan^{-1}\left(\dfrac{\sin x}2\right)+\dfrac2{15}\tan^{-1}(2\sin x)+C\).')
q('34b', 307, 'properties', 5, r'Evaluate \(\displaystyle\int_0^\pi\frac{dx}{a^2\cos^2x+b^2\sin^2x}\) (\(a,b>0\)).',
  scheme=[(r'\(=2\displaystyle\int_0^{\pi/2}\)', 0.5), (r'Divide by \(\cos^2x\): \(\dfrac{\sec^2x}{a^2+b^2\tan^2x}\)', 1), (r'\(\tan x=t\)', 0.5), (r'\(2\displaystyle\int_0^\infty\frac{dt}{a^2+b^2t^2}\)', 0.5), (r'\(\dfrac2{b^2}\cdot\dfrac ba\left[\tan^{-1}\dfrac{bt}a\right]_0^\infty\)', 1.5), (r'\(\dfrac\pi{ab}\)', 1)],
  model=r'The integrand is unchanged by \(x\to\pi-x\), so \(I=2\displaystyle\int_0^{\pi/2}\frac{\sec^2x\,dx}{a^2+b^2\tan^2x}\). With \(t=\tan x\): \(2\displaystyle\int_0^\infty\frac{dt}{a^2+b^2t^2}=\frac2{ab}\left[\tan^{-1}\frac{bt}a\right]_0^\infty=\frac2{ab}\cdot\frac\pi2=\frac\pi{ab}\).')
q('35a', 310, 'cross', 5, r'Show that the area of a parallelogram whose diagonals are \(\vec a\) and \(\vec b\) is \(\dfrac12|\vec a\times\vec b|\). Find the area of the parallelogram with diagonals \(2\hat i-\hat j+\hat k\) and \(\hat i+3\hat j-\hat k\).',
  scheme=[(r'Sides \(\dfrac12(\vec a-\vec b)\) and \(\dfrac12(\vec a+\vec b)\)', 0.5), (r'\(\dfrac14|(\vec a-\vec b)\times(\vec a+\vec b)|=\dfrac14|2\vec a\times\vec b|\)', 1.5), (r'\(\vec a\times\vec b=-2\hat i+3\hat j+7\hat k\)', 2), (r'\(|\vec a\times\vec b|=\sqrt{62}\)', 0.5), (r'Area \(\dfrac{\sqrt{62}}2\)', 0.5)],
  model=r'If the diagonals are \(\vec a\) and \(\vec b\), the sides are \(\dfrac{\vec a+\vec b}2\) and \(\dfrac{\vec a-\vec b}2\). Area \(=\dfrac14|(\vec a-\vec b)\times(\vec a+\vec b)|=\dfrac14|\vec a\times\vec b-\vec b\times\vec a|=\dfrac12|\vec a\times\vec b|\). Here \(\vec a\times\vec b=-2\hat i+3\hat j+7\hat k\), so the area is \(\dfrac{\sqrt{62}}2\) sq units.')
q('35b', 311, 'line', 5, r'Find, in vector and Cartesian form, the line through \((1,2,-4)\) perpendicular to \(\dfrac{x-8}3=\dfrac{y+19}{-16}=\dfrac{z-10}7\) and \(\vec r=15\hat i+29\hat j+5\hat k+\mu(3\hat i+8\hat j-5\hat k)\).',
  scheme=[(r'First line in vector form', 1), (r'\(\vec b_1=3\hat i-16\hat j+7\hat k,\ \vec b_2=3\hat i+8\hat j-5\hat k\)', 1), (r'\(\vec b_1\times\vec b_2=24\hat i+36\hat j+72\hat k\)', 1), (r'\(\vec r=\hat i+2\hat j-4\hat k+t(2\hat i+3\hat j+6\hat k)\)', 1), (r'\(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z+4}6\)', 1)],
  model=r'A direction perpendicular to both is \(\vec b_1\times\vec b_2=24\hat i+36\hat j+72\hat k=12(2\hat i+3\hat j+6\hat k)\). Line: \(\vec r=\hat i+2\hat j-4\hat k+t(2\hat i+3\hat j+6\hat k)\), or \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z+4}6\).')

# Section E
q(36, 313, 'bayes', 4, r'<b>Comparing decimals.</b> In a Class VI test, students had to pick the longest javelin throw among 47.7, 47.07, 43.09, 43.9 and 45.2 m (thrown by Ajay, Bijoy, Kartik, Dinesh, Devesh). 40% of students have the misconception that 47.07 > 47.7; the rest do not. 80% of students with the misconception answer Bijoy; 10% of those without it also answer Bijoy.<br>(i) A student without the misconception is chosen. Find the probability that they answer Bijoy. [1]<br>(ii) Find the probability that a randomly chosen student answers Bijoy. [1]<br>(iii)(a) A student answered Bijoy. Find the probability that they have the misconception. [2]<br>OR (iii)(b) A student answered Bijoy. Find the probability that they do not have the misconception. [2]',
  scheme=[(r'(i) \(P(A|E_2)=\dfrac1{10}\)', 1), (r'(ii) \(0.4(0.8)+0.6(0.1)=\dfrac{19}{50}\)', 1), (r'(iii)(a) \(\dfrac{0.32}{0.38}=\dfrac{16}{19}\) (or (b): \(\dfrac3{19}\))', 2)],
  model=r'(i) Given: \(\dfrac1{10}\). (ii) \(P(A)=0.32+0.06=0.38=\dfrac{19}{50}\). (iii)(a) \(P(E_1|A)=\dfrac{0.32}{0.38}=\dfrac{16}{19}\). (iii)(b) \(P(E_2|A)=\dfrac{0.06}{0.38}=\dfrac3{19}\).')
q(37, 311, 'shortest-distance', 4, r'<b>Metro lines.</b> Line A runs along \(l_1:\dfrac{x-2}3=\dfrac{y+1}{-2}=\dfrac{z-3}4\) and Line B along \(l_2:\dfrac{x-1}2=\dfrac{y-3}1=\dfrac{z+2}{-3}\).<br>(i) Are the tracks parallel? [1]<br>(ii) Solar panels run parallel to \(l_1\) through \((1,-2,-3)\). Find the equation of that line. [1]<br>(iii)(a) A walkway perpendicular to both lines passes through \((3,2,1)\). Find its equation. [2]<br>OR (iii)(b) Find the shortest distance between Line A and Line B. [2]',
  scheme=[(r'(i) Direction ratios \(\langle3,-2,4\rangle\), \(\langle2,1,-3\rangle\) not proportional: not parallel', 1), (r'(ii) \(\dfrac{x-1}3=\dfrac{y+2}{-2}=\dfrac{z+3}4\)', 1), (r'(iii)(a) \(\vec r=3\hat i+2\hat j+\hat k+\lambda(2\hat i+17\hat j+7\hat k)\) (or (b): \(\dfrac{31}{\sqrt{342}}\))', 2)],
  model=r'(i) \(\langle3,-2,4\rangle\) and \(\langle2,1,-3\rangle\) are not proportional: not parallel. (ii) \(\dfrac{x-1}3=\dfrac{y+2}{-2}=\dfrac{z+3}4\). (iii)(a) \(\vec b_1\times\vec b_2=2\hat i+17\hat j+7\hat k\), so \(\vec r=3\hat i+2\hat j+\hat k+\lambda(2\hat i+17\hat j+7\hat k)\). (iii)(b) \(\vec a_2-\vec a_1=-\hat i+4\hat j-5\hat k\); dot with \(\langle2,17,7\rangle\) is 31; \(|\vec b_1\times\vec b_2|=\sqrt{342}\). Distance \(\dfrac{31}{\sqrt{342}}\).')
q(38, 309, 'separable', 4, r'<b>Cooling processor.</b> After a gaming session a laptop processor cools by \(\dfrac{dT}{dt}=-k(T-25)\), \(T\) in °C, \(t\) in minutes; at first \(T=85\).<br>(i) Find \(T(t)\), given \(T(0)=85\). [2]<br>(ii) How long does it take to reach 40°C, if \(k=0.03\)? (\(\log_e4=1.3863\)) [2]',
  scheme=[(r'\(\displaystyle\int\frac{dT}{T-25}=-k\int dt\Rightarrow\log|T-25|=-kt+C\)', 1.5), (r'(i) \(C=\log60\): \(T=25+60e^{-kt}\)', 0.5), (r'(ii) \(15=60e^{-0.03t}\Rightarrow e^{-0.03t}=\dfrac14\)', 1.5), (r'\(t=\dfrac{\log4}{0.03}\approx46.21\) min', 0.5)],
  model=r'(i) Separating: \(\log|T-25|=-kt+C\); at \(t=0\), \(C=\log60\). So \(T=25+60e^{-kt}\). (ii) \(40-25=60e^{-0.03t}\) gives \(e^{-0.03t}=\dfrac14\), \(t=\dfrac{\log4}{0.03}=\dfrac{1.3863}{0.03}\approx46.21\) minutes.')
P.save()
