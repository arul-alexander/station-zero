from lib import Paper
P = Paper(2026, '65/2/1')
q = P.q

# Section A
q(1, 301, 'relation-types', 1, r'On \(A=\{1,2,3\}\), the relation \(R=\{(1,1),(2,2),(1,2)\}\) is',
  ['reflexive only', 'reflexive and transitive', 'symmetric and transitive', 'transitive only'], 'D',
  model=r'Not reflexive: \((3,3)\notin R\). Not symmetric: \((1,2)\in R\) but \((2,1)\notin R\). Transitive: every chain, e.g. \((1,1),(1,2)\), gives a pair already in \(R\).')
q(2, 303, 'operations', 1, r'\(A\) and \(B\) are square matrices of the same order. Which statements are always true?<br>(i) \((A+B)(A-B)=A^2-B^2\) (ii) \(AB=BA\) (iii) \((A+B)^2=A^2+AB+BA+B^2\) (iv) \(AB=O\Rightarrow A=O\) or \(B=O\)',
  ['only (i) and (iii)', 'only (ii) and (iii)', 'only (iii)', 'only (iii) and (iv)'], 'C',
  model=r'Matrix multiplication is not commutative, so (i) and (ii) can fail; (iv) fails for non-zero matrices with zero product. Expanding \((A+B)(A+B)\) always gives (iii).')
q(3, 303, 'transpose', 1, r'\(A=\begin{bmatrix}1&a&b\\-1&2&c\\0&5&3\end{bmatrix}\) is symmetric. Find \(3a+b+c\).', ['2', '6', '4', '0'], 'A',
  model=r'Symmetric means \(a_{ij}=a_{ji}\): \(a=-1\), \(b=0\), \(c=5\). So \(3a+b+c=-3+0+5=2\).')
q(4, 303, 'equality', 1, r"\(A=\begin{bmatrix}\cos x&-\sin x\\\sin x&\cos x\end{bmatrix}\) and \(A+A'=I\). Find \(x\in\left[0,\dfrac\pi2\right]\).",
  ['0', r'\(\dfrac\pi4\)', r'\(\dfrac\pi3\)', r'\(\dfrac\pi2\)'], 'C',
  model=r"\(A+A'=\begin{bmatrix}2\cos x&0\\0&2\cos x\end{bmatrix}=I\), so \(\cos x=\dfrac12\) and \(x=\dfrac\pi3\).")
q(5, 304, 'inverse', 1, r'For an invertible square matrix \(A\), \((3A)^{-1}=\)',
  [r'\(3A^{-1}\)', r'\(9A^{-1}\)', r'\(\dfrac13A^{-1}\)', r'\(\dfrac19A^{-1}\)'], 'C',
  model=r'\((kA)^{-1}=\dfrac1kA^{-1}\), since \((3A)\left(\dfrac13A^{-1}\right)=I\).')
q(6, 304, 'value', 1, r'\(\begin{vmatrix}-1&-2&5\\-2&a&-1\\0&4&2a\end{vmatrix}=-86\). Find the sum of all possible values of \(a\).', ['4', '5', '−4', '9'], 'C',
  model=r'Expanding along the first row: \(-1(2a^2+4)+2(-4a)+5(-8)=-2a^2-8a-44=-86\), so \(a^2+4a-21=0\). The sum of the roots is \(-4\) (the roots are 3 and \(-7\)).')
q(7, 305, 'implicit', 1, r'If \(e^{-x}+e^{-y}=2\), find \(\dfrac{dy}{dx}\).',
  [r'\(e^{x-y}\)', r'\(e^{y-x}\)', r'\(-e^{x-y}\)', r'\(-e^{y-x}\)'], 'D',
  model=r"\(-e^{-x}-e^{-y}y'=0\), so \(y'=-\dfrac{e^{-x}}{e^{-y}}=-e^{y-x}\).")
q(8, 306, 'maxima-minima', 1, r'For \(f(x)=x+\dfrac1x\) (\(x\ne0\)), which is true?',
  ['the local maximum value is 2', 'the local minimum value is −2', 'the local maximum value is −2', 'the local minimum value is less than the local maximum value'], 'C',
  model=r"\(f'(x)=1-\dfrac1{x^2}=0\) at \(x=\pm1\). \(f''(x)=\dfrac2{x^3}\): at \(x=-1\) it is negative, a local maximum of \(-2\); at \(x=1\) a local minimum of 2. (The minimum value is larger than the maximum value.)")
q(9, 307, 'definite', 1, r'\(\displaystyle\int_0^{2a}\frac{dx}{1+4x^2}=\frac\pi6\). Find \(a\).',
  [r'\(\dfrac{\sqrt3}4\)', r'\(\dfrac{\sqrt3}2\)', r'\(\sqrt3\)', r'\(2\sqrt3\)'], 'A',
  model=r'\(\displaystyle\int\frac{dx}{1+4x^2}=\frac12\tan^{-1}2x\). So \(\dfrac12\tan^{-1}4a=\dfrac\pi6\), \(4a=\tan\dfrac\pi3=\sqrt3\), \(a=\dfrac{\sqrt3}4\).')
