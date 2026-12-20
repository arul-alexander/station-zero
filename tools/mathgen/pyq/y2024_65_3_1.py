from lib import Paper
P = Paper(2024, '65/3/1')
q = P.q

# Section A
q(1, 303, 'operations', 1, r'If \(A=[a_{ij}]\) is an identity matrix, which is true?',
  [r'\(a_{ij}=0\) if \(i=j\); \(1\) if \(i\ne j\)', r'\(a_{ij}=1\) for all \(i,j\)', r'\(a_{ij}=0\) for all \(i,j\)', r'\(a_{ij}=0\) if \(i\ne j\); \(1\) if \(i=j\)'], 'D',
  model='The identity matrix has 1 on the diagonal and 0 elsewhere.')
q(2, 301, 'function-types', 1, r'\(\mathbb R_+\) is the set of non-negative reals. \(f:\mathbb R_+\to\mathbb R_+\), \(f(x)=x^2+1\) is',
  ['one-one but not onto', 'onto but not one-one', 'both one-one and onto', 'neither one-one nor onto'], 'A',
  model=r'\(x^2\) is one-one for \(x\ge0\). But \(f(x)\ge1\), so values in \([0,1)\) are never reached: not onto.')
q(3, 304, 'inverse', 1, r'\(A=\begin{bmatrix}a&b\\c&d\end{bmatrix}\) and \(\operatorname{adj}A=A\). Then \(a+b+c+d=\)', [r'\(2a\)', r'\(2b\)', r'\(2c\)', '0'], 'A',
  model=r'\(\operatorname{adj}A=\begin{bmatrix}d&-b\\-c&a\end{bmatrix}\). Equal to \(A\) means \(d=a\), \(b=-b\), \(c=-c\): \(b=c=0\). Sum \(2a\).')
q(4, 305, 'continuity', 1, r'The function \(f(x)=\big|1-x+|x|\big|\) is',
  [r'discontinuous at \(x=1\) only', r'discontinuous at \(x=0\) only', r'discontinuous at \(x=0,1\)', 'continuous everywhere'], 'D',
  model='Sums and moduli of continuous functions are continuous.')
q(5, 306, 'rate', 1, 'The sides of a square decrease at 1.5 cm/s. The rate of decrease of its perimeter is', ['1.5 cm/s', '6 cm/s', '3 cm/s', '2.25 cm/s'], 'B',
  model=r'\(P=4x\), so \(\dfrac{dP}{dt}=4\times1.5=6\) cm/s.')
q(6, 307, 'properties', 1, r'\(\displaystyle\int_{-a}^af(x)\,dx=0\) if', [r'\(f(-x)=f(x)\)', r'\(f(-x)=-f(x)\)', r'\(f(a-x)=f(x)\)', r'\(f(a-x)=-f(x)\)'], 'B',
  model='The integral of an odd function over a symmetric interval is 0.')
q(7, 309, 'linear', 1, r'\(x\log x\dfrac{dy}{dx}+y=2\log x\) is an example of a',
  ['variable separable differential equation', 'homogeneous differential equation', 'first order linear differential equation', 'differential equation whose degree is not defined'], 'C',
  model=r'Dividing by \(x\log x\): \(\dfrac{dy}{dx}+\dfrac{y}{x\log x}=\dfrac2x\), the form \(y\'+Py=Q\).'.replace("\\'", "'"))
q(8, 310, 'dot', 1, r'\(\vec a=2\hat i-\hat j+\hat k\) and \(\vec b=\hat i+\hat j-\hat k\). Then \(\vec a\) and \(\vec b\) are',
  ['collinear vectors which are not parallel', 'parallel vectors', 'perpendicular vectors', 'unit vectors'], 'C',
  model=r'\(\vec a\cdot\vec b=2-1-1=0\).')
