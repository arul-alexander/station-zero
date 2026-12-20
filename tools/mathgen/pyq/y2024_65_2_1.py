from lib import Paper
P = Paper(2024, '65/2/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'The sum of all the elements of a \(3\times3\) scalar matrix is 9. The product of all its elements is', ['0', '9', '27', '729'], 'A',
  model=r'A scalar matrix is \(kI\): the diagonal sum \(3k=9\) gives \(k=3\), and the six off-diagonal entries are 0. So the product of all nine entries is 0.')
q(2, 301, 'function-types', 1, r'\(f:\mathbb R^+\to[-5,\infty)\), \(f(x)=9x^2+6x-5\), where \(\mathbb R^+\) is the set of non-negative reals. Then \(f\) is',
  ['one-one only', 'onto only', 'bijective', 'neither one-one nor onto'], 'C',
  model=r"\(f(x)=(3x+1)^2-6\). For \(x\ge0\), \(3x+1\ge1\) and it grows, so \(f\) is one-one, starts at \(f(0)=-5\) and takes every value above it: onto \([-5,\infty)\). Bijective.")
q(3, 304, 'properties', 1, r'\(\begin{vmatrix}-a&b&c\\a&-b&c\\a&b&-c\end{vmatrix}=kabc\). Find \(k\).', ['0', '1', '2', '4'], 'D',
  model=r'Take \(a,b,c\) out of the columns: \(abc\begin{vmatrix}-1&1&1\\1&-1&1\\1&1&-1\end{vmatrix}=abc\,[-1(0)-1(-2)+1(2)]=4abc\).')
q(4, 305, 'continuity', 1, r'The number of points of discontinuity of \(f(x)=\begin{cases}|x|+3,&x\le-3\\-2x,&-3<x<3\\6x+2,&x\ge3\end{cases}\) is',
  ['0', '1', '2', 'infinite'], 'B',
  model=r'At \(x=-3\): \(|{-3}|+3=6\) and \(-2(-3)=6\), so \(f\) is continuous. At \(x=3\): left limit \(-6\), \(f(3)=20\), a break. Elsewhere each piece is continuous. One point. (The printed paper dropped the modulus in the first piece, which would give 2 breaks; the board key of 1 matches the NCERT function used here.)')
q(5, 306, 'increasing', 1, r'The function \(f(x)=x^3-3x^2+12x-18\) is',
  [r'strictly decreasing on \(\mathbb R\)', r'strictly increasing on \(\mathbb R\)', r'neither strictly increasing nor strictly decreasing on \(\mathbb R\)', r'strictly decreasing on \((-\infty,0)\)'], 'B',
  model=r"\(f'(x)=3x^2-6x+12=3[(x-1)^2+3]>0\) for all \(x\).")
q(6, 307, 'properties', 1, r'\(\displaystyle\int_0^{\pi/2}\frac{\sin x-\cos x}{1+\sin x\cos x}\,dx=\)',
  [r'\(\pi\)', '0', r'\(\displaystyle\int_0^{\pi/2}\frac{2\sin x}{1+\sin x\cos x}\,dx\)', r'\(\dfrac{\pi^2}4\)'], 'B',
  model=r'Replace \(x\) by \(\frac\pi2-x\): the integrand becomes its own negative while the integral is unchanged, so \(I=-I\) and \(I=0\).')
q(7, 309, 'homogeneous', 1, r'\(\dfrac{dy}{dx}=F(x,y)\) is NOT a homogeneous differential equation if \(F(x,y)\) is',
  [r'\(\cos x-\sin\left(\dfrac yx\right)\)', r'\(\dfrac yx\)', r'\(\dfrac{x^2+y^2}{xy}\)', r'\(\cos^2\left(\dfrac xy\right)\)'], 'A',
  model=r'The others depend only on \(\frac yx\) (degree 0). \(\cos x\) changes when \(x,y\) are both scaled by \(\lambda\), so (A) is not homogeneous.')
q(8, 310, 'dot', 1, r'For any two vectors \(\vec a\) and \(\vec b\), which statement is always true?',
  [r'\(\vec a\cdot\vec b\ge|\vec a||\vec b|\)', r'\(\vec a\cdot\vec b=|\vec a||\vec b|\)', r'\(\vec a\cdot\vec b\le|\vec a||\vec b|\)', r'\(\vec a\cdot\vec b<|\vec a||\vec b|\)'], 'C',
  model=r'\(\vec a\cdot\vec b=|\vec a||\vec b|\cos\theta\) and \(\cos\theta\le1\). Equality holds for parallel vectors, so (D) is not always true.')
