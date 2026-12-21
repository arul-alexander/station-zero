from lib import Paper
P = Paper(2023, '65/4/1')
q = P.q

# Section A
q(1, 303, 'equality', 1, r'If \(x\begin{bmatrix}1\\2\end{bmatrix}+y\begin{bmatrix}2\\5\end{bmatrix}=\begin{bmatrix}4\\9\end{bmatrix}\), then',
  [r'\(x=1,\ y=2\)', r'\(x=2,\ y=1\)', r'\(x=1,\ y=-1\)', r'\(x=3,\ y=2\)'], 'B',
  model=r'\(x+2y=4\) and \(2x+5y=9\) give \(y=1\), \(x=2\).')
q(2, 303, 'operations', 1, r'\(\begin{bmatrix}a&b\\-b&a\end{bmatrix}\begin{bmatrix}a&-b\\b&a\end{bmatrix}=\)',
  [r'\(\begin{bmatrix}a^2+b^2&0\\0&a^2+b^2\end{bmatrix}\)', r'\(\begin{bmatrix}(a+b)^2&0\\ (a+b)^2&0\end{bmatrix}\)', r'\(\begin{bmatrix}a^2+b^2&0\\a^2+b^2&0\end{bmatrix}\)', r'\(\begin{bmatrix}a&0\\0&b\end{bmatrix}\)'], 'A',
  model=r'Entry (1,1): \(a^2+b^2\); (1,2): \(-ab+ab=0\); (2,1): \(-ab+ab=0\); (2,2): \(b^2+a^2\).')
q(3, 303, 'operations', 1, r'\(A\) is a square matrix with \(A^2=A\). Then \((I+A)^2-3A=\)', [r'\(I\)', r'\(A\)', r'\(2A\)', r'\(3I\)'], 'A',
  model=r'\((I+A)^2=I+2A+A^2=I+3A\), so the result is \(I\).')
q(4, 303, 'transpose', 1, r"\(A=\begin{bmatrix}1&2&3\end{bmatrix}\). Then \(AA'\) is",
  ['14', r'\(\begin{bmatrix}1&0&0\\0&2&0\\0&0&3\end{bmatrix}\)', r'\(\begin{bmatrix}1&2&3\\2&3&1\\3&1&2\end{bmatrix}\)', r'\(\begin{bmatrix}14\end{bmatrix}\)'], 'D',
  model=r"\((1\times3)(3\times1)\) gives a \(1\times1\) matrix: \([1+4+9]=[14]\). It is a matrix, not the number 14.")
q(5, 304, 'properties', 1, r'\(\begin{vmatrix}x+y&y+z&z+x\\z&x&y\\1&1&1\end{vmatrix}=\)', ['0', '1', r'\(x+y+z\)', r'\(2(x+y+z)\)'], 'A',
  model=r'\(R_1\to R_1+R_2\) gives \((x+y+z)(1,1,1)\), which is a multiple of \(R_3\). Determinant 0.')
q(6, 305, 'continuity', 1, r'The function \(f(x)=|x|\) is',
  ['continuous and differentiable everywhere', 'continuous and differentiable nowhere', r'continuous everywhere, but differentiable everywhere except at \(x=0\)', 'continuous everywhere, but differentiable nowhere'], 'C',
  model=r'\(|x|\) has a corner at 0: left slope \(-1\), right slope \(1\).')
q(7, 305, 'chain', 1, r'If \(y=\sin^2(x^3)\), then \(\dfrac{dy}{dx}=\)', [r'\(2\sin x^3\cos x^3\)', r'\(3x^3\sin x^3\cos x^3\)', r'\(6x^2\sin x^3\cos x^3\)', r'\(2x^2\sin^2(x^3)\)'], 'C',
  model=r'\(2\sin(x^3)\cdot\cos(x^3)\cdot3x^2\).')