q(9, 311, 'direction', 1, r'A line makes angles \(\alpha,\beta,\gamma\) with the positive \(x\), \(y\), \(z\) axes. Which is NOT true?',
  [r'\(\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1\)', r'\(\sin^2\alpha+\sin^2\beta+\sin^2\gamma=2\)', r'\(\cos2\alpha+\cos2\beta+\cos2\gamma=-1\)', r'\(\cos\alpha+\cos\beta+\cos\gamma=1\)'], 'D',
  model=r'(A) is the basic identity; (B) and (C) follow from it (\(3-1=2\), \(2(1)-3=-1\)). The plain sum of cosines is not fixed: for the \(x\)-axis it is 1, for \(\frac1{\sqrt3}\langle1,1,1\rangle\) it is \(\sqrt3\).')
q(10, 312, 'corner-point', 1, 'The restrictions on the decision variables of a linear programming problem are called',
  ['feasible solutions', 'constraints', 'optimal solutions', 'infeasible solutions'], 'B', model='These restrictions are the constraints.')
q(11, 313, 'conditional', 1, r'\(P(E)=0.1\), \(P(F)=0.3\), \(P(E\cup F)=0.4\). Then \(P(F|E)=\)', ['0.6', '0.4', '0.5', '0'], 'D',
  model=r'\(P(E\cap F)=0.1+0.3-0.4=0\), so \(P(F|E)=0\).')
q(12, 303, 'transpose', 1, r'If \(A\) and \(B\) are skew-symmetric matrices, then \(AB+BA\) is',
  ['a skew-symmetric matrix', 'a symmetric matrix', 'a null matrix', 'an identity matrix'], 'B',
  model=r"\((AB+BA)'=B'A'+A'B'=(-B)(-A)+(-A)(-B)=BA+AB\).")
q(13, 304, 'value', 1, r'\(\begin{vmatrix}1&3&1\\k&0&1\\0&0&1\end{vmatrix}=-6\). Find \(k\).', ['2', '−2', '±2', '3'], 'A',
  model=r'Expand along row 3: \(1\cdot(0-3k)=-3k=-6\), so \(k=2\). (The board printed \(\pm6\) with both \(\pm2\) and \(\mp2\) as options; one sign is used here so that one option is right.)')
q(14, 305, 'parametric', 1, r'The derivative of \(2^x\) with respect to \(3^x\) is',
  [r'\(\left(\dfrac32\right)^x\dfrac{\log2}{\log3}\)', r'\(\left(\dfrac23\right)^x\dfrac{\log3}{\log2}\)', r'\(\left(\dfrac23\right)^x\dfrac{\log2}{\log3}\)', r'\(\left(\dfrac32\right)^x\dfrac{\log3}{\log2}\)'], 'C',
  model=r'\(\dfrac{2^x\log2}{3^x\log3}\).')
q(15, 310, 'basics', 1, r'\(|\vec a|=2\) and \(-3\le k\le2\). Then \(|k\vec a|\in\)', [r'\([-6,4]\)', r'\([0,4]\)', r'\([4,6]\)', r'\([0,6]\)'], 'D',
  model=r'\(|k\vec a|=2|k|\) and \(|k|\in[0,3]\).')
q(16, 311, 'direction', 1, r'A line makes \(\dfrac\pi4\) with both the positive \(x\)-axis and the positive \(z\)-axis. The angle with the positive \(y\)-axis is',
  ['0', r'\(\dfrac\pi4\)', r'\(\dfrac\pi2\)', r'\(\pi\)'], 'C', model=r'\(\cos^2\beta=1-\frac12-\frac12=0\).')
q(17, 312, 'corner-point', 1, r'A shaded feasible region is the triangle with vertices \((0,38)\), \((0,104)\) and \((44,16)\), bounded by the \(y\)-axis and the lines \(x+2y=76\) and \(2x+y=104\). Which constraints describe it?',
  [r'\(x+2y\le76,\ 2x+y\ge104,\ x,y\ge0\)', r'\(x+2y\le76,\ 2x+y\le104,\ x,y\ge0\)', r'\(x+2y\ge76,\ 2x+y\le104,\ x,y\ge0\)', r'\(x+2y\ge76,\ 2x+y\ge104,\ x,y\ge0\)'], 'C',
  model=r'Test an inside point, e.g. \((5,50)\): \(105\ge76\) and \(60\le104\). The region is above \(x+2y=76\) and below \(2x+y=104\).')
