from lib import Paper
P = Paper(2025, '65/7/1')
q = P.q

# Section A
q(1, 302, 'domain-range', 1, r'A graph is defined for all real \(x\), passes through the origin, rises steadily, and approaches the lines \(y=\dfrac\pi2\) and \(y=-\dfrac\pi2\) as \(x\to\infty\) and \(x\to-\infty\). It is the graph of',
  [r'\(y=\tan^{-1}x\)', r'\(y=\csc^{-1}x\)', r'\(y=\cot^{-1}x\)', r'\(y=\sec^{-1}x\)'], 'A',
  model=r'\(\tan^{-1}\) has domain \(\mathbb R\), range \(\left(-\frac\pi2,\frac\pi2\right)\) and \(\tan^{-1}0=0\).')
q(2, 302, 'domain-range', 1, r'The domain of \(f(x)=\cos^{-1}x+\sin x\) is', [r'\(\mathbb R\)', r'\((-1,1)\)', r'\([-1,1]\)', r'\(\emptyset\)'], 'C',
  model=r'\(\sin x\) is defined everywhere; \(\cos^{-1}x\) needs \(-1\le x\le1\). The domain of the sum is the common part, \([-1,1]\).')
q(3, 303, 'operations', 1, r'How many \(3\times3\) matrices have every entry equal to \(\sqrt2\) or \(\sqrt3\)?', ['9', '512', '615', '64'], 'B',
  model=r'9 entries, each with 2 choices: \(2^9=512\).')
q(4, 303, 'transpose', 1, r'\(A=\begin{bmatrix}\sqrt3&0&0\\0&\sqrt2&0\\0&0&\sqrt5\end{bmatrix}\) is a/an',
  ['scalar matrix', 'identity matrix', 'null matrix', 'symmetric matrix'], 'D',
  model=r'A diagonal matrix equals its transpose, so it is symmetric; the diagonal entries are unequal, so it is not scalar.')
q(5, 304, 'properties', 1, r'\(A\), \(B\) are square matrices of order 3 with \(|A|=3\) and \(|B|=5\). Then \(|2AB|=\)', ['30', '120', '15', '225'], 'B',
  model=r'\(|2AB|=2^3|A||B|=8\times15=120\).')
q(6, 304, 'properties', 1, r'\(A\) is a square matrix of order 3 with \(|A|=5\). Then \(|\operatorname{adj}A|=\)', ['5', '125', '25', '−5'], 'C',
  model=r'\(|\operatorname{adj}A|=|A|^{n-1}=5^2=25\).')
q(7, 303, 'equality', 1, r'\(\begin{bmatrix}2x-1&3x\\0&y^2-1\end{bmatrix}=\begin{bmatrix}x+3&12\\0&35\end{bmatrix}\). Find \(x-y\).',
  ['2 or 10', '−2 or 10', '2 or −10', '−2 or −10'], 'B',
  model=r'\(3x=12\) gives \(x=4\) (and \(2x-1=x+3\) checks). \(y^2=36\), \(y=\pm6\). So \(x-y=-2\) or \(10\).')
q(8, 305, 'continuity', 1, r'\(f(x)=\begin{cases}1,&x\le3\\ax+b,&3<x<5\\7,&x\ge5\end{cases}\) is continuous on \(\mathbb R\). Find \(a\) and \(b\).',
  [r'\(a=3,\ b=-8\)', r'\(a=3,\ b=8\)', r'\(a=-3,\ b=-8\)', r'\(a=-3,\ b=8\)'], 'A',
  model=r'\(3a+b=1\) and \(5a+b=7\) give \(a=3\), \(b=-8\).')
q(9, 305, 'chain', 1, r'If \(f(x)=-2x^8\), which is correct?',
  [r"\(f'\left(\frac12\right)=f'\left(-\frac12\right)\)", r"\(f'\left(\frac12\right)=-f'\left(-\frac12\right)\)", r"\(-f'\left(\frac12\right)=f\left(-\frac12\right)\)", r"\(f\left(\frac12\right)=-f\left(-\frac12\right)\)"], 'B',
  model=r"\(f'(x)=-16x^7\) is an odd function, so \(f'\left(\frac12\right)=-f'\left(-\frac12\right)\).")