q(8, 307, 'standard', 1, r'\(\displaystyle\int e^{5\log x}dx=\)', [r'\(\dfrac{x^5}5+C\)', r'\(\dfrac{x^6}6+C\)', r'\(5x^4+C\)', r'\(6x^5+C\)'], 'B',
  model=r'\(e^{5\log x}=x^5\).')
q(9, 307, 'definite', 1, r'If \(\displaystyle\int_0^a3x^2dx=8\), then \(a=\)', ['2', '4', '8', '10'], 'A', model=r'\(\displaystyle\int_0^a3x^2dx=\left[x^3\right]_0^a=a^3\). So \(a^3=8\) and \(a=2\).')
q(10, 309, 'linear', 1, r'The integrating factor of \(x\dfrac{dy}{dx}-y=2x^2\) is', [r'\(e^{-y}\)', r'\(e^{-x}\)', r'\(x\)', r'\(\dfrac1x\)'], 'D',
  model=r'\(\dfrac{dy}{dx}-\dfrac yx=2x\): IF \(=e^{-\log x}=\dfrac1x\).')
q(11, 309, 'order-degree', 1, r"The order and degree (if defined) of \(\left(\dfrac{d^2y}{dx^2}\right)^2+\left(\dfrac{dy}{dx}\right)^3=x\sin\left(\dfrac{dy}{dx}\right)\) are", ['2, 2', '1, 3', '2, 3', '2, degree not defined'], 'D',
  model=r"Order 2; \(\sin(y')\) is not a polynomial in \(y'\), so the degree is not defined.")
q(12, 310, 'basics', 1, r'A unit vector along \(4\hat i-3\hat k\) is',
  [r'\(\dfrac17(4\hat i-3\hat k)\)', r'\(\dfrac15(4\hat i-3\hat k)\)', r'\(\dfrac1{\sqrt7}(4\hat i-3\hat k)\)', r'\(\dfrac1{\sqrt5}(4\hat i-3\hat k)\)'], 'B',
  model=r'\(|4\hat i-3\hat k|=5\).')
q(13, 310, 'dot', 1, r'\(\theta\) is the angle between \(\vec a\) and \(\vec b\). \(\vec a\cdot\vec b\ge0\) only when',
  [r'\(0<\theta<\dfrac\pi2\)', r'\(0\le\theta\le\dfrac\pi2\)', r'\(0<\theta<\pi\)', r'\(0\le\theta\le\pi\)'], 'B',
  model=r'\(\cos\theta\ge0\) for \(\theta\in\left[0,\frac\pi2\right]\).')
q(14, 310, 'basics', 1, r'The distance of the point \((p,q,r)\) from the \(y\)-axis is', [r'\(q\)', r'\(|q|\)', r'\(|q|+|r|\)', r'\(\sqrt{p^2+r^2}\)'], 'D',
  model=r'The foot on the \(y\)-axis is \((0,q,0)\), so the distance is \(\sqrt{p^2+r^2}\).')
q(15, 312, 'corner-point', 1, r'The solution set of \(3x+5y<7\) is',
  [r'the whole plane except the line \(3x+5y=7\)', r'the whole plane including the line \(3x+5y=7\)', r'the open half-plane containing the origin, without the line \(3x+5y=7\)', 'the open half-plane not containing the origin'], 'C',
  model=r'\((0,0)\) satisfies \(0<7\). A strict inequality leaves out the boundary line.')
q(16, 312, 'corner-point', 1, r'Which point satisfies both \(2x+y\le10\) and \(x+2y\ge8\)?', [r'\((-2,4)\)', r'\((3,2)\)', r'\((-5,6)\)', r'\((4,2)\)'], 'D',
  model=r'\((4,2)\): \(10\le10\) and \(8\ge8\). The others give \(x+2y=6,7,7\), less than 8.')