q(18, 304, 'inverse', 1, r'\(A=\begin{bmatrix}2&0&0\\0&3&0\\0&0&5\end{bmatrix}\). Then \(A^{-1}=\)',
  [r'\(\begin{bmatrix}\frac12&0&0\\0&\frac13&0\\0&0&\frac15\end{bmatrix}\)', r'\(30\begin{bmatrix}\frac12&0&0\\0&\frac13&0\\0&0&\frac15\end{bmatrix}\)', r'\(\dfrac1{30}\begin{bmatrix}2&0&0\\0&3&0\\0&0&5\end{bmatrix}\)', r'\(\dfrac1{30}\begin{bmatrix}\frac12&0&0\\0&\frac13&0\\0&0&\frac15\end{bmatrix}\)'], 'A',
  model='The inverse of a diagonal matrix takes the reciprocal of each diagonal entry.')
q(19, 303, 'operations', 1, r'Assertion (A): Every scalar matrix is a diagonal matrix.<br>Reason (R): In a diagonal matrix, all the diagonal elements are 0.',
  ans='C', ar=True, model='A scalar matrix has equal diagonal entries and zeros elsewhere, so it is diagonal. In a diagonal matrix the off-diagonal entries are 0, not the diagonal ones: (R) is false.')
q(20, 310, 'dot', 1, r'Assertion (A): The projection of \(\vec a\) on \(\vec b\) is the same as the projection of \(\vec b\) on \(\vec a\).<br>Reason (R): The angle between \(\vec a\) and \(\vec b\) is numerically the same as the angle between \(\vec b\) and \(\vec a\).',
  ans='D', ar=True, model=r'The projections are \(\dfrac{\vec a\cdot\vec b}{|\vec b|}\) and \(\dfrac{\vec a\cdot\vec b}{|\vec a|}\), which differ unless \(|\vec a|=|\vec b|\). (A) false; (R) true.')

# Section B
q(21, 302, 'properties', 2, r'Evaluate \(\sec^2\left(\tan^{-1}\dfrac12\right)+\csc^2\left(\cot^{-1}\dfrac13\right)\).',
  scheme=[(r'\(1+\tan^2\left(\tan^{-1}\frac12\right)+1+\cot^2\left(\cot^{-1}\frac13\right)\)', 1), (r'\(1+\frac14+1+\frac19\)', 0.5), (r'\(\dfrac{85}{36}\)', 0.5)],
  model=r'\(\sec^2\theta=1+\tan^2\theta\) and \(\csc^2\phi=1+\cot^2\phi\): \(1+\frac14+1+\frac19=\dfrac{85}{36}\).')
q('22a', 305, 'implicit', 2, r'If \(x=e^{x/y}\), prove that \(\dfrac{dy}{dx}=\dfrac{\log x-1}{(\log x)^2}\).',
  scheme=[(r'\(\log x=\dfrac xy\Rightarrow y=\dfrac x{\log x}\)', 1), (r'Quotient rule gives the result', 1)],
  model=r'Taking logs, \(\log x=\dfrac xy\), so \(y=\dfrac x{\log x}\). Then \(\dfrac{dy}{dx}=\dfrac{\log x-x\cdot\frac1x}{(\log x)^2}=\dfrac{\log x-1}{(\log x)^2}\).')
q('22b', 305, 'continuity', 2, r'Check the differentiability of \(f(x)=\begin{cases}x^2+1,&0\le x<1\\3-x,&1\le x\le2\end{cases}\) at \(x=1\).',
  scheme=[(r'LHD \(=\displaystyle\lim_{h\to0}\frac{(1-h)^2+1-2}{-h}=2\)', 1), (r'RHD \(=\displaystyle\lim_{h\to0}\frac{3-(1+h)-2}{h}=-1\)', 0.5), (r'Not differentiable at \(x=1\)', 0.5)],
  model=r'\(f(1)=2\). Left derivative: \(\dfrac{(1-h)^2+1-2}{-h}=\dfrac{h^2-2h}{-h}\to2\). Right derivative: \(\dfrac{2-h-2}{h}=-1\). They differ, so \(f\) is not differentiable at \(x=1\) (it is continuous there).')