q(9, 311, 'line', 1, r'The foot of the perpendicular from \((0,1,2)\) to the \(x\)-axis is', [r'\((1,0,0)\)', r'\((2,0,0)\)', r'\((\sqrt5,0,0)\)', r'\((0,0,0)\)'], 'D',
  model=r'The foot from \((x,y,z)\) to the \(x\)-axis is \((x,0,0)\). Here \(x=0\).')
q(10, 312, 'corner-point', 1, r'The common region determined by all the constraints of a linear programming problem is called',
  ['an unbounded region', 'an optimal region', 'a bounded region', 'a feasible region'], 'D',
  model='The set of points satisfying every constraint is the feasible region.')
q(11, 313, 'conditional', 1, r'\(E\) is an event of the sample space \(S\) of an experiment. Then \(P(S|E)=\)', [r'\(P(S\cap E)\)', r'\(P(E)\)', '1', '0'], 'C',
  model=r'\(P(S|E)=\dfrac{P(S\cap E)}{P(E)}=\dfrac{P(E)}{P(E)}=1\).')
q(12, 303, 'operations', 1, r'\(A=[a_{ij}]\) is a \(3\times3\) matrix with \(a_{ij}=i-3j\). Which statement is false?',
  [r'\(a_{11}<0\)', r'\(a_{12}+a_{21}=-6\)', r'\(a_{13}>a_{31}\)', r'\(a_{31}=0\)'], 'C',
  model=r'\(a_{11}=-2\), \(a_{12}+a_{21}=-5-1=-6\), \(a_{13}=-8\), \(a_{31}=0\). So \(a_{13}>a_{31}\) is false.')
q(13, 305, 'inverse-trig-derivative', 1, r'\(\dfrac{d}{dx}\tan^{-1}(x^2)=\)',
  [r'\(\dfrac x{1+x^4}\)', r'\(\dfrac{2x}{1+x^4}\)', r'\(-\dfrac{2x}{1+x^4}\)', r'\(\dfrac1{1+x^4}\)'], 'B',
  model=r'\(\dfrac1{1+(x^2)^2}\cdot2x\).')
q(14, 309, 'order-degree', 1, r"The degree of \((y'')^2+(y')^3=x\sin(y')\) is", ['1', '2', '3', 'not defined'], 'D',
  model=r"\(\sin(y')\) is not a polynomial in the derivatives, so the degree is not defined.")
q(15, 310, 'cross', 1, r'The unit vector perpendicular to both \(\hat i+\hat k\) and \(\hat i-\hat k\) is',
  [r'\(2\hat j\)', r'\(\hat j\)', r'\(\dfrac{\hat i-\hat k}{\sqrt2}\)', r'\(\dfrac{\hat i+\hat k}{\sqrt2}\)'], 'B',
  model=r'\((\hat i+\hat k)\times(\hat i-\hat k)=2\hat j\); its unit vector is \(\hat j\).')
q(16, 311, 'direction', 1, r'Direction ratios of a vector parallel to the line \(\dfrac{x-1}2=-y=\dfrac{2z+1}6\) are', ['2, −1, 6', '2, 1, 6', '2, 1, 3', '2, −1, 3'], 'D',
  model=r'Rewrite as \(\dfrac{x-1}2=\dfrac{y}{-1}=\dfrac{z+\frac12}3\).')
q(17, 303, 'operations', 1, r'\(F(x)=\begin{bmatrix}\cos x&-\sin x&0\\\sin x&\cos x&0\\0&0&1\end{bmatrix}\) and \([F(x)]^2=F(kx)\). Find \(k\).', ['1', '2', '0', '−2'], 'B',
  model=r'Multiplying gives entries \(\cos^2x-\sin^2x=\cos2x\) and \(2\sin x\cos x=\sin2x\), so \(F(x)^2=F(2x)\).')
q(18, 311, 'direction', 1, r'A line makes 30° with the positive \(x\)-axis and 120° with the positive \(y\)-axis. The angle it makes with the positive \(z\)-axis is', ['90°', '120°', '60°', '0°'], 'A',
  model=r'\(\cos^2\gamma=1-\frac34-\frac14=0\), so \(\gamma=90°\).')