q(17, 311, 'direction', 1, r'The direction cosines of a line are \(\left(\dfrac1a,\dfrac1a,\dfrac1a\right)\). Then', [r'\(0<a<1\)', r'\(a>2\)', r'\(a>0\)', r'\(a=\pm\sqrt3\)'], 'D',
  model=r'\(\dfrac3{a^2}=1\), so \(a=\pm\sqrt3\).')
q(18, 313, 'independent', 1, r'\(A\) speaks the truth with probability \(\dfrac45\) and \(B\) with \(\dfrac34\). The probability that they contradict each other on the same fact is',
  [r'\(\dfrac7{20}\)', r'\(\dfrac15\)', r'\(\dfrac3{20}\)', r'\(\dfrac45\)'], 'A',
  model=r'One true and one false: \(\frac45\cdot\frac14+\frac15\cdot\frac34=\frac{4+3}{20}\).')
q(19, 302, 'domain-range', 1, r'Assertion (A): All trigonometric functions have inverses over their respective domains.<br>Reason (R): The inverse of \(\tan^{-1}x\) exists for some \(x\in\mathbb R\).',
  ans='D', ar=True, model=r'Trigonometric functions are not one-one on their full domains, so they have inverses only on restricted intervals: (A) false. (R) is true: \(\tan^{-1}\) is one-one, and its inverse is \(\tan\) on \(\left(-\frac\pi2,\frac\pi2\right)\).')
q(20, 311, 'angle', 1, r'Assertion (A): The lines \(\vec r=\vec a_1+\lambda\vec b_1\) and \(\vec r=\vec a_2+\mu\vec b_2\) are perpendicular when \(\vec b_1\cdot\vec b_2=0\).<br>Reason (R): The angle \(\theta\) between them is given by \(\cos\theta=\dfrac{\vec b_1\cdot\vec b_2}{|\vec b_1||\vec b_2|}\).',
  ans='A', ar=True, model=r'From (R), \(\vec b_1\cdot\vec b_2=0\) gives \(\cos\theta=0\), \(\theta=\frac\pi2\). (R) explains (A).')

# Section B
q('21a', 302, 'domain-range', 2, r'Find the domain of \(y=\sin^{-1}(x^2-4)\).',
  scheme=[(r'\(-1\le x^2-4\le1\Rightarrow3\le x^2\le5\)', 1), (r'\([-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\)', 1)],
  model=r'\(-1\le x^2-4\le1\), i.e. \(3\le x^2\le5\): \(x\in[-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\).')
q('21b', 302, 'properties', 2, r'Evaluate \(\cos^{-1}\left[\cos\left(-\dfrac{7\pi}3\right)\right]\).',
  scheme=[(r'\(\cos\left(-\frac{7\pi}3\right)=\cos\left(2\pi+\frac\pi3\right)=\cos\frac\pi3\)', 1.5), (r'\(\dfrac\pi3\)', 0.5)],
  model=r'Cosine is even and has period \(2\pi\): \(\cos\left(-\frac{7\pi}3\right)=\cos\frac{7\pi}3=\cos\frac\pi3\). Since \(\frac\pi3\in[0,\pi]\), the answer is \(\dfrac\pi3\).')
q(22, 305, 'implicit', 2, r'If \((x^2+y^2)^2=xy\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r"\(2(x^2+y^2)(2x+2yy')=xy'+y\)", 1), (r"\(y'=\dfrac{y-4x(x^2+y^2)}{4y(x^2+y^2)-x}\)", 1)],
  model=r"Differentiate: \(2(x^2+y^2)(2x+2yy')=y+xy'\). Collect \(y'\): \(\dfrac{dy}{dx}=\dfrac{y-4x(x^2+y^2)}{4y(x^2+y^2)-x}\).")
q(23, 306, 'absolute-extrema', 2, r'Find the maximum and minimum values of \(f(x)=5+\sin2x\).',
  scheme=[(r'\(-1\le\sin2x\le1\)', 1), (r'Max 6, min 4', 1)],
  model=r'Since \(-1\le\sin2x\le1\), \(4\le f(x)\le6\), and both ends are reached. Maximum 6, minimum 4.')