q(10, 306, 'rate', 1, r'A ball has diameter \(\dfrac52(3x+1)\). Find the rate of change of its volume with respect to \(x\) when \(x=1\).',
  [r'\(225\pi\)', r'\(300\pi\)', r'\(375\pi\)', r'\(125\pi\)'], 'C',
  model=r'\(r=\dfrac54(3x+1)\), \(V=\dfrac43\pi r^3\). \(\dfrac{dV}{dx}=4\pi r^2\cdot\dfrac{dr}{dx}=4\pi r^2\cdot\dfrac{15}4\). At \(x=1\), \(r=5\): \(4\pi(25)\dfrac{15}4=375\pi\).')
q(11, 306, 'increasing', 1, r'\(f:\mathbb R\to\mathbb R\), \(f(x)=2x-\sin x\). Then \(f\) is',
  ['a decreasing function', 'an increasing function', r'maximum at \(x=\dfrac\pi2\)', r'maximum at \(x=0\)'], 'B',
  model=r"\(f'(x)=2-\cos x\ge1>0\).")
q(12, 307, 'standard', 1, r'\(\displaystyle\int\frac{e^{9\log x}-e^{8\log x}}{e^{6\log x}-e^{5\log x}}\,dx=\)',
  [r'\(x+C\)', r'\(\dfrac{x^2}2+C\)', r'\(\dfrac{x^4}4+C\)', r'\(\dfrac{x^3}3+C\)'], 'C',
  model=r'\(e^{k\log x}=x^k\), so the integrand is \(\dfrac{x^9-x^8}{x^6-x^5}=\dfrac{x^8(x-1)}{x^5(x-1)}=x^3\).')
q(13, 307, 'properties', 1, r'For a function \(f\), which is true?',
  [r'\(\displaystyle\int_a^bf(x)dx=\int_a^bf(a+b-x)dx\)', r'\(\displaystyle\int_{-a}^af(x)dx=0\) if \(f\) is even', r'\(\displaystyle\int_{-a}^af(x)dx=2\int_0^af(x)dx\) if \(f\) is odd', r'\(\displaystyle\int_0^{2a}f(x)dx=\int_0^af(x)dx-\int_0^af(2a+x)dx\)'], 'A',
  model=r'(A) is the standard property. (B) and (C) have even and odd swapped; (D) should be \(\int_0^af(x)dx+\int_0^af(2a-x)dx\).')
q(14, 307, 'substitution', 1, r'\(\displaystyle\int\frac{e^x}{\sqrt{4-e^{2x}}}\,dx=\)',
  [r'\(\dfrac12\cos^{-1}(e^x)+C\)', r'\(\dfrac12\sin^{-1}(e^x)+C\)', r'\(\dfrac{e^x}2+C\)', r'\(\sin^{-1}\left(\dfrac{e^x}2\right)+C\)'], 'D',
  model=r'With \(t=e^x\): \(\displaystyle\int\frac{dt}{\sqrt{4-t^2}}=\sin^{-1}\frac t2+C\).')
q(15, 310, 'basics', 1, r'Two parallel ropes run along \(3\hat i+15\hat j+6\hat k\) and \(2\hat i+10\hat j+\lambda\hat k\). Find \(\lambda\).',
  ['6', '1', r'\(\dfrac14\)', '4'], 'D',
  model=r'Parallel: \(\dfrac23=\dfrac{10}{15}=\dfrac\lambda6\), so \(\lambda=4\).')
q(16, 310, 'dot', 1, r'If \(|\vec a+\vec b|=|\vec a-\vec b|\), then \(\vec a\) and \(\vec b\) are',
  ['orthogonal vectors', 'parallel to each other', 'unit vectors', 'collinear vectors'], 'A',
  model=r'Squaring: \(4\vec a\cdot\vec b=0\), so \(\vec a\perp\vec b\).')
q(17, 313, 'conditional', 1, r"\(P(A)=\dfrac67\), \(P(B)=\dfrac57\) and \(P(A\cap B)=\dfrac47\). Then \(P(A'|B)=\)",
  [r'\(\dfrac67\)', r'\(\dfrac34\)', r'\(\dfrac45\)', r'\(\dfrac15\)'], 'D',
  model=r"\(P(A'\cap B)=P(B)-P(A\cap B)=\dfrac17\), so \(P(A'|B)=\dfrac{1/7}{5/7}=\dfrac15\). (The board paper gave \(P(A)=\dfrac17\), which is impossible with \(P(A\cap B)=\dfrac47\); \(P(A)\) is changed here, and the answer is the same.)")