q(19, 303, 'transpose', 1, r"Assertion (A): For any symmetric matrix \(A\), \(B'AB\) is a skew-symmetric matrix.<br>Reason (R): A square matrix \(P\) is skew-symmetric if \(P'=-P\).",
  ans='D', ar=True,
  model=r"\((B'AB)'=B'A'B=B'AB\), so it is symmetric, not skew-symmetric: (A) is false. (R) is the definition, so it is true.")
q(20, 310, 'cross', 1, r'Assertion (A): For two non-zero vectors \(\vec a\) and \(\vec b\), \(\vec a\cdot\vec b=\vec b\cdot\vec a\).<br>Reason (R): For two non-zero vectors \(\vec a\) and \(\vec b\), \(\vec a\times\vec b=\vec b\times\vec a\).',
  ans='C', ar=True,
  model=r'The dot product is commutative, but \(\vec a\times\vec b=-\vec b\times\vec a\). (A) true, (R) false.')

# Section B
q('21a', 302, 'principal-value', 2, r'Find \(\tan^{-1}\left(-\dfrac1{\sqrt3}\right)+\cot^{-1}\left(\dfrac1{\sqrt3}\right)+\tan^{-1}\left[\sin\left(-\dfrac\pi2\right)\right]\).',
  scheme=[(r'\(-\dfrac\pi6+\dfrac\pi3-\dfrac\pi4\)', 1.5), (r'\(-\dfrac\pi{12}\)', 0.5)],
  model=r'\(\tan^{-1}\left(-\frac1{\sqrt3}\right)=-\frac\pi6\), \(\cot^{-1}\frac1{\sqrt3}=\frac\pi3\), \(\tan^{-1}(-1)=-\frac\pi4\). Sum \(-\dfrac\pi{12}\).')
q('21b', 302, 'domain-range', 2, r'Find the domain and range of \(f(x)=\sin^{-1}(x^2-4)\).',
  scheme=[(r'\(-1\le x^2-4\le1\Rightarrow3\le x^2\le5\)', 1), (r'Domain \([-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\)', 0.5), (r'Range \(\left[-\dfrac\pi2,\dfrac\pi2\right]\)', 0.5)],
  model=r'Need \(-1\le x^2-4\le1\), i.e. \(3\le x^2\le5\): domain \([-\sqrt5,-\sqrt3]\cup[\sqrt3,\sqrt5]\). \(x^2-4\) covers all of \([-1,1]\), so the range is \(\left[-\dfrac\pi2,\dfrac\pi2\right]\).')
q('22a', 305, 'chain', 2, r"\(f(x)=|\tan2x|\). Find \(f'(x)\) at \(x=\dfrac\pi3\).",
  scheme=[(r'Near \(\dfrac\pi3\), \(\tan2x<0\): \(f(x)=-\tan2x\)', 0.5), (r"\(f'(x)=-2\sec^22x\)", 1), (r"\(f'\left(\dfrac\pi3\right)=-8\)", 0.5)],
  model=r"For \(\frac\pi4<x<\frac\pi2\), \(\tan2x<0\), so \(f(x)=-\tan2x\) and \(f'(x)=-2\sec^22x\). At \(x=\frac\pi3\), \(\sec\frac{2\pi}3=-2\): \(f'=-2(4)=-8\).")
q('22b', 305, 'inverse-trig-derivative', 2, r'If \(y=\csc(\cot^{-1}x)\), prove that \(\sqrt{1+x^2}\,\dfrac{dy}{dx}-x=0\).',
  scheme=[(r'\(y=\sqrt{1+x^2}\)', 0.5), (r'\(\dfrac{dy}{dx}=\dfrac x{\sqrt{1+x^2}}\)', 1), (r'Result', 0.5)],
  model=r'With \(\theta=\cot^{-1}x\in(0,\pi)\), \(\csc\theta=\sqrt{1+\cot^2\theta}=\sqrt{1+x^2}\). So \(\dfrac{dy}{dx}=\dfrac x{\sqrt{1+x^2}}\), and \(\sqrt{1+x^2}\,y\'-x=0\).'.replace("\\'", "'"))