q(24, 310, 'dot', 2, r'The projection of \(\hat i+\hat j+\hat k\) on \(p\hat i+\hat j-2\hat k\) is \(\dfrac13\). Find \(p\).',
  scheme=[(r'\(\dfrac{p-1}{\sqrt{p^2+5}}=\dfrac13\)', 1), (r'\(4p^2-9p+2=0\)', 0.5), (r'\(p=2\) (\(p=\frac14\) gives \(-\frac13\))', 0.5)],
  model=r'\(\dfrac{p+1-2}{\sqrt{p^2+5}}=\dfrac13\). Squaring: \(9(p-1)^2=p^2+5\), \(4p^2-9p+2=0\), so \(p=2\) or \(\frac14\). The projection must be positive, so \(p-1>0\): \(p=2\). (The board accepted both roots; \(p=\frac14\) gives a projection of \(-\frac13\).)')
q('25a', 311, 'line', 2, r'Find the vector equation of the line through \((2,1,3)\) perpendicular to \(\dfrac{x-1}1=\dfrac{y-2}2=\dfrac{z-3}3\) and \(\dfrac x{-3}=\dfrac y2=\dfrac z5\).',
  scheme=[(r'\(a+2b+3c=0,\ -3a+2b+5c=0\)', 1), (r'\(\vec r=2\hat i+\hat j+3\hat k+\lambda(2\hat i-7\hat j+4\hat k)\)', 1)],
  model=r'Direction \(\langle1,2,3\rangle\times\langle-3,2,5\rangle=\langle4,-14,8\rangle\propto\langle2,-7,4\rangle\). \(\vec r=2\hat i+\hat j+3\hat k+\lambda(2\hat i-7\hat j+4\hat k)\).')
q('25b', 311, 'direction', 2, r'A line is \(5x-3=15y+7=3-10z\). Write its direction cosines and a point on it.',
  scheme=[(r'\(\dfrac{x-\frac35}{\frac15}=\dfrac{y+\frac7{15}}{\frac1{15}}=\dfrac{z-\frac3{10}}{-\frac1{10}}\)', 0.5), (r'Ratios \(6,2,-3\); cosines \(\pm\left(\dfrac67,\dfrac27,-\dfrac37\right)\)', 1), (r'Point \(\left(\dfrac35,-\dfrac7{15},\dfrac3{10}\right)\)', 0.5)],
  model=r'Divide each part by 1: \(\dfrac{x-3/5}{1/5}=\dfrac{y+7/15}{1/15}=\dfrac{z-3/10}{-1/10}\). Direction ratios \(\frac15,\frac1{15},-\frac1{10}\propto6,2,-3\) (length 7): cosines \(\pm\left(\frac67,\frac27,-\frac37\right)\). Point \(\left(\dfrac35,-\dfrac7{15},\dfrac3{10}\right)\).')

# Section C
q(26, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^2+x+1}{(x+1)^2(x+2)}\,dx\).',
  scheme=[(r'\(\dfrac A{x+1}+\dfrac B{(x+1)^2}+\dfrac C{x+2}\)', 0.5), (r'\(A=-2,\ B=1,\ C=3\)', 1.5), (r'\(-2\log|x+1|-\dfrac1{x+1}+3\log|x+2|+C\)', 1)],
  model=r'\(x=-1\): \(B=1\). \(x=-2\): \(C=3\). Comparing \(x^2\): \(A+C=1\), \(A=-2\). Integral: \(-2\log|x+1|-\dfrac1{x+1}+3\log|x+2|+C\).')