q(18, 313, 'independent', 1, r'A coin is tossed and a card is drawn from a well-shuffled pack of 52. Find the probability of a head and a face card.',
  [r'\(\dfrac2{13}\)', r'\(\dfrac3{26}\)', r'\(\dfrac{19}{26}\)', r'\(\dfrac3{13}\)'], 'B',
  model=r'Independent: \(\dfrac12\times\dfrac{12}{52}=\dfrac3{26}\).')
q(19, 305, 'continuity', 1, r'Assertion (A): \(f(x)=\begin{cases}x\sin\dfrac1x,&x\ne0\\0,&x=0\end{cases}\) is continuous at \(x=0\).<br>Reason (R): As \(x\to0\), \(\sin\dfrac1x\) stays between \(-1\) and \(1\).',
  ans='A', ar=True,
  model=r'\(|x\sin\frac1x|\le|x|\to0=f(0)\), which uses exactly the boundedness in (R).')
q(20, 302, 'domain-range', 1, r'Assertion (A): The set of values of \(\sec^{-1}\left(\dfrac{\sqrt3}2\right)\) is empty.<br>Reason (R): \(\sec^{-1}x\) is defined for \(x\in\mathbb R-(-1,1)\).',
  ans='A', ar=True,
  model=r'\(\dfrac{\sqrt3}2\approx0.87\) lies in \((-1,1)\), outside the domain given in (R), so \(\sec^{-1}\) has no value there.')

# Section B
q(21, 301, 'function-types', 2, r'\(f:A\to B\), \(f(x)=\dfrac{x-2}{x-3}\), with \(A=\mathbb R-\{3\}\) and \(B=\mathbb R-\{1\}\). Is \(f\) bijective?',
  scheme=[(r'One-one: \(f(x_1)=f(x_2)\Rightarrow x_1=x_2\)', 1), (r'Onto: \(x=\dfrac{3y-2}{y-1}\in A\) for every \(y\in B\)', 0.5), (r'Bijective', 0.5)],
  model=r'One-one: \(\dfrac{x_1-2}{x_1-3}=\dfrac{x_2-2}{x_2-3}\) gives \(x_1=x_2\). Onto: for \(y\ne1\), \(x=\dfrac{3y-2}{y-1}\) is never 3 and maps to \(y\). So \(f\) is bijective.')
q(22, 303, 'operations', 2, r'If \(A=\begin{bmatrix}2&3\\-1&2\end{bmatrix}\), show that \(A^2-4A+7I=O\).',
  scheme=[(r'\(A^2=\begin{bmatrix}1&12\\-4&1\end{bmatrix}\)', 1), (r'\(A^2-4A+7I=O\)', 1)],
  model=r'\(A^2=\begin{bmatrix}4-3&6+6\\-2-2&-3+4\end{bmatrix}=\begin{bmatrix}1&12\\-4&1\end{bmatrix}\). Then \(\begin{bmatrix}1&12\\-4&1\end{bmatrix}-\begin{bmatrix}8&12\\-4&8\end{bmatrix}+\begin{bmatrix}7&0\\0&7\end{bmatrix}=O\).')
q('23a', 305, 'product-quotient', 2, r'Differentiate \(\dfrac{5^x}{x^5}\) with respect to \(x\).',
  scheme=[(r'\(5^x\cdot x^{-5}\), product rule', 1), (r'\(\dfrac{5^x\log5}{x^5}-\dfrac{5^{x+1}}{x^6}\)', 1)],
  model=r'\(\dfrac{d}{dx}(5^xx^{-5})=5^x\log5\cdot x^{-5}+5^x(-5x^{-6})=\dfrac{5^x\log5}{x^5}-\dfrac{5^{x+1}}{x^6}\).')
q('23b', 305, 'implicit', 2, r'If \(-2x^2-5xy+y^3=76\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r"\(-4x-5y-5xy'+3y^2y'=0\)", 1.5), (r"\(y'=\dfrac{4x+5y}{3y^2-5x}\)", 0.5)],
  model=r"Differentiate: \(-4x-5y-5xy'+3y^2y'=0\), so \(\dfrac{dy}{dx}=\dfrac{4x+5y}{3y^2-5x}\).")
q(24, 312, 'corner-point', 2, r'For maximising \(Z=5x+4y\) subject to \(3x+y\le6\), \(x\le1\), \(x,y\ge0\): draw the graph, shade the feasible region and mark the corner points.',
  scheme=[(r'Correct plotting of the two lines', 1.5), (r'Shading and corners \(O(0,0),A(0,6),B(1,3),C(1,0)\)', 0.5)],
  model=r'The region is bounded by the axes, \(x=1\) and \(3x+y=6\), with corners \(O(0,0)\), \(A(0,6)\), \(B(1,3)\), \(C(1,0)\). (Checking \(Z\): 0, 24, 17, 5, so the maximum is 24 at \((0,6)\).)')