q(23, 306, 'maxima-minima', 2, r'\(M\) and \(m\) are the local maximum and local minimum values of \(f(x)=x+\dfrac1x\) (\(x\ne0\)). Find \(M-m\).',
  scheme=[(r"\(f'(x)=1-\dfrac1{x^2}=0\Rightarrow x=\pm1\)", 0.5), (r"\(f''(-1)<0\): \(M=f(-1)=-2\)", 0.5), (r"\(f''(1)>0\): \(m=f(1)=2\)", 0.5), (r'\(M-m=-4\)', 0.5)],
  model=r"\(f'(x)=1-\dfrac1{x^2}\) vanishes at \(x=\pm1\); \(f''=\dfrac2{x^3}\). Local max \(f(-1)=-2\), local min \(f(1)=2\). \(M-m=-4\) (a local maximum can be below a local minimum).")
q(24, 307, 'substitution', 2, r'Find \(\displaystyle\int\frac{e^{4x}-1}{e^{4x}+1}\,dx\).',
  scheme=[(r'Divide by \(e^{2x}\): \(\displaystyle\int\frac{e^{2x}-e^{-2x}}{e^{2x}+e^{-2x}}dx\)', 1), (r'\(\dfrac12\log|e^{2x}+e^{-2x}|+C\)', 1)],
  model=r'Dividing by \(e^{2x}\), the numerator \(e^{2x}-e^{-2x}\) is half the derivative of the denominator \(e^{2x}+e^{-2x}\). Answer: \(\dfrac12\log\left(e^{2x}+e^{-2x}\right)+C\).')
q(25, 306, 'increasing', 2, r'Show that \(f(x)=e^x-e^{-x}+x-\tan^{-1}x\) is strictly increasing in its domain.',
  scheme=[(r"\(f'(x)=e^x+e^{-x}+1-\dfrac1{1+x^2}\)", 1), (r"\(=e^x+e^{-x}+\dfrac{x^2}{1+x^2}>0\) for all \(x\)", 1)],
  model=r"\(f'(x)=e^x+e^{-x}+1-\dfrac1{1+x^2}=e^x+e^{-x}+\dfrac{x^2}{1+x^2}\). The first two terms are positive and the last is non-negative, so \(f'>0\) on \(\mathbb R\).")

# Section C
q('26a', 305, 'parametric', 3, r'If \(x=e^{\cos3t}\) and \(y=e^{\sin3t}\), prove that \(\dfrac{dy}{dx}=-\dfrac{y\log x}{x\log y}\).',
  scheme=[(r'\(\dfrac{dx}{dt}=-3\sin3t\,e^{\cos3t}\)', 1), (r'\(\dfrac{dy}{dt}=3\cos3t\,e^{\sin3t}\)', 1), (r'Use \(\cos3t=\log x\), \(\sin3t=\log y\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac{3\cos3t\,e^{\sin3t}}{-3\sin3t\,e^{\cos3t}}=-\dfrac{y\cos3t}{x\sin3t}\). Since \(\cos3t=\log x\) and \(\sin3t=\log y\), this is \(-\dfrac{y\log x}{x\log y}\).')
q('26b', 305, 'chain', 3, r'Show that \(\dfrac{d}{dx}|x|=\dfrac{x}{|x|}\), \(x\ne0\).',
  scheme=[(r'\(|x|=\sqrt{x^2}\)', 1), (r'Chain rule: \(\dfrac1{2\sqrt{x^2}}\cdot2x\)', 1), (r'\(=\dfrac x{|x|}\)', 1)],
  model=r'\(|x|=\sqrt{x^2}\), so \(\dfrac{d}{dx}|x|=\dfrac{2x}{2\sqrt{x^2}}=\dfrac x{|x|}\) for \(x\ne0\).')
q('27a', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-2}^2\sqrt{\frac{2-x}{2+x}}\,dx\).',
  scheme=[(r'\(\displaystyle\int_{-2}^2\frac{2-x}{\sqrt{4-x^2}}dx\)', 0.5), (r'Split: even part and odd part (odd part 0)', 1), (r'\(4\displaystyle\int_0^2\frac{dx}{\sqrt{4-x^2}}=4\left[\sin^{-1}\frac x2\right]_0^2\)', 1), (r'\(2\pi\)', 0.5)],
  model=r'Multiply top and bottom by \(\sqrt{2-x}\): \(\displaystyle\int_{-2}^2\frac{2-x}{\sqrt{4-x^2}}dx\). \(\dfrac{x}{\sqrt{4-x^2}}\) is odd and integrates to 0. \(\displaystyle\int_{-2}^2\frac{2}{\sqrt{4-x^2}}dx=4\left[\sin^{-1}\frac x2\right]_0^2=2\pi\).')