q('27a', 307, 'special', 3, r'Evaluate \(\displaystyle\int_{\pi/4}^{\pi/2}e^{2x}\left(\frac{1-\sin2x}{1-\cos2x}\right)dx\).',
  scheme=[(r'\(t=2x\): \(\dfrac12\displaystyle\int_{\pi/2}^{\pi}e^t\frac{1-\sin t}{1-\cos t}dt\)', 0.5), (r'\(=\dfrac12\displaystyle\int e^t\left(\frac12\csc^2\frac t2-\cot\frac t2\right)dt\)', 1), (r'\(=-\dfrac12\left[e^t\cot\frac t2\right]_{\pi/2}^{\pi}\)', 1), (r'\(\dfrac12e^{\pi/2}\)', 0.5)],
  model=r'With \(t=2x\): \(\dfrac12\displaystyle\int_{\pi/2}^{\pi}e^t\left(\frac{1}{2\sin^2\frac t2}-\cot\frac t2\right)dt\). This is \(e^t(f+f\')\) with \(f=-\cot\frac t2\), so it equals \(\dfrac12\left[-e^t\cot\frac t2\right]_{\pi/2}^{\pi}=\dfrac12\left(0+e^{\pi/2}\right)=\dfrac{e^{\pi/2}}2\).'.replace("\\'", "'"))
q('27b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-2}^2\frac{x^2}{1+5^x}\,dx\).',
  scheme=[(r'Replace \(x\) by \(-x\): \(I=\displaystyle\int_{-2}^2\frac{x^25^x}{1+5^x}dx\)', 1.5), (r'\(2I=\displaystyle\int_{-2}^2x^2dx=\frac{16}3\)', 1), (r'\(I=\dfrac83\)', 0.5)],
  model=r'Under \(x\to-x\), \(\dfrac{x^2}{1+5^{-x}}=\dfrac{x^25^x}{5^x+1}\). Adding both forms: \(2I=\displaystyle\int_{-2}^2x^2dx=\frac{16}3\), so \(I=\dfrac83\).')
q('28a', 307, 'special', 3, r'Find \(\displaystyle\int\frac{e^x}{\sqrt{5-4e^x-e^{2x}}}\,dx\).',
  scheme=[(r'\(t=e^x\)', 0.5), (r'\(\displaystyle\int\frac{dt}{\sqrt{3^2-(t+2)^2}}\)', 1), (r'\(\sin^{-1}\dfrac{e^x+2}3+C\)', 1.5)],
  model=r'With \(t=e^x\): \(5-4t-t^2=9-(t+2)^2\), so the integral is \(\sin^{-1}\dfrac{t+2}3+C=\sin^{-1}\dfrac{e^x+2}3+C\).')
q('28b', 307, 'substitution', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}\sqrt{\sin x}\cos^5x\,dx\).',
  scheme=[(r'\(\cos^5x\,dx=(1-\sin^2x)^2\cos x\,dx\); \(t=\sin x\)', 1), (r'\(\displaystyle\int_0^1\left(t^{1/2}-2t^{5/2}+t^{9/2}\right)dt\)', 1), (r'\(\dfrac23-\dfrac47+\dfrac2{11}=\dfrac{64}{231}\)', 1)],
  model=r'With \(t=\sin x\): \(\displaystyle\int_0^1\sqrt t(1-t^2)^2dt=\int_0^1\left(t^{1/2}-2t^{5/2}+t^{9/2}\right)dt=\frac23-\frac47+\frac2{11}=\frac{64}{231}\).')
q('29a', 309, 'homogeneous', 3, r'Find the particular solution of \(\dfrac{dy}{dx}=\dfrac{x+y}x\), \(y(1)=0\).',
  scheme=[(r'\(y=vx\): \(x\dfrac{dv}{dx}=1\)', 1), (r'\(v=\log|x|+c\Rightarrow y=x\log|x|+cx\)', 1), (r'\(c=0\): \(y=x\log|x|\)', 1)],
  model=r'\(\dfrac{dy}{dx}=1+\dfrac yx\). With \(y=vx\): \(x\dfrac{dv}{dx}=1\), so \(v=\log|x|+c\) and \(y=x\log|x|+cx\). \(y(1)=0\) gives \(c=0\): \(y=x\log|x|\).')