q(10, 308, 'area-curve', 1, r'Which integral gives the area of the region bounded by \(y=x^2\) and the line \(y=16\)?',
  [r'\(\displaystyle\int_0^4x^2\,dx\)', r'\(2\displaystyle\int_0^4x^2\,dx\)', r'\(\displaystyle\int_0^{16}\sqrt y\,dy\)', r'\(2\displaystyle\int_0^{16}\sqrt y\,dy\)'], 'D',
  model=r'The region is symmetric about the \(y\)-axis. Slice horizontally: at height \(y\) the width on the right is \(x=\sqrt y\), so the area is \(2\displaystyle\int_0^{16}\sqrt y\,dy\) \(\left(=\dfrac{256}3\right)\).')
q(11, 309, 'separable', 1, r'The general solution of \(\dfrac{dy}{dx}=\dfrac{\sqrt y}{\sqrt x}\) is',
  [r'\(\log\sqrt y=\log\sqrt x+C\)', r'\(\sqrt y+\sqrt x=C\)', r'\(\sqrt y-\sqrt x=C\)', r'\(\log\sqrt y+\log\sqrt x=C\)'], 'C',
  model=r'\(\displaystyle\int\frac{dy}{\sqrt y}=\int\frac{dx}{\sqrt x}\) gives \(2\sqrt y=2\sqrt x+C\), i.e. \(\sqrt y-\sqrt x=C\).')
q(12, 309, 'linear', 1, r'The integrating factor of \(2x\dfrac{dy}{dx}-y=3\) is',
  [r'\(\sqrt x\)', r'\(\dfrac1{\sqrt x}\)', r'\(e^x\)', r'\(e^{-x}\)'], 'B',
  model=r'\(\dfrac{dy}{dx}-\dfrac{1}{2x}y=\dfrac3{2x}\). IF \(=e^{-\int\frac{dx}{2x}}=e^{-\frac12\log x}=\dfrac1{\sqrt x}\).')
q(13, 310, 'basics', 1, r'\(|\vec a|=5\) and \(-2\le\lambda\le1\). Find the sum of the greatest and smallest values of \(|\lambda\vec a|\).', ['−5', '5', '10', '15'], 'C',
  model=r'\(|\lambda\vec a|=5|\lambda|\), and \(|\lambda|\) runs from 0 (at \(\lambda=0\)) to 2 (at \(\lambda=-2\)). So the values run from 0 to 10, and the sum is 10.')
q(14, 310, 'basics', 1, r'A vector of magnitude 3 makes equal angles with the \(x\)- and \(y\)-axes and is perpendicular to the \(z\)-axis. It is',
  [r'\(\hat i+2\sqrt2\,\hat j\)', r'\(3\hat k\)', r'\(\dfrac{3\sqrt2}2\hat i+\dfrac{3\sqrt2}2\hat j\)', r'\(\sqrt3\hat i+\sqrt3\hat j+\sqrt3\hat k\)'], 'C',
  model=r'Perpendicular to the \(z\)-axis: no \(\hat k\) part. Equal angles with \(x\) and \(y\): equal components, so \(\dfrac{1}{\sqrt2}(\hat i+\hat j)\) times 3.')
q(15, 311, 'direction', 1, r'Find the direction cosines of the line \(\dfrac{2x-1}4=\dfrac{1-y}3=\dfrac{-z}6\).',
  ['2, −3, −6', r'\(\dfrac27,-\dfrac37,-\dfrac67\)', r'\(\dfrac27,-\dfrac37,\dfrac67\)', r'\(\dfrac4{\sqrt{61}},-\dfrac3{\sqrt{61}},-\dfrac6{\sqrt{61}}\)'], 'B',
  model=r'Standard form: \(\dfrac{x-\frac12}{2}=\dfrac{y-1}{-3}=\dfrac{z}{-6}\). Direction ratios \(2,-3,-6\), length \(\sqrt{4+9+36}=7\).')
q(16, 312, 'corner-point', 1, 'In a linear programming problem, the linear function to be maximised or minimised is called',
  ['a feasible function', 'an objective function', 'an optimal function', 'a constraint'], 'B',
  model=r'The linear function \(Z=ax+by\) being optimised is the objective function.')