q('27b', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{dx}{x\left[(\log x)^2-3\log x-4\right]}\).',
  scheme=[(r'\(t=\log x\), \(dt=\dfrac{dx}x\)', 0.5), (r'\(\displaystyle\int\frac{dt}{(t-\frac32)^2-(\frac52)^2}\)', 1), (r'\(\dfrac15\log\left|\dfrac{t-4}{t+1}\right|\)', 1), (r'\(\dfrac15\log\left|\dfrac{\log x-4}{\log x+1}\right|+C\)', 0.5)],
  model=r'With \(t=\log x\): \(\displaystyle\int\frac{dt}{(t-4)(t+1)}=\frac15\int\left(\frac1{t-4}-\frac1{t+1}\right)dt=\frac15\log\left|\frac{\log x-4}{\log x+1}\right|+C\).')
q('28a', 309, 'homogeneous', 3, r'Find the particular solution of \(2xy+y^2-2x^2\dfrac{dy}{dx}=0\), given \(y=2\) when \(x=1\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac yx+\dfrac{y^2}{2x^2}\); put \(y=vx\)', 1), (r'\(\displaystyle\int\frac{2dv}{v^2}=\int\frac{dx}x\Rightarrow-\frac{2x}y=\log|x|+C\)', 1), (r'\(C=-1\): \(y=\dfrac{2x}{1-\log|x|}\)', 1)],
  model=r'\(\dfrac{dy}{dx}=\dfrac yx+\dfrac12\left(\dfrac yx\right)^2\). With \(y=vx\): \(x\dfrac{dv}{dx}=\dfrac{v^2}2\), so \(-\dfrac2v=\log|x|+C\), i.e. \(-\dfrac{2x}y=\log|x|+C\). At \((1,2)\): \(C=-1\). So \(y=\dfrac{2x}{1-\log|x|}\).')
q('28b', 309, 'linear', 3, r'Find the general solution of \(y\,dx=(x+2y^2)\,dy\).',
  scheme=[(r'\(\dfrac{dx}{dy}-\dfrac xy=2y\)', 1), (r'IF \(=\dfrac1y\)', 1), (r'\(\dfrac xy=2y+C\Rightarrow x=2y^2+Cy\)', 1)],
  model=r'As a linear equation in \(x\): \(\dfrac{dx}{dy}-\dfrac1yx=2y\). IF \(=e^{-\log y}=\dfrac1y\). \(\dfrac xy=\displaystyle\int2\,dy=2y+C\), so \(x=2y^2+Cy\).')
q(29, 310, 'dot', 3, r'The vertices of \(\triangle ABC\) have position vectors \(A(2\hat i-\hat j+\hat k)\), \(B(\hat i-3\hat j-5\hat k)\), \(C(3\hat i-4\hat j-4\hat k)\). Find all the angles of the triangle.',
  scheme=[(r'\(\cos A=\dfrac{\overrightarrow{AB}\cdot\overrightarrow{AC}}{|AB||AC|}=\dfrac{\sqrt{35}}{\sqrt{41}}\)', 1), (r'\(\cos B=\dfrac{\sqrt6}{\sqrt{41}}\)', 1), (r'\(\cos C=0\Rightarrow C=\dfrac\pi2\)', 1)],
  model=r'\(\overrightarrow{AB}=-\hat i-2\hat j-6\hat k\), \(\overrightarrow{AC}=\hat i-3\hat j-5\hat k\), \(\overrightarrow{BC}=2\hat i-\hat j+\hat k\). \(\cos A=\dfrac{35}{\sqrt{41}\sqrt{35}}=\sqrt{\dfrac{35}{41}}\), \(\cos B=\dfrac{\overrightarrow{BA}\cdot\overrightarrow{BC}}{\sqrt{41}\sqrt6}=\sqrt{\dfrac6{41}}\), \(\overrightarrow{CB}\cdot\overrightarrow{CA}=0\) so \(C=90°\). \(A=\cos^{-1}\sqrt{\frac{35}{41}}\), \(B=\cos^{-1}\sqrt{\frac6{41}}\).')