q('29b', 309, 'separable', 3, r'Find the general solution of \(e^x\tan y\,dx+(1-e^x)\sec^2y\,dy=0\).',
  scheme=[(r'\(\dfrac{\sec^2y}{\tan y}dy=\dfrac{e^x}{e^x-1}dx\)', 1), (r'\(\log|\tan y|=\log|1-e^x|+\log C\)', 1.5), (r'\(\tan y=C(1-e^x)\)', 0.5)],
  model=r'Separate: \(\dfrac{\sec^2y}{\tan y}dy=\dfrac{e^x}{e^x-1}dx\). Integrate: \(\log|\tan y|=\log|e^x-1|+\log C\), so \(\tan y=C(1-e^x)\) (the sign goes into \(C\)).')
q(30, 312, 'corner-point', 3, r'Solve graphically: minimise \(z=-3x+4y\) subject to \(x+2y\le8\), \(3x+2y\le12\), \(x,y\ge0\).',
  scheme=[(r'Correct graph', 2), (r'Corners \((0,0),(4,0),(2,3),(0,4)\); min \(-12\) at \((4,0)\)', 1)],
  model=r'Corners: \((0,0)\): 0; \((4,0)\): \(-12\); \((2,3)\) (where \(x+2y=8\) meets \(3x+2y=12\)): 6; \((0,4)\): 16. Minimum \(-12\) at \(x=4\), \(y=0\).')
q(31, 313, 'random-variable', 3, r'From 30 bulbs including 6 defective, 2 bulbs are drawn one by one with replacement. Find the probability distribution of the number of defective bulbs, and its mean.',
  scheme=[(r'\(P(\text{defective})=\dfrac15\), \(X=0,1,2\)', 1), (r'\(\dfrac{16}{25},\dfrac8{25},\dfrac1{25}\)', 1.5), (r'Mean \(\dfrac25\)', 0.5)],
  model=r'Each draw is defective with probability \(\frac15\). \(P(X=0)=\frac{16}{25}\), \(P(X=1)=2\cdot\frac15\cdot\frac45=\frac8{25}\), \(P(X=2)=\frac1{25}\). Mean \(=\dfrac{8+2}{25}=\dfrac25\).')

# Section D
q(32, 304, 'linear-system', 5, r'Find the inverse of \(A=\begin{bmatrix}1&-1&2\\0&2&-3\\3&-2&4\end{bmatrix}\) and use it to solve \(x-y+2z=1\), \(2y-3z=1\), \(3x-2y+4z=3\).',
  scheme=[(r'\(|A|=-1\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}2&0&-1\\-9&-2&3\\-6&-1&2\end{bmatrix}\)', 1.5), (r'\(A^{-1}=\begin{bmatrix}-2&0&1\\9&2&-3\\6&1&-2\end{bmatrix}\)', 0.5), (r'\(X=A^{-1}B\)', 1), (r'\(x=1,\ y=2,\ z=1\)', 1)],
  model=r'\(|A|=1(8-6)+1(0+9)+2(0-6)=-1\). \(A^{-1}=\begin{bmatrix}-2&0&1\\9&2&-3\\6&1&-2\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}1\\1\\3\end{bmatrix}=\begin{bmatrix}1\\2\\1\end{bmatrix}\): \(x=1\), \(y=2\), \(z=1\).')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the region bounded by the parabola \(y^2=4ax\) and its latus rectum.',
  scheme=[(r'Figure; latus rectum \(x=a\)', 1.5), (r'Area \(=2\displaystyle\int_0^a2\sqrt{ax}\,dx\)', 1.5), (r'\(4\sqrt a\cdot\dfrac23a^{3/2}\)', 1), (r'\(\dfrac83a^2\)', 1)],
  model=r'The latus rectum is \(x=a\). By symmetry, area \(=2\displaystyle\int_0^a2\sqrt a\sqrt x\,dx=4\sqrt a\cdot\frac23a^{3/2}=\frac83a^2\) sq units.')