q('25a', 313, 'random-variable', 2, r'Ten identical blocks are marked 0 (two blocks), 1 (three), 2 (four) and 3 (one). \(X\) is the number on a block drawn at random. Write the probability distribution of \(X\) and find its mean.',
  scheme=[(r'\(P(X)=\dfrac2{10},\dfrac3{10},\dfrac4{10},\dfrac1{10}\)', 1.5), (r'Mean \(=\dfrac{14}{10}=1.4\)', 0.5)],
  model=r'\(P(X=0)=0.2\), \(P(1)=0.3\), \(P(2)=0.4\), \(P(3)=0.1\). Mean \(=0+0.3+0.8+0.3=1.4\).')
q('25b', 313, 'conditional', 2, r'In a village of 8000 people, 3000 work outside the village and 4000 are women; 30% of the women work outside. Find the probability that a randomly chosen person is a woman or works outside.',
  scheme=[(r'\(P(A)=\dfrac12,\ P(B)=\dfrac38,\ P(A\cap B)=\dfrac{1200}{8000}=\dfrac3{20}\)', 1.5), (r'\(P(A\cup B)=\dfrac{29}{40}\)', 0.5)],
  model=r'Women working outside: \(0.3\times4000=1200\). \(P(A\cup B)=\dfrac{4000+3000-1200}{8000}=\dfrac{5800}{8000}=\dfrac{29}{40}\).')

# Section C
q('26a', 301, 'function-types', 3, r'Show that \(f:\mathbb R\to\mathbb R\), \(f(x)=4x^3-5\), is one-one and onto.',
  scheme=[(r'One-one: \(4x_1^3-5=4x_2^3-5\Rightarrow x_1=x_2\)', 1.5), (r'Onto: \(x=\sqrt[3]{\dfrac{y+5}4}\in\mathbb R\) for every \(y\)', 1.5)],
  model=r'One-one: \(x_1^3=x_2^3\) gives \(x_1=x_2\) (cubes of reals are distinct). Onto: for any real \(y\), \(x=\sqrt[3]{\frac{y+5}4}\) is real and \(f(x)=y\).')
q('26b', 301, 'equivalence', 3, r'On \(\mathbb N\), \(R=\{(x,y):xy\text{ is a square of a natural number}\}\). Is \(R\) an equivalence relation?',
  scheme=[(r'Reflexive: \(x\cdot x=x^2\)', 1), (r'Symmetric: \(xy=yx\)', 1), (r'Transitive: \(xy=a^2,\ yz=b^2\Rightarrow xz=\left(\dfrac{ab}y\right)^2\)', 0.5), (r'Equivalence relation', 0.5)],
  model=r'Reflexive: \(x\cdot x=x^2\). Symmetric: \(xy=yx\). Transitive: if \(xy=a^2\) and \(yz=b^2\), then \(xz\cdot y^2=a^2b^2\), so \(xz=\left(\dfrac{ab}y\right)^2\); a natural number that is the square of a rational is the square of a natural number. So \(R\) is an equivalence relation.')
q('27a', 304, 'linear-system', 3, r'Ants move along the lines \(2x+5y-1=0\) and \(3x+2y-7=0\). Using the matrix method, find the point common to both paths.',
  scheme=[(r'\(A=\begin{bmatrix}2&5\\3&2\end{bmatrix},\ B=\begin{bmatrix}1\\7\end{bmatrix}\)', 1), (r'\(X=A^{-1}B=-\dfrac1{11}\begin{bmatrix}2&-5\\-3&2\end{bmatrix}\begin{bmatrix}1\\7\end{bmatrix}\)', 1.5), (r'\((3,-1)\)', 0.5)],
  model=r'\(|A|=4-15=-11\), \(A^{-1}=-\dfrac1{11}\begin{bmatrix}2&-5\\-3&2\end{bmatrix}\). \(X=-\dfrac1{11}\begin{bmatrix}-33\\11\end{bmatrix}=\begin{bmatrix}3\\-1\end{bmatrix}\). The common point is \((3,-1)\).')