q(17, 312, 'corner-point', 1, r'A feasible region (first quadrant) lies above the line through \((5,0)\) and \((0,5)\) and below the line through \((9,0)\) and \((0,3)\). Its non-trivial constraints are',
  [r'\(x+y\le5,\ x+3y\le9\)', r'\(x+y\le5,\ x+3y\ge9\)', r'\(x+y\ge5,\ x+3y\le9\)', r'\(x+y\ge5,\ 3x+y\le9\)'], 'C',
  model=r'The lines are \(x+y=5\) and \(x+3y=9\). Above the first means \(x+y\ge5\); below the second means \(x+3y\le9\).')
q(18, 313, 'conditional', 1, r"For events \(A\), \(B\) with \(P(A)\ne0\) and \(P(B)\ne1\), \(P(A'|B')=\)",
  [r'\(1-P(A|B)\)', r"\(1-P(A'|B)\)", r"\(\dfrac{1-P(A\cap B)}{P(B')}\)", r"\(\dfrac{1-P(A\cup B)}{P(B')}\)"], 'D',
  model=r"\(P(A'|B')=\dfrac{P(A'\cap B')}{P(B')}\) and \(A'\cap B'=(A\cup B)'\), so it is \(\dfrac{1-P(A\cup B)}{P(B')}\).")
q(19, 310, 'cross', 1, r'Assertion (A): For any vectors \(\vec a,\vec b\), \(|\vec a\times\vec b|^2+(\vec a\cdot\vec b)^2=|\vec a|^2|\vec b|^2\).<br>Reason (R): \(|\vec a\times\vec b|=(\vec a\cdot\vec b)\tan\theta\) for \(\theta\ne\dfrac\pi2\).',
  ans='B', ar=True,
  model=r'(A) is true: \(|\vec a|^2|\vec b|^2(\sin^2\theta+\cos^2\theta)\). (R) is also true, since \(|\vec a||\vec b|\sin\theta=|\vec a||\vec b|\cos\theta\tan\theta\), but (A) comes from \(\sin^2\theta+\cos^2\theta=1\), not from (R).')
q(20, 311, 'direction', 1, r'Assertion (A): A line can have direction cosines \(\langle1,1,1\rangle\).<br>Reason (R): \(\cos\theta=1\) is possible for \(\theta=0\).',
  ans='D', ar=True,
  model=r'(A) is false: direction cosines must satisfy \(l^2+m^2+n^2=1\), but \(1+1+1=3\). (R) is true.')

# Section B
q('21a', 301, 'function-types', 2, r'Is \(f:\mathbb R-\{3\}\to\mathbb R\), \(f(x)=\dfrac{x-2}{x-3}\), onto? Justify.',
  scheme=[(r'Solve \(y=\dfrac{x-2}{x-3}\): \(x=\dfrac{3y-2}{y-1}\)', 1), (r'\(y=1\) has no pre-image, so range \(=\mathbb R-\{1\}\ne\) codomain: not onto', 1)],
  model=r'From \(y=\dfrac{x-2}{x-3}\), \(x=\dfrac{3y-2}{y-1}\), which needs \(y\ne1\). So 1 is never reached (\(f(x)=1\) would need \(-2=-3\)). Range \(\mathbb R-\{1\}\ne\mathbb R\): \(f\) is not onto.')
q('21b', 301, 'function-types', 2, r'Is \(f:\mathbb Z\times\mathbb Z\to\mathbb Z\times\mathbb Z\), \(f(x,y)=(2y,3x)\), one-one? Justify.',
  scheme=[(r'\(f(x_1,y_1)=f(x_2,y_2)\Rightarrow(2y_1,3x_1)=(2y_2,3x_2)\)', 1), (r'\(\Rightarrow x_1=x_2,\ y_1=y_2\): injective', 1)],
  model=r'If \((2y_1,3x_1)=(2y_2,3x_2)\) then \(y_1=y_2\) and \(x_1=x_2\). So equal images come only from equal inputs: \(f\) is one-one.')
q(22, 305, 'parametric', 2, r'\(x=a\sin^3t\), \(y=b\cos^3t\). Find \(\dfrac{dy}{dx}\) at \(t=\dfrac\pi4\).',
  scheme=[(r'\(\dfrac{dx}{dt}=3a\sin^2t\cos t\), \(\dfrac{dy}{dt}=-3b\cos^2t\sin t\)', 1), (r'\(\dfrac{dy}{dx}=-\dfrac ba\cot t\)', 0.5), (r'At \(t=\dfrac\pi4\): \(-\dfrac ba\)', 0.5)],
  model=r'\(\dfrac{dy}{dx}=\dfrac{-3b\cos^2t\sin t}{3a\sin^2t\cos t}=-\dfrac ba\cot t\). At \(t=\dfrac\pi4\), \(\cot t=1\), so \(\dfrac{dy}{dx}=-\dfrac ba\).')