q('34a', 301, 'equivalence', 5, r'On \(\mathbb N\times\mathbb N\), \((a,b)\,R\,(c,d)\) if \(ad(b+c)=bc(a+d)\). Show that \(R\) is an equivalence relation.',
  scheme=[(r'Reflexive: \(ab(b+a)=ba(a+b)\)', 1), (r'Symmetric', 1.5), (r'Transitive: \(\dfrac1c+\dfrac1b=\dfrac1d+\dfrac1a\) form', 2), (r'Conclusion', 0.5)],
  model=r'Divide by \(abcd\): \(ad(b+c)=bc(a+d)\iff\dfrac1c+\dfrac1b=\dfrac1d+\dfrac1a\iff\dfrac1a-\dfrac1b=\dfrac1c-\dfrac1d\). So \((a,b)R(c,d)\) exactly when \(g(a,b)=g(c,d)\), with \(g(a,b)=\frac1a-\frac1b\). Equality of \(g\) is reflexive, symmetric and transitive, so \(R\) is an equivalence relation.')
q('34b', 301, 'function-types', 5, r'\(f:\mathbb R-\left\{-\dfrac43\right\}\to\mathbb R\), \(f(x)=\dfrac{4x}{3x+4}\). Show that \(f\) is one-one. Is it onto?',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow16x_1=16x_2\)', 2), (r'\(x=\dfrac{4y}{4-3y}\), needs \(y\ne\dfrac43\)', 2), (r'Range \(\mathbb R-\{\frac43\}\ne\mathbb R\): not onto', 1)],
  model=r'One-one: \(4x_1(3x_2+4)=4x_2(3x_1+4)\) gives \(16x_1=16x_2\). Onto? Solving \(y=\dfrac{4x}{3x+4}\): \(x=\dfrac{4y}{4-3y}\), which fails for \(y=\frac43\). So \(\frac43\) is never reached and \(f\) is not onto \(\mathbb R\).')
q('35a', 311, 'shortest-distance', 5, r'Show that the lines \(\dfrac{x-1}3=\dfrac{y+1}2=\dfrac{z-1}5\) and \(\dfrac{x+2}4=\dfrac{y-1}3=\dfrac{z+1}{-2}\) do not intersect.',
  scheme=[(r'\(\vec a_2-\vec a_1=-3\hat i+2\hat j-2\hat k\)', 1), (r'\(\vec b_1\times\vec b_2=-19\hat i+26\hat j+\hat k\)', 1.5), (r'SD \(=\dfrac{107}{\sqrt{1038}}\ne0\)', 2.5)],
  model=r'\(\vec b_1\times\vec b_2=\langle3,2,5\rangle\times\langle4,3,-2\rangle=\langle-19,26,1\rangle\). \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=\langle-3,2,-2\rangle\cdot\langle-19,26,1\rangle=57+52-2=107\). The shortest distance \(\dfrac{107}{\sqrt{1038}}\ne0\), so they do not meet.')
q('35b', 311, 'angle', 5, r'Find the angle between the lines \(2x=3y=-z\) and \(6x=-y=-4z\).',
  scheme=[(r'\(\dfrac x3=\dfrac y2=\dfrac z{-6}\) and \(\dfrac x2=\dfrac y{-12}=\dfrac z{-3}\)', 2), (r'\(\cos\theta=\dfrac{|6-24+18|}{7\sqrt{157}}=0\)', 2), (r'\(\theta=90°\)', 1)],
  model=r'Divide by 6 and 12: \(\dfrac x3=\dfrac y2=\dfrac z{-6}\) and \(\dfrac x2=\dfrac y{-12}=\dfrac z{-3}\). Dot product \(6-24+18=0\), so the lines are at 90°.')