q('23a', 307, 'definite', 2, r'Evaluate \(\displaystyle\int_0^{\pi/2}\sin2x\cos3x\,dx\).',
  scheme=[(r'\(\dfrac12\displaystyle\int_0^{\pi/2}(\sin5x-\sin x)\,dx\)', 1), (r'\(\dfrac12\left[-\dfrac{\cos5x}5+\cos x\right]_0^{\pi/2}\)', 0.5), (r'\(-\dfrac25\)', 0.5)],
  model=r'\(2\sin2x\cos3x=\sin5x-\sin x\). \(\dfrac12\left[-\dfrac{\cos5x}5+\cos x\right]_0^{\pi/2}=\dfrac12\left[0-\left(-\dfrac15+1\right)\right]=-\dfrac25\).')
q('23b', 307, 'special', 2, r"\(F'(x)=\dfrac1{\sqrt{2x-x^2}}\) and \(F(1)=0\). Find \(F(x)\).",
  scheme=[(r'\(2x-x^2=1-(x-1)^2\)', 0.5), (r'\(F(x)=\sin^{-1}(x-1)+c\)', 0.5), (r'\(c=0\)', 0.5), (r'\(F(x)=\sin^{-1}(x-1)\)', 0.5)],
  model=r'\(2x-x^2=1-(x-1)^2\), so \(F(x)=\sin^{-1}(x-1)+c\). \(F(1)=0\) gives \(c=0\).')
q(24, 310, 'basics', 2, r'\(A\) and \(B\) have position vectors \(\hat i+2\hat j-\hat k\) and \(-\hat i+\hat j+\hat k\). Find the position vector of \(C\) dividing \(AB\) externally in the ratio \(4:1\). Also find \(|\overrightarrow{AB}|:|\overrightarrow{BC}|\).',
  scheme=[(r'\(\vec c=\dfrac{4\vec b-\vec a}3=\dfrac13(-5\hat i+2\hat j+5\hat k)\)', 1), (r'\(|\overrightarrow{AB}|=3\), \(|\overrightarrow{BC}|=1\): ratio \(3:1\)', 1)],
  model=r'\(\vec c=\dfrac{4\vec b-\vec a}{4-1}=\dfrac13(-5\hat i+2\hat j+5\hat k)\). \(\overrightarrow{AB}=-2\hat i-\hat j+2\hat k\) (length 3), \(\overrightarrow{BC}=\frac13(-2\hat i-\hat j+2\hat k)\) (length 1). Ratio \(3:1\).')
q(25, 310, 'cross', 2, r'For non-zero vectors \(\vec a\) and \(\vec b\), prove that \(|\vec a\times\vec b|\le|\vec a||\vec b|\). When does equality hold?',
  scheme=[(r'\(|\vec a\times\vec b|=|\vec a||\vec b||\sin\theta|\)', 0.5), (r'\(0\le|\sin\theta|\le1\)', 0.5), (r'Hence the inequality', 0.5), (r'Equality when \(\vec a\perp\vec b\)', 0.5)],
  model=r'\(|\vec a\times\vec b|=|\vec a||\vec b||\sin\theta|\le|\vec a||\vec b|\) since \(|\sin\theta|\le1\). Equality when \(\sin\theta=1\), i.e. \(\vec a\perp\vec b\).')

# Section C
q('26a', 305, 'implicit', 3, r'If \(x\cos(p+y)+\cos p\sin(p+y)=0\), where \(p\) is a constant, prove that \(\cos p\,\dfrac{dy}{dx}=-\cos^2(p+y)\).',
  scheme=[(r'\(x=-\cos p\tan(p+y)\)', 1), (r'\(\dfrac{dx}{dy}=-\cos p\sec^2(p+y)\)', 1), (r'Invert to get the result', 1)],
  model=r'\(x=-\cos p\,\tan(p+y)\), so \(\dfrac{dx}{dy}=-\cos p\sec^2(p+y)\) and \(\dfrac{dy}{dx}=-\dfrac{\cos^2(p+y)}{\cos p}\). Multiply by \(\cos p\).')