q(30, 313, 'random-variable', 3, r'A pair of dice is thrown. \(X\) is the absolute difference of the two numbers. Find the probability distribution of \(X\).',
  scheme=[(r'\(X=0,1,2,3,4,5\)', 0.5), (r'\(\dfrac6{36},\dfrac{10}{36},\dfrac8{36},\dfrac6{36},\dfrac4{36},\dfrac2{36}\)', 2.5)],
  model=r'Counting the 36 outcomes: difference 0 in 6, 1 in 10, 2 in 8, 3 in 6, 4 in 4, 5 in 2. So \(P(X)=\dfrac16,\dfrac5{18},\dfrac29,\dfrac16,\dfrac19,\dfrac1{18}\) for \(X=0,\dots,5\).')
q(31, 307, 'parts', 3, r'Find \(\displaystyle\int x^2\sin^{-1}\left(x^{3/2}\right)dx\).',
  scheme=[(r'\(t=x^{3/2}\): \(\dfrac23\displaystyle\int t\sin^{-1}t\,dt\)', 1), (r'By parts: \(\dfrac23\left[\dfrac{t^2}2\sin^{-1}t-\displaystyle\int\frac{t^2}{2\sqrt{1-t^2}}dt\right]\)', 1), (r'\(\dfrac13\left[x^3\sin^{-1}x^{3/2}+\dfrac{x^{3/2}}2\sqrt{1-x^3}-\dfrac12\sin^{-1}x^{3/2}\right]+C\)', 1)],
  model=r'With \(t=x^{3/2}\), \(x^2dx=\dfrac23t\,dt\). \(\displaystyle\int t\sin^{-1}t\,dt=\frac{t^2}2\sin^{-1}t-\frac12\int\frac{t^2}{\sqrt{1-t^2}}dt\) and \(\displaystyle\int\frac{t^2}{\sqrt{1-t^2}}dt=\frac12\sin^{-1}t-\frac t2\sqrt{1-t^2}\). Result: \(\dfrac13\left[\left(x^3-\dfrac12\right)\sin^{-1}x^{3/2}+\dfrac{x^{3/2}}2\sqrt{1-x^3}\right]+C\).')

# Section D
q('32a', 301, 'function-types', 5, r'Show that \(f:\mathbb R\to\mathbb R\), \(f(x)=\dfrac{2x}{1+x^2}\) is neither one-one nor onto. Find a set \(A\) for which \(f:\mathbb R\to A\) is onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow(x_1-x_2)(1-x_1x_2)=0\); e.g. \(f(2)=f(\frac12)\): not one-one', 2), (r'\(yx^2-2x+y=0\) real \(\Rightarrow-1\le y\le1\): range \([-1,1]\ne\mathbb R\), not onto', 2), (r'\(A=[-1,1]\)', 1)],
  model=r'\(f(x_1)=f(x_2)\) gives \((x_1-x_2)(1-x_1x_2)=0\), so any \(x_1x_2=1\) pair collides: \(f(2)=f\left(\frac12\right)=\frac45\). Not one-one. For \(y\ne0\), \(yx^2-2x+y=0\) has a real root only if \(4-4y^2\ge0\): the range is \([-1,1]\), so it is not onto \(\mathbb R\). Taking \(A=[-1,1]\) makes it onto.')
q('32b', 301, 'equivalence', 5, r'On \(\mathbb N\times\mathbb N\), \((a,b)\,R\,(c,d)\iff a-c=b-d\). Show that \(R\) is an equivalence relation.',
  scheme=[(r'Reflexive: \(a-a=b-b\)', 1.5), (r'Symmetric: \(c-a=d-b\)', 1.5), (r'Transitive: add the two equations', 2)],
  model=r'Reflexive: \(a-a=0=b-b\). Symmetric: \(a-c=b-d\Rightarrow c-a=d-b\). Transitive: \(a-c=b-d\) and \(c-e=d-f\) add to \(a-e=b-f\). So \(R\) is an equivalence relation.')