q('27b', 303, 'operations', 3, r'A shopkeeper sells 50 Chemistry, 60 Physics and 35 Maths books on day I, and 40, 45 and 50 on day II, at ₹150, ₹175 and ₹180 each. Using matrices, find the total sale over two days. If the cost price of all the books was ₹35,000, find the profit.',
  scheme=[(r'\(\begin{bmatrix}50&60&35\\40&45&50\end{bmatrix}\begin{bmatrix}150\\175\\180\end{bmatrix}\)', 1), (r'\(=\begin{bmatrix}24300\\22875\end{bmatrix}\)', 1), (r'Total ₹47,175', 0.5), (r'Profit ₹12,175', 0.5)],
  model=r'\(\begin{bmatrix}50&60&35\\40&45&50\end{bmatrix}\begin{bmatrix}150\\175\\180\end{bmatrix}=\begin{bmatrix}7500+10500+6300\\6000+7875+9000\end{bmatrix}=\begin{bmatrix}24300\\22875\end{bmatrix}\). Total ₹47,175; profit \(47175-35000=\) ₹12,175.')
q(28, 305, 'chain', 3, r'Differentiate \(y=\sqrt{\log\left\{\sin\left(\dfrac{x^3}3-1\right)\right\}}\) with respect to \(x\).',
  scheme=[(r'Chain rule through \(\sqrt{\ },\ \log,\ \sin\)', 2.5), (r'\(\dfrac{x^2\cot\left(\frac{x^3}3-1\right)}{2\sqrt{\log\sin\left(\frac{x^3}3-1\right)}}\)', 0.5)],
  model=r'\(\dfrac{dy}{dx}=\dfrac1{2\sqrt{\log\sin u}}\cdot\dfrac{\cos u}{\sin u}\cdot x^2\) with \(u=\dfrac{x^3}3-1\), i.e. \(\dfrac{x^2\cot\left(\frac{x^3}3-1\right)}{2\sqrt{\log\sin\left(\frac{x^3}3-1\right)}}\).')
q(29, 306, 'maxima-minima', 3, r'Among all pairs of positive integers with product 289, find the pair with the least sum.',
  scheme=[(r'\(S=x+\dfrac{289}x\)', 1), (r"\(S'=1-\dfrac{289}{x^2}=0\Rightarrow x=17\)", 1.5), (r"\(S''>0\): minimum at \(x=y=17\)", 0.5)],
  model=r"\(S=x+\dfrac{289}x\), \(S'=0\) at \(x=17\) and \(S''=\dfrac{578}{x^3}>0\). The numbers are 17 and 17 (sum 34).")
q(30, 312, 'corner-point', 3, r'Find the minimum of \(Z=18x+10y\) subject to \(4x+y\ge20\), \(2x+3y\ge30\), \(x,y\ge0\).',
  scheme=[(r'Correct figure', 1.5), (r'Corners \((0,20),(3,8),(15,0)\) with \(Z\)', 1), (r'\(Z<134\) misses the region: min 134 at \((3,8)\)', 0.5)],
  model=r'Unbounded region with corners \((0,20)\): 200; \((3,8)\): 134; \((15,0)\): 270. The half-plane \(18x+10y<134\) has no point in the region, so the minimum is 134 at \((3,8)\).')
q('31a', 310, 'dot', 3, r'The scalar product of \(\vec a=\hat i-\hat j+2\hat k\) with a unit vector along the sum of \(\vec b=2\hat i-4\hat j+5\hat k\) and \(\vec c=\lambda\hat i-2\hat j-3\hat k\) is 1. Find \(\lambda\).',
  scheme=[(r'\(\vec d=(2+\lambda)\hat i-6\hat j+2\hat k\)', 1), (r'\(\hat d=\dfrac{\vec d}{\sqrt{(2+\lambda)^2+40}}\)', 0.5), (r'\(\vec a\cdot\hat d=1\)', 1), (r'\(\lambda=-5\)', 0.5)],
  model=r'\(\vec b+\vec c=(2+\lambda)\hat i-6\hat j+2\hat k\). \(\vec a\cdot(\vec b+\vec c)=\lambda+12=\sqrt{(2+\lambda)^2+40}\). Squaring: \(\lambda^2+24\lambda+144=\lambda^2+4\lambda+44\), so \(\lambda=-5\).')