q('26b', 305, 'continuity', 3, r'Find \(a\) and \(b\) so that \(f(x)=\begin{cases}\dfrac{x-2}{|x-2|}+a,&x<2\\a+b,&x=2\\\dfrac{x-2}{|x-2|}+b,&x>2\end{cases}\) is continuous.',
  scheme=[(r'LHL \(=-1+a\), RHL \(=1+b\), \(f(2)=a+b\)', 1), (r'\(-1+a=1+b=a+b\)', 1), (r'\(a=1,\ b=-1\)', 1)],
  model=r'For \(x<2\), \(\frac{x-2}{|x-2|}=-1\); for \(x>2\), it is \(1\). So LHL \(=a-1\), RHL \(=b+1\), \(f(2)=a+b\). \(a-1=a+b\Rightarrow b=-1\); \(b+1=a+b\Rightarrow a=1\).')
q('27a', 306, 'increasing', 3, r'Find the intervals in which \(f(x)=\dfrac{\log x}x\) is strictly increasing or strictly decreasing.',
  scheme=[(r"\(f'(x)=\dfrac{1-\log x}{x^2}\), \(x>0\)", 1), (r"\(f'=0\) at \(x=e\)", 1), (r'Increasing on \((0,e)\), decreasing on \((e,\infty)\)', 1)],
  model=r"\(f'(x)=\dfrac{1-\log x}{x^2}\), positive for \(0<x<e\) and negative for \(x>e\). Strictly increasing on \((0,e)\), strictly decreasing on \((e,\infty)\).")
q('27b', 306, 'absolute-extrema', 3, r'Find the absolute maximum and minimum values of \(f(x)=\dfrac x2+\dfrac2x\) on \([1,2]\).',
  scheme=[(r"\(f'(x)=\dfrac12-\dfrac2{x^2}\)", 1), (r"\(f'=0\Rightarrow x=2\)", 0.5), (r'\(f(1)=\dfrac52\), \(f(2)=2\)', 1), (r'Max \(\dfrac52\), min \(2\)', 0.5)],
  model=r"\(f'(x)=\dfrac12-\dfrac2{x^2}=0\) at \(x=2\) (the endpoint). \(f(1)=\dfrac52\), \(f(2)=2\). Absolute maximum \(\dfrac52\) at \(x=1\), absolute minimum 2 at \(x=2\).")
q(28, 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^2+1}{(x^2+2)(x^2+4)}\,dx\).',
  scheme=[(r'With \(y=x^2\): \(\dfrac{y+1}{(y+2)(y+4)}=-\dfrac1{2(y+2)}+\dfrac3{2(y+4)}\)', 1), (r'\(-\dfrac12\displaystyle\int\frac{dx}{x^2+2}+\frac32\int\frac{dx}{x^2+4}\)', 1), (r'\(-\dfrac1{2\sqrt2}\tan^{-1}\dfrac x{\sqrt2}+\dfrac34\tan^{-1}\dfrac x2+C\)', 1)],
  model=r'Treat \(x^2\) as \(y\): \(\dfrac{y+1}{(y+2)(y+4)}=\dfrac{-1/2}{y+2}+\dfrac{3/2}{y+4}\). Integrating: \(-\dfrac1{2\sqrt2}\tan^{-1}\dfrac x{\sqrt2}+\dfrac34\tan^{-1}\dfrac x2+C\).')
q('29a', 307, 'special', 3, r'Find \(\displaystyle\int\frac{2+\sin2x}{1+\cos2x}\,e^x\,dx\).',
  scheme=[(r'\(\dfrac{2+2\sin x\cos x}{2\cos^2x}=\sec^2x+\tan x\)', 1), (r'\(\displaystyle\int e^x(\tan x+\sec^2x)dx\)', 1), (r'\(e^x\tan x+C\)', 1)],
  model=r"\(\dfrac{2+2\sin x\cos x}{2\cos^2x}=\sec^2x+\tan x\), which is \(f+f'\) with \(f=\tan x\). So the integral is \(e^x\tan x+C\).")