q('23a', 306, 'absolute-extrema', 2, r'Find the absolute maximum value of \(f(x)=\cos x+\sin^2x\) on \([0,\pi]\).',
  scheme=[(r"\(f'(x)=\sin x(2\cos x-1)\)", 1), (r'Critical point \(x=\dfrac\pi3\)', 0.5), (r'\(f(0)=1,\ f(\pi/3)=\dfrac54,\ f(\pi)=-1\); max \(\dfrac54\)', 0.5)],
  model=r"\(f'(x)=-\sin x+2\sin x\cos x=\sin x(2\cos x-1)\), zero at \(x=0,\pi\) and \(x=\dfrac\pi3\). \(f(0)=1\), \(f\left(\dfrac\pi3\right)=\dfrac12+\dfrac34=\dfrac54\), \(f(\pi)=-1\). Absolute maximum \(\dfrac54\).")
q('23b', 306, 'rate', 2, r'The volume of a solid hemisphere increases at a constant rate. Show that the rate of increase of its (total) surface area is inversely proportional to its radius.',
  scheme=[(r'\(V=\dfrac23\pi r^3\Rightarrow\dfrac{dV}{dt}=2\pi r^2\dfrac{dr}{dt}=C\)', 1), (r'\(S=3\pi r^2\Rightarrow\dfrac{dS}{dt}=6\pi r\dfrac{dr}{dt}=\dfrac{3C}r\)', 1)],
  model=r'\(\dfrac{dV}{dt}=2\pi r^2\dfrac{dr}{dt}=C\), so \(\dfrac{dr}{dt}=\dfrac C{2\pi r^2}\). Total surface area (curved plus base) \(S=2\pi r^2+\pi r^2=3\pi r^2\), so \(\dfrac{dS}{dt}=6\pi r\cdot\dfrac C{2\pi r^2}=\dfrac{3C}r\), which varies as \(\dfrac1r\).')
q(24, 310, 'basics', 2, r'In \(\triangle ABC\), \(\overrightarrow{AB}=\hat j+\hat k\) and \(\overrightarrow{AC}=3\hat i-\hat j+4\hat k\). Show that the median \(\overrightarrow{AD}=\dfrac{\overrightarrow{AB}+\overrightarrow{AC}}2\) (\(D\) the midpoint of \(BC\)), and find its length.',
  scheme=[(r'With \(A\) as origin, \(D\) has position vector \(\dfrac{\overrightarrow{AB}+\overrightarrow{AC}}2\)', 1), (r'\(\overrightarrow{AD}=\dfrac{3\hat i+5\hat k}2\)', 0.5), (r'\(|\overrightarrow{AD}|=\dfrac{\sqrt{34}}2\)', 0.5)],
  model=r'Take \(A\) as origin: \(B\) and \(C\) have position vectors \(\overrightarrow{AB}\), \(\overrightarrow{AC}\), and the midpoint \(D\) has \(\dfrac{\overrightarrow{AB}+\overrightarrow{AC}}2\). Here \(\overrightarrow{AD}=\dfrac{3\hat i+0\hat j+5\hat k}2\), length \(\dfrac{\sqrt{9+25}}2=\dfrac{\sqrt{34}}2\).')
q(25, 311, 'line', 2, r'Find the point on the line \(\vec r=-\hat j+3\hat k+\lambda(2\hat i-2\hat j+\hat k)\) whose coordinates add up to 3.',
  scheme=[(r'General point \((2\lambda,-2\lambda-1,\lambda+3)\); sum \(\lambda+2=3\Rightarrow\lambda=1\)', 1), (r'Point \((2,-3,4)\)', 1)],
  model=r'A general point is \((2\lambda,\,-1-2\lambda,\,3+\lambda)\). The sum is \(\lambda+2=3\), so \(\lambda=1\) and the point is \((2,-3,4)\).')

# Section C
q(26, 307, 'special', 3, r'Find \(\displaystyle\int\frac{x+2}{\sqrt{9x-x^2}}\,dx\).',
  scheme=[(r'\(x+2=-\dfrac12(9-2x)+\dfrac{13}2\)', 1), (r'\(-\dfrac12\cdot2\sqrt{9x-x^2}\) and \(\dfrac{13}2\displaystyle\int\frac{dx}{\sqrt{(9/2)^2-(x-9/2)^2}}\)', 1), (r'\(-\sqrt{9x-x^2}+\dfrac{13}2\sin^{-1}\dfrac{2x-9}9+C\)', 1)],
  model=r'Write \(x+2=A\dfrac{d}{dx}(9x-x^2)+B=A(9-2x)+B\): \(A=-\dfrac12,\ B=\dfrac{13}2\). The first part gives \(-\sqrt{9x-x^2}\). For the second, \(9x-x^2=\left(\dfrac92\right)^2-\left(x-\dfrac92\right)^2\), giving \(\dfrac{13}2\sin^{-1}\dfrac{2x-9}9\). Answer: \(-\sqrt{9x-x^2}+\dfrac{13}2\sin^{-1}\dfrac{2x-9}9+C\).')