q(33, 311, 'line', 5, r'Find the equation of the line that bisects the segment joining \(A(2,3,4)\) and \(B(4,5,8)\) and is perpendicular to the lines \(\dfrac{x-8}3=\dfrac{y+19}{-16}=\dfrac{z-10}7\) and \(\dfrac{x-15}3=\dfrac{y-29}8=\dfrac{z-5}{-5}\).',
  scheme=[(r'\(3a-16b+7c=0\) and \(3a+8b-5c=0\)', 2), (r'\(a:b:c=2:3:6\)', 1.5), (r'Midpoint \((3,4,6)\)', 1), (r'\(\dfrac{x-3}2=\dfrac{y-4}3=\dfrac{z-6}6\)', 0.5)],
  model=r'The direction is \(\langle3,-16,7\rangle\times\langle3,8,-5\rangle=\langle24,36,72\rangle\propto\langle2,3,6\rangle\). It passes through the midpoint \((3,4,6)\): \(\dfrac{x-3}2=\dfrac{y-4}3=\dfrac{z-6}6\).')
q('34a', 304, 'linear-system', 5, r'Using matrices, solve \(\dfrac2x+\dfrac3y+\dfrac{10}z=4\), \(\dfrac4x-\dfrac6y+\dfrac5z=1\), \(\dfrac6x+\dfrac9y-\dfrac{20}z=2\) (\(x,y,z\ne0\)).',
  scheme=[(r'\(A=\begin{bmatrix}2&3&10\\4&-6&5\\6&9&-20\end{bmatrix}\), unknowns \(\frac1x,\frac1y,\frac1z\)', 1), (r'\(|A|=1200\)', 0.5), (r'\(\operatorname{adj}A=\begin{bmatrix}75&150&75\\110&-100&30\\72&0&-24\end{bmatrix}\)', 2), (r'\(\frac1x=\frac12,\ \frac1y=\frac13,\ \frac1z=\frac15\)', 1), (r'\(x=2,\ y=3,\ z=5\)', 0.5)],
  model=r'Let \(u=\frac1x,v=\frac1y,w=\frac1z\). \(|A|=1200\), \(A^{-1}=\dfrac1{1200}\begin{bmatrix}75&150&75\\110&-100&30\\72&0&-24\end{bmatrix}\). \(A^{-1}\begin{bmatrix}4\\1\\2\end{bmatrix}=\dfrac1{1200}\begin{bmatrix}600\\400\\240\end{bmatrix}\), so \(u=\frac12,v=\frac13,w=\frac15\): \(x=2,y=3,z=5\).')
q('34b', 304, 'inverse', 5, r"If \(A=\begin{bmatrix}1&\cot x\\-\cot x&1\end{bmatrix}\), show that \(A'A^{-1}=\begin{bmatrix}-\cos2x&-\sin2x\\\sin2x&-\cos2x\end{bmatrix}\).",
  scheme=[(r'\(|A|=\csc^2x\)', 1), (r'\(A^{-1}=\sin^2x\begin{bmatrix}1&-\cot x\\\cot x&1\end{bmatrix}\)', 1.5), (r"\(A'=\begin{bmatrix}1&-\cot x\\\cot x&1\end{bmatrix}\)", 0.5), (r'Product and simplify with double-angle formulas', 2)],
  model=r"\(|A|=1+\cot^2x=\csc^2x\) and \(A^{-1}=\sin^2x\begin{bmatrix}1&-\cot x\\\cot x&1\end{bmatrix}=A'\sin^2x\). \(A'A^{-1}=\sin^2x\begin{bmatrix}1-\cot^2x&-2\cot x\\2\cot x&1-\cot^2x\end{bmatrix}=\begin{bmatrix}\sin^2x-\cos^2x&-2\sin x\cos x\\2\sin x\cos x&\sin^2x-\cos^2x\end{bmatrix}\), which is \(\begin{bmatrix}-\cos2x&-\sin2x\\\sin2x&-\cos2x\end{bmatrix}\).")