q('29b', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_0^{\pi/4}\frac{dx}{\sin x+\cos x}\).',
  scheme=[(r'\(\sin x+\cos x=\sqrt2\sin\left(x+\dfrac\pi4\right)\)', 1), (r'\(\dfrac1{\sqrt2}\left[\log\left|\csc\left(x+\frac\pi4\right)-\cot\left(x+\frac\pi4\right)\right|\right]_0^{\pi/4}\)', 1), (r'\(\dfrac1{\sqrt2}\log(\sqrt2+1)\)', 1)],
  model=r'\(\sin x+\cos x=\sqrt2\sin\left(x+\frac\pi4\right)\). So \(I=\dfrac1{\sqrt2}\displaystyle\int_{\pi/4}^{\pi/2}\csc u\,du=\dfrac1{\sqrt2}\left[\log|\csc u-\cot u|\right]_{\pi/4}^{\pi/2}=\dfrac1{\sqrt2}\left[0-\log(\sqrt2-1)\right]=\dfrac1{\sqrt2}\log(\sqrt2+1)\).')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=4x+3y\) subject to \(x+y\le800\), \(2x+y\le1000\), \(x\le400\), \(x,y\ge0\).',
  scheme=[(r'Correct graph', 1.5), (r'Corners \((0,0),(400,0),(400,200),(200,600),(0,800)\) with \(z\)', 1), (r'\(z_{\max}=2600\) at \((200,600)\)', 0.5)],
  model=r'Corners: \(O(0,0)\): 0; \((400,0)\): 1600; \((400,200)\): 2200; \((200,600)\) (where \(x+y=800\) meets \(2x+y=1000\)): 2600; \((0,800)\): 2400. Maximum 2600 at \(x=200\), \(y=600\).')
q(31, 313, 'bayes', 3, 'The chances of P, Q and R being selected as CEO are in the ratio 4 : 1 : 2. The probabilities that profits rise under P, Q or R are 0.3, 0.8 and 0.5. Profits rose. Find the probability that R was the CEO.',
  scheme=[(r'Priors \(\dfrac47,\dfrac17,\dfrac27\); likelihoods 0.3, 0.8, 0.5', 1), (r'Bayes formula', 1), (r'\(\dfrac13\)', 1)],
  model=r'\(P(R|\text{rise})=\dfrac{\frac27(0.5)}{\frac47(0.3)+\frac17(0.8)+\frac27(0.5)}=\dfrac{1}{1.2+0.8+1}=\dfrac13\).')

# Section D
q(32, 301, 'equivalence', 5, r'On \(A=\{-4,-3,-2,-1,0,1,2,3,4\}\), \(R=\{(x,y):x+y\) is divisible by 2\(\}\). Show that \(R\) is an equivalence relation and write the class \([2]\).',
  scheme=[(r'Reflexive: \(2x\) is even', 1), (r'Symmetric: \(y+x=x+y\)', 1), (r'Transitive: \((x+y)+(y+z)=(x+z)+2y\)', 2), (r'\([2]=\{-4,-2,0,2,4\}\)', 1)],
  model=r'Reflexive: \(x+x=2x\) is even. Symmetric: \(y+x=x+y\). Transitive: if \(x+y\) and \(y+z\) are even, so is their sum \(x+z+2y\), hence \(x+z\) is even. \([2]\) is the set of \(y\) with \(2+y\) even: \(\{-4,-2,0,2,4\}\).')
q('33a', 306, 'maxima-minima', 5, r'\(f(x)=x^4-62x^2+ax+9\) has a local maximum at \(x=1\). Find \(a\), and all other points of local maxima or minima.',
  scheme=[(r"\(f'(x)=4x^3-124x+a\)", 0.5), (r"\(f'(1)=0\Rightarrow a=120\)", 1), (r"\(f'(x)=4(x-1)(x-5)(x+6)\)", 1), (r'Critical points \(-6,1,5\)', 1), (r"\(f''=12x^2-124\): \(f''(-6)>0,f''(1)<0,f''(5)>0\)", 0.5), (r'Local max at 1; local min at \(-6\) and \(5\)', 1)],
  model=r"\(f'(1)=4-124+a=0\Rightarrow a=120\). \(f'(x)=4x^3-124x+120=4(x-1)(x^2+x-30)=4(x-1)(x-5)(x+6)\). \(f''(x)=12x^2-124\): positive at \(-6\) and \(5\) (local minima), negative at \(1\) (local maximum).")