q('31b', 311, 'shortest-distance', 3, r'Find the shortest distance between \(\vec r=(2\hat i-\hat j+3\hat k)+\lambda(\hat i-2\hat j+3\hat k)\) and \(\vec r=(\hat i+4\hat k)+\mu(3\hat i-6\hat j+9\hat k)\).',
  scheme=[(r'Parallel lines; \(\vec a_2-\vec a_1=-\hat i+\hat j+\hat k\), \(\vec b=\hat i-2\hat j+3\hat k\)', 0.5), (r'\(\vec b\times(\vec a_2-\vec a_1)=-5\hat i-4\hat j-\hat k\)', 1.5), (r'\(\dfrac{\sqrt{42}}{\sqrt{14}}=\sqrt3\)', 1)],
  model=r'The directions are proportional (\(3\hat i-6\hat j+9\hat k=3\vec b\)), so the lines are parallel. Distance \(=\dfrac{|\vec b\times(\vec a_2-\vec a_1)|}{|\vec b|}=\dfrac{|-5\hat i-4\hat j-\hat k|}{\sqrt{14}}=\dfrac{\sqrt{42}}{\sqrt{14}}=\sqrt3\).')

# Section D
q('32a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{x^2+1}{(x^2+2)(2x^2+1)}\,dx\).',
  scheme=[(r'\(\dfrac13\cdot\dfrac1{x^2+2}+\dfrac13\cdot\dfrac1{2x^2+1}\)', 2.5), (r'\(\dfrac1{3\sqrt2}\left(\tan^{-1}\dfrac x{\sqrt2}+\tan^{-1}\sqrt2x\right)+C\)', 2.5)],
  model=r'With \(u=x^2\): \(\dfrac{u+1}{(u+2)(2u+1)}=\dfrac{1/3}{u+2}+\dfrac{1/3}{2u+1}\). \(\displaystyle\int\frac{dx}{x^2+2}=\frac1{\sqrt2}\tan^{-1}\frac x{\sqrt2}\) and \(\displaystyle\int\frac{dx}{2x^2+1}=\frac1{\sqrt2}\tan^{-1}\sqrt2x\). Answer \(\dfrac1{3\sqrt2}\left(\tan^{-1}\dfrac x{\sqrt2}+\tan^{-1}\sqrt2x\right)+C\).')
q('32b', 307, 'properties', 5, r'Evaluate \(\displaystyle\int_0^\pi\frac{x\tan x}{\sec x+\tan x}\,dx\).',
  scheme=[(r'\(I=\displaystyle\int_0^\pi\frac{(\pi-x)\tan x}{\sec x+\tan x}dx\)', 1.5), (r'\(2I=\pi\displaystyle\int_0^\pi(\sec x\tan x-\sec^2x+1)dx\)', 2), (r'\(=\pi\left[\sec x-\tan x+x\right]_0^\pi=\pi(\pi-2)\)', 1), (r'\(I=\dfrac\pi2(\pi-2)\)', 0.5)],
  model=r'Replacing \(x\) by \(\pi-x\) keeps \(\dfrac{\tan x}{\sec x+\tan x}\) unchanged (both sec and tan change sign). Adding: \(2I=\pi\displaystyle\int_0^\pi\frac{\tan x}{\sec x+\tan x}dx\). Multiply by \(\sec x-\tan x\): the integrand is \(\sec x\tan x-\tan^2x=\sec x\tan x-\sec^2x+1\), with antiderivative \(\sec x-\tan x+x\) (continuous on \([0,\pi]\)). \(2I=\pi[(-1+\pi)-1]=\pi(\pi-2)\), so \(I=\dfrac{\pi(\pi-2)}2\).')
q(33, 308, 'area-curve', 5, r'A scratch on a circular table top of radius 8 cm runs through the centre at angle \(\dfrac\pi4\) to the positive \(x\)-axis. Using integration, find the area in the first quadrant enclosed by the \(x\)-axis, the scratch and the table edge.',
  scheme=[(r'Correct graph', 1), (r'\(x^2+y^2=64\), \(y=x\), meeting at \(x=4\sqrt2\)', 1.5), (r'Area \(=\displaystyle\int_0^{4\sqrt2}x\,dx+\int_{4\sqrt2}^8\sqrt{64-x^2}dx\)', 1), (r'Evaluating', 1), (r'\(16+16\pi-16-8\pi=8\pi\) cm²', 0.5)],
  model=r'The line \(y=x\) meets \(x^2+y^2=64\) at \(x=4\sqrt2\). Area \(=\displaystyle\int_0^{4\sqrt2}x\,dx+\int_{4\sqrt2}^8\sqrt{64-x^2}dx=16+\left(16\pi-16-8\pi\right)=8\pi\) cm² (an eighth of the disc, as expected).')