q(35, 308, 'area-curve', 5, r'\(A_1\) is the area bounded by \(y^2=4x\), \(x=1\) and the \(x\)-axis in the first quadrant. \(A_2\) is the area bounded by \(y^2=4x\) and \(x=4\). Find \(A_1:A_2\).',
  scheme=[(r'Figure', 1), (r'\(A_1=\displaystyle\int_0^12\sqrt x\,dx=\frac43\)', 1.5), (r'\(A_2=2\displaystyle\int_0^42\sqrt x\,dx=\frac{64}3\)', 1.5), (r'\(1:16\)', 1)],
  model=r'\(A_1=\displaystyle\int_0^12\sqrt x\,dx=\frac43\). \(A_2\) lies on both sides of the \(x\)-axis: \(2\displaystyle\int_0^42\sqrt x\,dx=2\cdot\frac43\cdot8=\frac{64}3\). Ratio \(1:16\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Fuel and speed.</b> Under some conditions the fuel consumption \(F\) (litres per 100 km) at speed \(V\) (km/h) is \(F=\dfrac{V^2}{500}-\dfrac V4+14\).<br>(i) Find \(F\) when \(V=40\) km/h. [1]<br>(ii) Find \(\dfrac{dF}{dV}\). [1]<br>(iii)(a) Find the speed at which \(F\) is least. [2]<br>OR (iii)(b) Find the fuel needed to travel 600 km at the speed where \(\dfrac{dF}{dV}=-0.01\). [2]',
  scheme=[(r'(i) \(F=\dfrac{36}5\) L/100 km', 1), (r'(ii) \(\dfrac V{250}-\dfrac14\)', 1), (r'(iii)(a) \(V=62.5\) km/h, \(F\'\'=\dfrac1{250}>0\) (or (b): \(V=60\), \(F=6.2\), 37.2 L)'.replace("\\'", "'"), 2)],
  model=r"(i) \(\dfrac{1600}{500}-10+14=7.2\) L/100 km. (ii) \(\dfrac{dF}{dV}=\dfrac V{250}-\dfrac14\). (iii)(a) Zero at \(V=62.5\) km/h, and \(F''=\dfrac1{250}>0\), so this is the minimum. (iii)(b) \(\dfrac V{250}-\dfrac14=-\dfrac1{100}\) gives \(V=60\); \(F=7.2-15+14=6.2\) L per 100 km, so 600 km needs \(6\times6.2=37.2\) L.")
q(37, 312, 'corner-point', 4, r'<b>Balanced diet.</b> A dietician mixes food X (\(x\) kg at ₹16/kg) and food Y (\(y\) kg at ₹20/kg). The feasible region (unbounded) lies on or above the lines \(x+2y=10\), \(x+y=6\) and \(3x+y=8\) in the first quadrant, with corners \((10,0)\), \((2,4)\), \((1,5)\) and \((0,8)\).<br>(i) Write all the constraints that determine this region. [2]<br>(ii) Minimise \(Z=16x+20y\): find \(x\), \(y\) and the minimum cost, assuming the minimum exists. [2]',
  scheme=[(r'(i) \(x+2y\ge10,\ x+y\ge6,\ 3x+y\ge8,\ x,y\ge0\)', 2), (r'(ii) \(Z\): 160, 112, 116, 160', 1), (r'Minimum ₹112 at \(x=2,\ y=4\)', 1)],
  model=r'(i) \(x+2y\ge10\), \(x+y\ge6\), \(3x+y\ge8\), \(x\ge0\), \(y\ge0\). (ii) \(Z(10,0)=160\), \(Z(2,4)=112\), \(Z(1,5)=116\), \(Z(0,8)=160\). Minimum ₹112 at \(x=2\) kg, \(y=4\) kg. (Check: \(16x+20y<112\) has no point in the region, so the minimum does exist.)')
q(38, 313, 'bayes', 4, r'<b>Air travel.</b> The probability of an airplane crash is 0.00001%. After a crash there is a 95% chance of survivors; with no crash all travellers survive. \(E_1\): crash, \(E_2\): no crash, \(A\): passengers survive.<br>(i) Find the probability that the plane does not crash. [1]<br>(ii) Find \(P(A|E_1)+P(A|E_2)\). [1]<br>(iii)(a) Find \(P(A)\). [2]<br>OR (iii)(b) Find \(P(E_2|A)\). [2]',
  scheme=[(r'(i) \(0.9999999\)', 1), (r'(ii) \(0.95+1=\dfrac{195}{100}\)', 1), (r'(iii)(a) \(P(A)=\dfrac{999999995}{10^9}\) (or (b): \(\dfrac{999999900}{999999995}\))', 2)],
  model=r'\(P(E_1)=0.00001\%=10^{-7}\). (i) \(P(E_2)=1-10^{-7}=0.9999999\). (ii) \(0.95+1=1.95\). (iii)(a) \(P(A)=10^{-7}(0.95)+0.9999999(1)=0.999999995\). (iii)(b) \(P(E_2|A)=\dfrac{0.9999999}{0.999999995}=\dfrac{999999900}{999999995}\).')
P.save()