q('33b', 306, 'maxima-minima', 5, 'A rectangular metal sheet has perimeter 300 cm. It is rolled along one of its sides to form a cylinder. Find the dimensions of the sheet that give the cylinder of greatest volume.',
  scheme=[(r'Sides \(x\) and \(150-x\); \(2\pi r=x\)', 1), (r'\(V=\pi r^2h=\dfrac{x^2(150-x)}{4\pi}\)', 1), (r"\(V'\propto300x-3x^2\)", 1), (r"\(x=100\); \(V''<0\)", 1.5), (r'100 cm by 50 cm', 0.5)],
  model=r"Let the side that becomes the circumference be \(x\), the other \(150-x\) (the height). \(r=\dfrac x{2\pi}\), \(V=\pi r^2h=\dfrac{x^2(150-x)}{4\pi}\). \(\dfrac{dV}{dx}=\dfrac{300x-3x^2}{4\pi}=0\Rightarrow x=100\), and \(\dfrac{d^2V}{dx^2}=\dfrac{300-6x}{4\pi}<0\) there. Sheet 100 cm by 50 cm.")
q(34, 308, 'area-curve', 5, r'Using integration, find the area of the region enclosed between the circle \(x^2+y^2=16\) and the lines \(x=-2\) and \(x=2\).',
  scheme=[(r'Figure', 1), (r'Area \(=4\displaystyle\int_0^2\sqrt{16-x^2}\,dx\)', 1), (r'\(4\left[\dfrac x2\sqrt{16-x^2}+8\sin^{-1}\dfrac x4\right]_0^2\)', 2), (r'\(8\sqrt3+\dfrac{16\pi}3\)', 1)],
  model=r'By symmetry in both axes, area \(=4\displaystyle\int_0^2\sqrt{16-x^2}\,dx=4\left[\frac x2\sqrt{16-x^2}+8\sin^{-1}\frac x4\right]_0^2=4\left[2\sqrt3+\frac{4\pi}3\right]=8\sqrt3+\frac{16\pi}3\) sq units.')
q('35a', 311, 'line', 5, r'Find the equation of the line through the point of intersection of \(\dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\) and \(\dfrac{x-1}0=\dfrac y{-3}=\dfrac{z-7}2\), perpendicular to both lines.',
  scheme=[(r'General points \((\lambda,2\lambda+1,3\lambda+2)\) and \((1,-3\mu,2\mu+7)\)', 1), (r'\(\lambda=1,\ \mu=-1\)', 1), (r'Intersection \((1,3,5)\)', 1), (r'Direction \(\langle13,-2,-3\rangle\)', 1), (r'\(\dfrac{x-1}{13}=\dfrac{y-3}{-2}=\dfrac{z-5}{-3}\)', 1)],
  model=r'Equate \((\lambda,2\lambda+1,3\lambda+2)=(1,-3\mu,2\mu+7)\): \(\lambda=1\), \(\mu=-1\), point \((1,3,5)\). Direction \(\langle1,2,3\rangle\times\langle0,-3,2\rangle=\langle13,-2,-3\rangle\). Line: \(\dfrac{x-1}{13}=\dfrac{y-3}{-2}=\dfrac{z-5}{-3}\).')
q('35b', 311, 'shortest-distance', 5, r'Two vertices of parallelogram \(ABCD\) are \(A(-1,2,1)\) and \(B(1,-2,5)\). Line \(CD\) is \(\dfrac{x-4}1=\dfrac{y+7}{-2}=\dfrac{z-8}2\). Find the distance between sides \(AB\) and \(CD\), and the area of \(ABCD\).',
  scheme=[(r'\(AB\parallel CD\), direction \(\langle1,-2,2\rangle\)', 1), (r'\((\vec a_2-\vec a_1)\times\vec b=-4\hat i-3\hat j-\hat k\)', 1), (r'\(d=\dfrac{\sqrt{26}}3\)', 1), (r'\(|AB|=6\)', 1), (r'Area \(=2\sqrt{26}\)', 1)],
  model=r'\(\overrightarrow{AB}=\langle2,-4,4\rangle\parallel\langle1,-2,2\rangle\), the direction of \(CD\). From \(A\) to the point \((4,-7,8)\) on \(CD\): \(\langle5,-9,7\rangle\). \(\langle5,-9,7\rangle\times\langle1,-2,2\rangle=\langle-4,-3,-1\rangle\), so \(d=\dfrac{\sqrt{26}}3\). Base \(|AB|=6\): area \(=6\cdot\dfrac{\sqrt{26}}3=2\sqrt{26}\) sq units.')