# Section E
q(36, 305, 'continuity', 4, r'<b>One-sided derivatives.</b> \(f(x)=\begin{cases}|x-3|,&x\ge1\\\dfrac{x^2}4-\dfrac{3x}2+\dfrac{13}4,&x<1\end{cases}\). A function is differentiable at \(a\) if its left and right derivatives there exist and are equal.<br>(i) Find the RHD of \(f\) at \(x=1\). [1]<br>(ii) Find the LHD of \(f\) at \(x=1\). [1]<br>(iii)(a) Is \(f\) differentiable at \(x=1\)? [2]<br>OR (iii)(b) Find \(f\'(2)\) and \(f\'(-1)\). [2]'.replace("\\'", "'"),
  scheme=[(r'(i) \(\displaystyle\lim_{h\to0}\frac{(2-h)-2}h=-1\)', 1), (r'(ii) \(\displaystyle\lim_{h\to0}\frac{h^2+4h}{-4h}=-1\)', 1), (r"(iii)(a) Equal, so differentiable (or (b): \(f'(2)=-1\), \(f'(-1)=-2\))", 2)],
  model=r"\(f(1)=2\). (i) Near \(1^+\), \(f=3-x\): RHD \(=-1\). (ii) Left: \(\dfrac{\frac{(1-h)^2}4-\frac{3(1-h)}2+\frac{13}4-2}{-h}=\dfrac{h^2+4h}{-4h}\to-1\). (iii)(a) Both are \(-1\), so \(f\) is differentiable at 1. (iii)(b) For \(1\le x<3\), \(f=3-x\), so \(f'(2)=-1\); for \(x<1\), \(f'=\frac x2-\frac32\), so \(f'(-1)=-2\).")
q(37, 313, 'bayes', 4, r'<b>Construction job.</b> Because of a strike, the probability that many workers are absent is 0.65. If many are absent, the work is finished on time with probability 0.35; if all are present, with probability 0.80. \(E_1\): many absent, \(E_2\): all present, \(E\): finished on time.<br>(i) Find the probability that all workers are present. [1]<br>(ii) Find the probability that the work is finished on time. [1]<br>(iii)(a) Find the probability that many were absent, given the work was finished on time. [2]<br>OR (iii)(b) Find the probability that all were present, given the work was finished on time. [2]',
  scheme=[(r'(i) \(0.35\)', 1), (r'(ii) \(0.65(0.35)+0.35(0.8)=0.5075\)', 1), (r'(iii)(a) \(\dfrac{0.2275}{0.5075}=\dfrac{13}{29}\) (or (b): \(\dfrac{0.28}{0.5075}=\dfrac{16}{29}\))', 2)],
  model=r'(i) \(1-0.65=0.35\). (ii) \(0.2275+0.28=0.5075\). (iii)(a) \(\dfrac{0.2275}{0.5075}=\dfrac{13}{29}\approx0.45\). (iii)(b) \(\dfrac{0.28}{0.5075}=\dfrac{16}{29}\approx0.55\). (The board rounded (ii) to 0.51.)')
q(38, 306, 'maxima-minima', 4, r'<b>Garden fence.</b> A rectangular garden has a brick wall on one side and wire fencing on the other three, using 200 m of wire. \(x\) m is the side perpendicular to the wall and \(y\) m the side parallel to it.<br>(i) Write the relation for the wire used, and the area \(A(x)\). [2]<br>(ii) Find the maximum value of \(A(x)\). [2]',
  scheme=[(r'(i) \(2x+y=200\), \(A(x)=x(200-2x)\)', 2), (r"(ii) \(A'=200-4x=0\Rightarrow x=50\), \(A''<0\)", 1), (r'Max area 5000 m²', 1)],
  model=r"(i) Two sides of length \(x\) and one of length \(y\): \(2x+y=200\), so \(A(x)=x(200-2x)=200x-2x^2\). (ii) \(A'(x)=200-4x=0\) at \(x=50\), \(A''=-4<0\). Maximum \(A=50\times100=5000\) m².")
P.save()