q(34, 309, 'linear', 5, r'Solve \(\dfrac{dy}{dx}=\cos x-2y\).',
  scheme=[(r'\(\dfrac{dy}{dx}+2y=\cos x\)', 0.5), (r'IF \(=e^{2x}\)', 1), (r'\(ye^{2x}=\displaystyle\int e^{2x}\cos x\,dx\)', 1.5), (r'\(\displaystyle\int e^{2x}\cos x\,dx=\frac{e^{2x}}5(2\cos x+\sin x)\)', 1.5), (r'\(y=\dfrac15(2\cos x+\sin x)+Ce^{-2x}\)', 0.5)],
  model=r'Linear with IF \(e^{2x}\): \(ye^{2x}=\displaystyle\int e^{2x}\cos x\,dx\). By parts twice, \(I=\dfrac{e^{2x}\cos x}2+\dfrac{e^{2x}\sin x}4-\dfrac I4\), so \(I=\dfrac{e^{2x}}5(2\cos x+\sin x)\). Solution: \(y=\dfrac15(2\cos x+\sin x)+Ce^{-2x}\).')
q('35a', 311, 'line', 5, r'Find the point \(Q\) on the line \(\dfrac{2x+4}6=\dfrac{y+1}2=\dfrac{-2z+6}{-4}\) at a distance \(3\sqrt2\) from \(P(1,2,3)\).',
  scheme=[(r'General point \((3\lambda-2,2\lambda-1,2\lambda+3)\)', 2), (r'\((3\lambda-3)^2+(2\lambda-3)^2+(2\lambda)^2=18\)', 1), (r'\(17\lambda^2-30\lambda=0\Rightarrow\lambda=0,\dfrac{30}{17}\)', 1), (r'\(Q(-2,-1,3)\) or \(\left(\dfrac{56}{17},\dfrac{43}{17},\dfrac{111}{17}\right)\)', 1)],
  model=r'Standard form: \(\dfrac{x+2}3=\dfrac{y+1}2=\dfrac{z-3}2\), so \(Q=(3\lambda-2,\,2\lambda-1,\,2\lambda+3)\). \(PQ^2=17\lambda^2-30\lambda+18=18\) gives \(\lambda=0\) or \(\dfrac{30}{17}\): \(Q=(-2,-1,3)\) or \(\left(\dfrac{56}{17},\dfrac{43}{17},\dfrac{111}{17}\right)\).')
q('35b', 311, 'line', 5, r'Find the image of \((-1,5,2)\) in the line \(\dfrac{2x-4}2=\dfrac y2=\dfrac{2-z}3\), and the length of the segment joining the point and its image.',
  scheme=[(r'Line \(\dfrac{x-2}1=\dfrac y2=\dfrac{z-2}{-3}\); \(M(\lambda+2,2\lambda,-3\lambda+2)\)', 1.5), (r'\(\overrightarrow{AM}\perp\) line: \(\lambda=\dfrac12\)', 1.5), (r"\(M\left(\dfrac52,1,\dfrac12\right)\), image \(A'(6,-3,-1)\)", 1.5), (r"\(AA'=\sqrt{122}\)", 0.5)],
  model=r"Standard form: \(\dfrac{x-2}1=\dfrac y2=\dfrac{z-2}{-3}\). For \(M=(\lambda+2,2\lambda,2-3\lambda)\), \(\overrightarrow{AM}=\langle\lambda+3,2\lambda-5,-3\lambda\rangle\) dotted with \(\langle1,2,-3\rangle\) gives \(14\lambda-7=0\), \(\lambda=\dfrac12\). \(M=\left(\dfrac52,1,\dfrac12\right)\), image \(A'=2M-A=(6,-3,-1)\). \(AA'=\sqrt{49+64+9}=\sqrt{122}\).")