# Section E
q(36, 313, 'random-variable', 4, r'<b>Self-study hours.</b> A student spends \(X\) hours a day on self-study, with \(P(X=x)=kx^2\) for \(x=1,2,3\), \(2kx\) for \(x=4,5,6\), and 0 otherwise.<br>(i) Write the probability distribution as a table. [1]<br>(ii) Find \(k\). [1]<br>(iii)(a) Find the mean number of hours. [2]<br>OR (iii)(b) Find \(P(1<X<6)\). [2]',
  scheme=[(r'(i) \(k,4k,9k,8k,10k,12k\)', 1), (r'(ii) \(44k=1\Rightarrow k=\dfrac1{44}\)', 1), (r'(iii)(a) \(190k=\dfrac{95}{22}\) (or (b): \(31k=\dfrac{31}{44}\))', 2)],
  model=r'(i) \(X=1,\dots,6\) with probabilities \(k,4k,9k,8k,10k,12k\). (ii) They add to \(44k=1\), so \(k=\dfrac1{44}\). (iii)(a) Mean \(=k(1+8+27+32+50+72)=190k=\dfrac{95}{22}\) hours. (iii)(b) \(P(2\le X\le5)=(4+9+8+10)k=\dfrac{31}{44}\).')
q(37, 309, 'separable', 4, r'<b>Bacteria growth.</b> A bacteria population \(P\) grows by \(\dfrac{dP}{dt}=kP\).<br>(i) Find the general solution as an exponential function of \(t\). [2]<br>(ii) \(P=1000\) at \(t=0\) and \(2000\) at \(t=1\). Find \(k\). [2]',
  scheme=[(r'(i) \(\displaystyle\int\frac{dP}P=\int k\,dt\)', 1), (r'\(P=Ce^{kt}\)', 1), (r'(ii) \(C=1000\)', 1), (r'\(k=\log2\)', 1)],
  model=r'(i) Separating, \(\log P=kt+c\), so \(P=Ce^{kt}\). (ii) \(t=0\): \(C=1000\). \(t=1\): \(2000=1000e^k\), so \(k=\log2\).')
q(38, 304, 'linear-system', 4, r'<b>Scholarships.</b> A school gives ₹3,000 a month to each girl-child scholar and ₹4,000 to each merit scholar. 50 students got scholarships and the monthly cost was ₹1,80,000.<br>(i) Write the information as a matrix equation. [1]<br>(ii) Is the system consistent? [1]<br>(iii)(a) Using matrices, find the number of each kind of scholarship. [2]<br>OR (iii)(b) If the two amounts were interchanged, what would the monthly cost be? [2]',
  scheme=[(r'(i) \(\begin{bmatrix}1&1\\3&4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=\begin{bmatrix}50\\180\end{bmatrix}\)', 1), (r'(ii) \(|A|=1\ne0\): consistent', 1), (r'(iii)(a) \(X=A^{-1}B\): 20 girl-child, 30 merit (or (b): ₹1,70,000)', 2)],
  model=r'(i) \(x+y=50\) and \(3x+4y=180\) (in thousands): \(\begin{bmatrix}1&1\\3&4\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}=\begin{bmatrix}50\\180\end{bmatrix}\). (ii) \(|A|=1\ne0\), so a unique solution: consistent. (iii)(a) \(A^{-1}=\begin{bmatrix}4&-1\\-3&1\end{bmatrix}\), \(X=\begin{bmatrix}200-180\\-150+180\end{bmatrix}=\begin{bmatrix}20\\30\end{bmatrix}\): 20 girl-child and 30 merit scholarships. (iii)(b) \(20(4000)+30(3000)=₹1,70,000\).')
P.save()