q('27a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{\pi/12}^{5\pi/12}\frac{dx}{1+\sqrt{\cot x}}\).',
  scheme=[(r'\(I=\displaystyle\int\frac{\sqrt{\sin x}}{\sqrt{\sin x}+\sqrt{\cos x}}dx\)', 0.5), (r'Using \(\int_a^bf(x)dx=\int_a^bf(a+b-x)dx\): the cos form', 1), (r'Adding: \(2I=\displaystyle\int_{\pi/12}^{5\pi/12}dx=\dfrac\pi3\)', 1), (r'\(I=\dfrac\pi6\)', 0.5)],
  model=r'\(I=\displaystyle\int\frac{\sqrt{\sin x}}{\sqrt{\sin x}+\sqrt{\cos x}}dx\). Since \(a+b=\dfrac\pi2\), replacing \(x\) by \(\dfrac\pi2-x\) swaps sin and cos: \(I=\displaystyle\int\frac{\sqrt{\cos x}}{\sqrt{\cos x}+\sqrt{\sin x}}dx\). Adding, \(2I=\dfrac{5\pi}{12}-\dfrac{\pi}{12}=\dfrac\pi3\), so \(I=\dfrac\pi6\).')
q('27b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-\pi/6}^{\pi/2}(\sin|x|+\cos|x|)\,dx\).',
  scheme=[(r'Split at 0: \(\int_{-\pi/6}^0(-\sin x+\cos x)dx+\int_0^{\pi/2}(\sin x+\cos x)dx\)', 1), (r'\(\left(1-\dfrac{\sqrt3}2+\dfrac12\right)+2\)', 1), (r'\(\dfrac{7-\sqrt3}2\)', 1)],
  model=r'For \(x<0\), \(|x|=-x\): \(\sin|x|=-\sin x\), \(\cos|x|=\cos x\). \(\displaystyle\int_{-\pi/6}^0(\cos x-\sin x)dx=[\sin x+\cos x]_{-\pi/6}^0=1-\left(-\dfrac12+\dfrac{\sqrt3}2\right)\). \(\displaystyle\int_0^{\pi/2}(\sin x+\cos x)dx=2\). Total \(\dfrac{7-\sqrt3}2\).')
q(28, 307, 'substitution', 3, r'\(\dfrac{d}{dx}F(x)=\dfrac1{e^x+1}\) and \(F(0)=\log\dfrac12\). Find \(F(x)\).',
  scheme=[(r'\(F(x)=\displaystyle\int\frac{e^{-x}}{1+e^{-x}}dx\)', 1), (r'\(=-\log(1+e^{-x})+C\)', 1), (r'\(F(0)=-\log2+C=\log\dfrac12\Rightarrow C=0\)', 0.5), (r'\(F(x)=-\log(1+e^{-x})\)', 0.5)],
  model=r'Divide top and bottom by \(e^x\): \(\displaystyle\int\frac{e^{-x}}{1+e^{-x}}dx=-\log(1+e^{-x})+C\). \(F(0)=-\log2+C=\log\dfrac12\) gives \(C=0\). So \(F(x)=-\log(1+e^{-x})\) (equivalently \(x-\log(e^x+1)\)).')