# Section E
q(36, 310, 'cross', 4, r'<b>Three friends.</b> A, B and C leave \(O\) together; \(\overrightarrow{OA}=\vec a\), \(\overrightarrow{OB}=\vec b\), \(\overrightarrow{OC}=5\vec a-2\vec b\). A and B then walk straight to C.<br>(i) Complete the figure of their movement along the vectors. [1]<br>(ii) Find \(\overrightarrow{AC}\) and \(\overrightarrow{BC}\). [1]<br>(iii)(a) If \(\vec a\cdot\vec b=1\), \(OA=1\) km and \(OB=2\) km, find the angle between \(\overrightarrow{OA}\) and \(\overrightarrow{OB}\), and \(|\vec a\times\vec b|\). [2]<br>OR (iii)(b) If \(\vec a=2\hat i-\hat j+4\hat k\) and \(\vec b=\hat j-\hat k\), find a unit vector perpendicular to \(\vec a+\vec b\) and \(\vec a-\vec b\). [2]',
  scheme=[(r'(i) Triangle paths \(O\to A\to C\) and \(O\to B\to C\)', 1), (r'(ii) \(\overrightarrow{AC}=4\vec a-2\vec b\), \(\overrightarrow{BC}=5\vec a-3\vec b\)', 1), (r'(iii)(a) \(\theta=\dfrac\pi3\), \(|\vec a\times\vec b|=\sqrt3\) (or (b): \(\dfrac1{\sqrt{17}}(3\hat i-2\hat j-2\hat k)\))', 2)],
  model=r'(ii) \(\overrightarrow{AC}=\overrightarrow{OC}-\overrightarrow{OA}=4\vec a-2\vec b\); \(\overrightarrow{BC}=5\vec a-3\vec b\). (iii)(a) \(\cos\theta=\dfrac{1}{1\times2}\), \(\theta=\dfrac\pi3\); \(|\vec a\times\vec b|=1\cdot2\cdot\dfrac{\sqrt3}2=\sqrt3\). (iii)(b) \(\vec a+\vec b=2\hat i+3\hat k\), \(\vec a-\vec b=2\hat i-2\hat j+5\hat k\); cross product \(6\hat i-4\hat j-4\hat k\), length \(2\sqrt{17}\); unit vector \(\pm\dfrac1{\sqrt{17}}(3\hat i-2\hat j-2\hat k)\).')
q(37, 309, 'separable', 4, r'<b>Camphor.</b> A cylindrical camphor tablet has height equal to its radius \(r\). It sublimes so that its volume falls at a rate proportional to its curved surface area: \(\dfrac{dV}{dt}=kS\), with \(V=\pi r^3\), \(S=2\pi r^2\), \(t\) in hours.<br>(i) Write the order and degree of \(\dfrac{dV}{dt}=kS\). [1]<br>(ii) Substituting gives \(\dfrac{dr}{dt}=\dfrac23k\). Solve it, given \(r(0)=5\) mm. [1]<br>(iii)(a) If \(r=3\) mm when \(t=1\) h, find \(k\), and the time when \(r=0\). [2]<br>OR (iii)(b) If \(r=1\) mm when \(t=1\) h, find \(k\), and the time when \(r=0\). [2]',
  scheme=[(r'(i) Order 1, degree 1', 1), (r'(ii) \(r=\dfrac23kt+5\)', 1), (r'(iii)(a) \(k=-3\), \(r=5-2t\), \(t=2.5\) h (or (b): \(k=-6\), \(t=1.25\) h)', 2)],
  model=r'(i) Order 1, degree 1. (ii) \(r=\dfrac23kt+C\); \(r(0)=5\) gives \(r=\dfrac23kt+5\). (iii)(a) \(3=\dfrac23k+5\), \(k=-3\), so \(r=5-2t\), zero at \(t=2.5\) hours. (iii)(b) \(1=\dfrac23k+5\), \(k=-6\), \(r=5-4t\), zero at \(t=1.25\) hours. (The board paper called \(S\) the total surface area, but \(2\pi r^2\) is the curved surface of a cylinder with \(h=r\); the wording is adjusted here.)')
q(38, 313, 'bayes', 4, r'<b>Health records.</b> Of 1000 people, 700 are in good health (\(A_1\)), 200 in average health (\(A_2\)) and 100 in poor health (\(A_3\)). In a pandemic, the chances of catching the disease are 25%, 35% and 50% for these groups.<br>(i) A person is tested at random. Find the probability that they have the disease. [2]<br>(ii) Given that the person does not have the disease, find the probability that they are from \(A_2\). [2]',
  scheme=[(r'(i) \(0.7(0.25)+0.2(0.35)+0.1(0.5)\)', 1.5), (r'\(=0.295=\dfrac{59}{200}\)', 0.5), (r'(ii) \(\dfrac{0.2\times0.65}{0.7(0.75)+0.2(0.65)+0.1(0.5)}\)', 1.5), (r'\(=\dfrac{26}{141}\)', 0.5)],
  model=r'(i) \(0.175+0.07+0.05=0.295\). (ii) \(P(\text{no disease})=0.705\); \(P(A_2|\text{no})=\dfrac{0.13}{0.705}=\dfrac{26}{141}\).')
P.save()