q('29a', 309, 'homogeneous', 3, r'Solve \(x\dfrac{dy}{dx}=y-x\sin^2\left(\dfrac yx\right)\), given \(y(1)=\dfrac\pi6\).',
  scheme=[(r'Put \(y=vx\): \(v+x\dfrac{dv}{dx}=v-\sin^2v\)', 1), (r'\(-\displaystyle\int\csc^2v\,dv=\int\frac{dx}x\Rightarrow\cot v=\log|x|+C\)', 1), (r'\(C=\sqrt3\): \(\cot\dfrac yx=\log|x|+\sqrt3\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac yx-\sin^2\dfrac yx\). With \(y=vx\): \(x\dfrac{dv}{dx}=-\sin^2v\), so \(-\csc^2v\,dv=\dfrac{dx}x\) and \(\cot v=\log|x|+C\). At \(x=1\), \(v=\dfrac\pi6\): \(C=\cot\dfrac\pi6=\sqrt3\). Solution: \(\cot\dfrac yx=\log|x|+\sqrt3\).')
q('29b', 309, 'linear', 3, r'Find the general solution of \(y\log y\dfrac{dx}{dy}+x=\dfrac2y\).',
  scheme=[(r'\(\dfrac{dx}{dy}+\dfrac{x}{y\log y}=\dfrac2{y^2\log y}\)', 1), (r'IF \(=e^{\int\frac{dy}{y\log y}}=\log y\)', 1), (r'\(x\log y=\displaystyle\int\frac2{y^2}dy=-\frac2y+C\)', 1)],
  model=r'Linear in \(x\): \(\dfrac{dx}{dy}+\dfrac1{y\log y}x=\dfrac2{y^2\log y}\). IF \(=e^{\log(\log y)}=\log y\). Then \(x\log y=\displaystyle\int\frac{2}{y^2}dy=-\frac2y+C\).')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=10500x+9000y\) subject to \(x+y\le50\), \(2x+y\le80\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and feasible region', 1.5), (r'Corner points \(O(0,0),A(0,50),B(30,20),C(40,0)\) with \(Z\) values', 1), (r'Max \(Z=4{,}95{,}000\) at \((30,20)\)', 0.5)],
  model=r'The lines \(x+y=50\) and \(2x+y=80\) meet at \((30,20)\). Corner points and \(Z\): \(O(0,0)\): 0; \(A(0,50)\): 4,50,000; \(B(30,20)\): 3,15,000 + 1,80,000 = 4,95,000; \(C(40,0)\): 4,20,000. Maximum \(Z=4{,}95{,}000\) at \(x=30,\ y=20\).')
q('31a', 313, 'independent', 3, r'On a stormy day, a sniper is three times as likely to hit a target as to miss it. Two shots are fired. Find the probability that (i) the target is hit; (ii) at least one shot misses.',
  scheme=[(r'\(P(\text{miss})=\dfrac14,\ P(\text{hit})=\dfrac34\)', 1), (r'(i) \(1-\dfrac14\cdot\dfrac14=\dfrac{15}{16}\)', 1), (r'(ii) \(1-\dfrac34\cdot\dfrac34=\dfrac7{16}\)', 1)],
  model=r'\(p+3p=1\) gives miss \(=\dfrac14\), hit \(=\dfrac34\). (i) The target is hit unless both miss: \(1-\dfrac1{16}=\dfrac{15}{16}\). (ii) At least one miss is the complement of two hits: \(1-\dfrac9{16}=\dfrac7{16}\).')
q('31b', 313, 'conditional', 3, r'Mother, father and son stand in a random line for a photo. \(E\): the son is at one end; \(F\): the father is in the middle. Find \(P(E|F)\).',
  scheme=[(r'Six arrangements in all', 1), (r'\(P(E\cap F)=\dfrac26,\ P(F)=\dfrac26\)', 1), (r'\(P(E|F)=1\)', 1)],
  model=r'The 6 orders are MFS, MSF, FMS, FSM, SMF, SFM. Father in the middle: MFS and SFM, \(P(F)=\dfrac26\); in both the son is at an end, so \(P(E\cap F)=\dfrac26\) and \(P(E|F)=1\). (If the father is in the middle, the son must be at an end.)')

# Section D
q('32a', 304, 'linear-system', 5, r'\(P=\begin{bmatrix}1&-1&0\\2&3&4\\0&1&2\end{bmatrix}\), \(Q=\begin{bmatrix}2&2&-4\\-4&2&-4\\2&-1&5\end{bmatrix}\). Find \(QP\), and use it to solve \(x-y=3\), \(2x+3y+4z=17\), \(y+2z=7\).',
  scheme=[(r'\(QP=6I\)', 2), (r'\(P^{-1}=\dfrac16Q\)', 0.5), (r'System is \(PX=R\) with \(R=\begin{bmatrix}3\\17\\7\end{bmatrix}\)', 0.5), (r'\(X=\dfrac16QR\)', 0.5), (r'\(x=2,\ y=-1,\ z=4\)', 1.5)],
  model=r'Multiplying gives \(QP=\begin{bmatrix}6&0&0\\0&6&0\\0&0&6\end{bmatrix}=6I\), so \(P^{-1}=\dfrac16Q\). The system is \(PX=R\), \(R=\begin{bmatrix}3\\17\\7\end{bmatrix}\), so \(X=\dfrac16QR=\dfrac16\begin{bmatrix}12\\-6\\24\end{bmatrix}\): \(x=2,\ y=-1,\ z=4\).')
q('32b', 304, 'properties', 5, r'Find \(\Delta=\begin{vmatrix}1+x&1&1\\1&1+y&1\\1&1&1+z\end{vmatrix}\) in terms of \(x,y,z\). If \(\Delta=0\) and \(x,y,z\) are non-zero, show that \(x^{-1}+y^{-1}+z^{-1}=-1\).',
  scheme=[(r'Expansion', 2), (r'\(\Delta=xy+yz+zx+xyz\)', 1), (r'\(\Delta=0\Rightarrow xy+yz+zx=-xyz\)', 1), (r'Divide by \(xyz\): \(\dfrac1x+\dfrac1y+\dfrac1z=-1\)', 1)],
  model=r'\(\Delta=(1+x)[(1+y)(1+z)-1]-1[(1+z)-1]+1[1-(1+y)]=(1+x)(y+z+yz)-z-y=xy+yz+zx+xyz\). If \(\Delta=0\), \(xy+yz+zx=-xyz\); dividing by \(xyz\) gives \(\dfrac1z+\dfrac1x+\dfrac1y=-1\).')
q('33a', 306, 'increasing', 5, r'Find the intervals in which \(f(x)=\cot^{-1}(\sin x+\cos x)\), \(x\in(0,\pi)\), is increasing and decreasing.',
  scheme=[(r"\(f'(x)=\dfrac{\sin x-\cos x}{1+(\sin x+\cos x)^2}\)", 2), (r'Critical point \(x=\dfrac\pi4\)', 1), (r'Increasing on \(\left(\dfrac\pi4,\pi\right)\)', 1), (r'Decreasing on \(\left(0,\dfrac\pi4\right)\)', 1)],
  model=r"\(f'(x)=-\dfrac{\cos x-\sin x}{1+(\sin x+\cos x)^2}=\dfrac{\sin x-\cos x}{1+(\sin x+\cos x)^2}\). The denominator is positive, so the sign is that of \(\sin x-\cos x\): negative on \(\left(0,\dfrac\pi4\right)\) (decreasing), positive on \(\left(\dfrac\pi4,\pi\right)\) (increasing).")
q('33b', 306, 'maxima-minima', 5, r'A rectangle of perimeter 36 cm is turned about one of its sides to sweep out a cylinder. Find the dimensions that give the largest volume.',
  scheme=[(r'Sides \(x\) and \(18-x\); radius \(x\), height \(18-x\)', 1), (r'\(V=\pi x^2(18-x)\)', 1), (r"\(V'=\pi(36x-3x^2)\)", 0.5), (r'\(x=12\)', 1), (r"\(V''(12)=-36\pi<0\): maximum", 1), (r'12 cm by 6 cm', 0.5)],
  model=r"Let the sides be \(x\) and \(18-x\), turning about the side \(18-x\) so the radius is \(x\). \(V=\pi x^2(18-x)=\pi(18x^2-x^3)\). \(V'=\pi(36x-3x^2)=0\) gives \(x=12\); \(V''=\pi(36-6x)=-36\pi<0\) there. The rectangle is 12 cm by 6 cm (turned about the 6 cm side).")
q(34, 302, 'domain-range', 5, r'Find the domain of \(g(x)=\cos^{-1}(x^2-1)\), and the values of \(x\) for which \(g(x)=\dfrac\pi3\). Also give a range of \(\cos^{-1}x\) other than its principal branch.',
  scheme=[(r'\(-1\le x^2-1\le1\Rightarrow0\le x^2\le2\)', 1), (r'Domain \([-\sqrt2,\sqrt2]\)', 1), (r'\(x^2-1=\cos\dfrac\pi3=\dfrac12\)', 1), (r'\(x=\pm\sqrt{\dfrac32}\)', 1), (r'Another branch, e.g. \([\pi,2\pi]\) or \([-\pi,0]\)', 1)],
  model=r'Need \(-1\le x^2-1\le1\), i.e. \(0\le x^2\le2\): domain \([-\sqrt2,\sqrt2]\). \(g(x)=\dfrac\pi3\) means \(x^2-1=\dfrac12\), \(x=\pm\sqrt{\dfrac32}\). Other branches of \(\cos^{-1}\): \([\pi,2\pi]\), \([-\pi,0]\), and so on.')
q(35, 311, 'line', 5, r'The line through \(A(1,2,3)\) and \(B(5,8,11)\) meets the line \(\vec r=4\hat i+\hat j+\lambda(5\hat i+2\hat j+\hat k)\). Find the point of intersection, and the equation of the line through it perpendicular to both lines.',
  scheme=[(r'\(l_1:\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}4\)', 1), (r'General points on both lines', 0.5), (r'Equating: \(\mu=\lambda=-1\)', 1), (r'Point \((-1,-1,-1)\)', 0.5), (r'Direction \(\perp\) both: \((-5,18,-11)\)', 1), (r'\(\dfrac{x+1}{-5}=\dfrac{y+1}{18}=\dfrac{z+1}{-11}\)', 1)],
  model=r'\(l_1\): \((1+2\mu,\,2+3\mu,\,3+4\mu)\); \(l_2\): \((4+5\lambda,\,1+2\lambda,\,\lambda)\). Equating: \(2\mu-5\lambda=3\), \(3\mu-2\lambda=-1\), \(4\mu-\lambda=-3\), so \(\mu=\lambda=-1\) and the point is \((-1,-1,-1)\). A direction perpendicular to \((2,3,4)\) and \((5,2,1)\) is their cross product \((-5,18,-11)\). Line: \(\dfrac{x+1}{-5}=\dfrac{y+1}{18}=\dfrac{z+1}{-11}\), i.e. \(\vec r=-\hat i-\hat j-\hat k+\mu(-5\hat i+18\hat j-11\hat k)\).')

# Section E
q(36, 313, 'bayes', 4, r'<b>Smoking and lungs.</b> A study found that 170 in 1000 male smokers and 120 in 1000 female smokers develop lung problems. A colony has 50 smokers, 30 of them male. One of the 50 is chosen at random and tested.<br>(i) Find the probability that the person is female. [1]<br>(ii) If a man is chosen, find the probability that he has no lung problem. [1]<br>(iii)(a) The chosen person has lung problems. Find the probability that it is a woman. [2]<br>OR (iii)(b) The chosen person has no lung problem. Find the probability that it is a man. [2]',
  scheme=[(r'(i) \(\dfrac{20}{50}=\dfrac25\)', 1), (r'(ii) \(1-\dfrac{170}{1000}=\dfrac{83}{100}\)', 1), (r'(iii) Bayes: \(\dfrac{8}{25}\) (or (b): \(\dfrac{249}{425}\))', 2)],
  model=r"(i) 20 women out of 50: \(\dfrac25\). (ii) \(P(L'|M)=\dfrac{83}{100}\). (iii)(a) \(P(F|L)=\dfrac{\frac25\cdot\frac{12}{100}}{\frac35\cdot\frac{17}{100}+\frac25\cdot\frac{12}{100}}=\dfrac{24}{51+24}=\dfrac8{25}\). (iii)(b) \(P(M|L')=\dfrac{\frac35\cdot\frac{83}{100}}{\frac35\cdot\frac{83}{100}+\frac25\cdot\frac{88}{100}}=\dfrac{249}{249+176}=\dfrac{249}{425}\).")
q(37, 308, 'area-curve', 4, r'<b>Running track.</b> A track 3 m wide runs round an elliptical ground \(9x^2+16y^2=144\) (centre \(O\); the outer edge meets the axes 3 m beyond the ellipse).<br>(i) Write \(y\) as a function of \(x\) for the upper half of the ellipse. [1]<br>(ii) Integrate this function with respect to \(x\). [1]<br>(iii)(a) Find, by integration, the area of the ground inside the ellipse (excluding the track). [2]<br>OR (iii)(b) The outer edge meets the positive \(x\)- and \(y\)-axes at \(P\) and \(Q\). Give \(P\) and \(Q\), and find the area of triangle \(POQ\) by integration. [2]',
  scheme=[(r'(i) \(y=\dfrac34\sqrt{16-x^2}\)', 1), (r'(ii) \(\dfrac34\left[\dfrac x2\sqrt{16-x^2}+8\sin^{-1}\dfrac x4\right]+C\)', 1), (r'(iii)(a) \(4\displaystyle\int_0^4\dfrac34\sqrt{16-x^2}dx=12\pi\) m² (or (b): \(P(7,0),Q(0,6)\), area 21 m²)', 2)],
  model=r'(i) \(\dfrac{x^2}{16}+\dfrac{y^2}9=1\), so \(y=\dfrac34\sqrt{16-x^2}\). (ii) \(\dfrac34\left[\dfrac x2\sqrt{16-x^2}+8\sin^{-1}\dfrac x4\right]+C\). (iii)(a) Area \(=4\cdot\dfrac34\left[8\cdot\dfrac\pi2\right]=12\pi\) m². (iii)(b) \(P(7,0)\), \(Q(0,6)\); line \(PQ\): \(y=\dfrac67(7-x)\); area \(=\displaystyle\int_0^7\dfrac67(7-x)dx=21\) m².')
q(38, 305, 'continuity', 4, r"<b>Race track.</b> One track follows \(f(x)=\begin{cases}x^4-4x^2+4,&0\le x<3\\x^2+40,&x\ge3\end{cases}\)<br>(i) Find \(f\,'(x)\) for \(0<x<3\). [1]<br>(ii) Find \(f\,'(4)\). [1]<br>(iii)(a) Test \(f\) for continuity at \(x=3\). [2]<br>OR (iii)(b) Test \(f\) for differentiability at \(x=3\). [2]",
  scheme=[(r"(i) \(4x^3-8x\)", 1), (r"(ii) \(f'(4)=8\)", 1), (r'(iii)(a) LHL = RHL = \(f(3)=49\): continuous (or (b): LHD 84, RHD 6: not differentiable)', 2)],
  model=r"(i) \(f'(x)=4x^3-8x\). (ii) For \(x\ge3\), \(f'(x)=2x\), so \(f'(4)=8\). (iii)(a) \(\lim_{x\to3^-}(x^4-4x^2+4)=81-36+4=49\), \(\lim_{x\to3^+}(x^2+40)=49=f(3)\): continuous. (iii)(b) Left derivative \(4(27)-8(3)=84\), right derivative \(2(3)=6\); they differ, so \(f\) is not differentiable at 3.")
P.save()
