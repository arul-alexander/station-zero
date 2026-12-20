from lib import Paper
P = Paper(2026, '65/3/1')
q = P.q

# Section A
q(1, 302, 'domain-range', 1, r'The domain of \(f(x)=\cos^{-1}(2x-5)\) is',
  [r'\([-1,1]\)', r'\([4,6]\)', r'\([-7,-3]\)', r'\([2,3]\)'], 'D',
  model=r'Need \(-1\le2x-5\le1\), so \(4\le2x\le6\) and \(2\le x\le3\).')
q(2, 304, 'inverse', 1, r'\(A^2=4A+3I\) and \(A^{-1}=xA+yI\). Find \(x+y\).', ['−1', '1', r'\(\dfrac53\)', '7'], 'A',
  model=r'Multiply \(A^2=4A+3I\) by \(A^{-1}\): \(A=4I+3A^{-1}\), so \(A^{-1}=\dfrac13A-\dfrac43I\). Then \(x+y=\dfrac13-\dfrac43=-1\).')
q(3, 303, 'transpose', 1, r"\(A\) and \(B\) are skew-symmetric matrices of the same order. Then \(AB'+BA'\) is",
  ['a symmetric matrix', 'a skew-symmetric matrix', 'the null matrix', 'the identity matrix'], 'A',
  model=r"\((AB'+BA')'=BA'+AB'\), the same matrix, so it is symmetric. (With \(A'=-A\), \(B'=-B\) it equals \(-(AB+BA)\).)")
q(4, 303, 'operations', 1, r'\(\begin{bmatrix}4\\1\\3\end{bmatrix}A=\begin{bmatrix}-4&8&4\\-1&2&1\\-3&6&3\end{bmatrix}\). The order of \(A\) is',
  [r'\(3\times1\)', r'\(1\times3\)', r'\(1\times1\)', r'\(3\times3\)'], 'B',
  model=r'A \(3\times1\) matrix times \(A\) gives \(3\times3\), so \(A\) is \(1\times3\) (here \(A=[-1\ \ 2\ \ 1]\)).')
q(5, 303, 'operations', 1, r'A square matrix \(A\) has \(A^2=A\) and \((I-A)^3=xA+I\). Find \(x\).', ['7', '5', '−7', '−1'], 'D',
  model=r'\((I-A)^2=I-2A+A^2=I-A\), so \(I-A\) also squares to itself and \((I-A)^3=I-A\). Then \(xA+I=I-A\), \(x=-1\).')
q(6, 304, 'inverse', 1, r'\(B(\operatorname{adj}B)=\begin{bmatrix}\frac13&0&0\\0&\frac13&0\\0&0&\frac13\end{bmatrix}\). Find \(\det(B^{-1})\).',
  [r'\(\dfrac13\)', r'\(\dfrac19\)', '3', '9'], 'C',
  model=r'\(B(\operatorname{adj}B)=|B|I\), so \(|B|=\dfrac13\) and \(|B^{-1}|=\dfrac1{|B|}=3\).')
q(7, 305, 'continuity', 1, r'Find \(k\) for which \(f(x)=\begin{cases}x^2\sin\dfrac1x,&x\ne0\\k(x+1),&x=0\end{cases}\) is continuous.',
  [r'\(\dfrac14\)', '2', r'\(\dfrac12\)', '0'], 'D',
  model=r'\(|x^2\sin\frac1x|\le x^2\to0\), so the limit at 0 is 0. \(f(0)=k(0+1)=k\), so \(k=0\).')
q(8, 305, 'inverse-trig-derivative', 1, r'If \(\sin^{-1}x=y\), then \(\dfrac{dy}{dx}=\)',
  [r'\(\cos^{-1}x\)', r'\(\cos y\)', r'\(\dfrac1{1-x^2}\)', r'\(\sec y\)'], 'D',
  model=r'\(x=\sin y\), so \(\dfrac{dx}{dy}=\cos y\) and \(\dfrac{dy}{dx}=\dfrac1{\cos y}=\sec y\) (which is \(\dfrac1{\sqrt{1-x^2}}\)).')
q(9, 306, 'rate', 1, r'Find the rate of change of the volume of a sphere with respect to its diameter when the radius is 5 cm.',
  [r'\(400\pi\) cm³/cm', r'\(100\pi\) cm³/cm', r'\(50\pi\) cm³/cm', r'\(25\pi\) cm³/cm'], 'C',
  model=r'In terms of the diameter, \(V=\dfrac{\pi D^3}6\), so \(\dfrac{dV}{dD}=\dfrac{\pi D^2}2=\dfrac{\pi(100)}2=50\pi\) at \(D=10\).')
q(10, 307, 'substitution', 1, r'\(\displaystyle\int\frac{dx}{2^x+2^{-x}}=\)',
  [r'\(\tan^{-1}(2^x)+C\)', r'\(\tan^{-1}(2^{-x})+C\)', r'\(\dfrac{\tan^{-1}(2^x)}{\log2}+C\)', r'\((\log2)\tan^{-1}(2^x)+C\)'], 'C',
  model=r'Write it as \(\displaystyle\int\frac{2^x}{(2^x)^2+1}dx\) and put \(t=2^x\), \(dt=2^x\log2\,dx\): \(\dfrac1{\log2}\displaystyle\int\frac{dt}{1+t^2}=\dfrac{\tan^{-1}(2^x)}{\log2}+C\).')
q(11, 307, 'properties', 1, r'\(\displaystyle\int_{-1}^1(1-|x|)\,dx=\)',
  [r'\(2\displaystyle\int_0^1(1+x)\,dx\)', r'\(2\displaystyle\int_{-1}^0(1+x)\,dx\)', '0', r'\(2\displaystyle\int_{-1}^0(1-x)\,dx\)'], 'B',
  model=r'\(1-|x|\) is even, so the integral is twice either half. On \([-1,0]\), \(|x|=-x\) and \(1-|x|=1+x\). (Value 1.)')
q(12, 308, 'area-curve', 1, r'In the circle \(x^2+y^2=9\), the region above the line \(y=1\) is shaded. Its area is',
  [r'\(\displaystyle\int_1^3\sqrt{9-y^2}\,dy\)', r'\(2\displaystyle\int_1^3\sqrt{9-y^2}\,dy\)', r'\(\displaystyle\int_0^3\sqrt{9-x^2}\,dx\)', r'\(2\displaystyle\int_0^3\sqrt{9-x^2}\,dx\)'], 'B',
  model=r'Slice horizontally from \(y=1\) to \(y=3\). At height \(y\) the strip runs from \(-\sqrt{9-y^2}\) to \(\sqrt{9-y^2}\), width \(2\sqrt{9-y^2}\).')
q(13, 309, 'homogeneous', 1, r'\(\dfrac{dy}{dx}=F(x,y)\) is a homogeneous differential equation for which of these?<br>(i) \(F=3x+2y\) (ii) \(F=\sin\dfrac yx+\log y-\log x\) (iii) \(F=e^{y/x}+1\) (iv) \(F=\sqrt{x^2+y^2}-y\)',
  ['(i) and (ii)', '(i), (ii) and (iii)', '(ii), (iii) and (iv)', '(ii) and (iii)'], 'D',
  model=r'\(F\) must be homogeneous of degree 0 (a function of \(\dfrac yx\) only). (ii) is \(\sin\dfrac yx+\log\dfrac yx\) and (iii) is \(e^{y/x}+1\). (i) and (iv) have degree 1.')
q(14, 310, 'dot', 1, r'For any two vectors \(\vec a\) and \(\vec b\), which is always true?',
  [r'\(\vec a\cdot\vec b\le|\vec a||\vec b|\)', r'\(|\vec a+\vec b|\ge|\vec a|+|\vec b|\)', r'\(|\vec a-\vec b|=|\vec a|-|\vec b|\)', r'\(|\vec a\times\vec b|\ge|\vec a||\vec b|\)'], 'A',
  model=r'\(\vec a\cdot\vec b=|\vec a||\vec b|\cos\theta\le|\vec a||\vec b|\). (B) reverses the triangle inequality; (C) fails in general; (D) fails since \(|\sin\theta|\le1\).')
q(15, 310, 'dot', 1, r'\((\vec a+\vec b)\cdot(\vec a-\vec b)=198\) and \(|\vec a|=10|\vec b|\). Then',
  [r'\(|\vec a|=\sqrt2\)', r'\(|\vec b|=\sqrt2\)', r'\(|\vec b|=10\sqrt2\)', r'\(|\vec a|=\dfrac{10}{\sqrt2}\)'], 'B',
  model=r'\(|\vec a|^2-|\vec b|^2=100|\vec b|^2-|\vec b|^2=99|\vec b|^2=198\), so \(|\vec b|=\sqrt2\) (and \(|\vec a|=10\sqrt2\)).')
q(16, 311, 'angle', 1, r'\(l_1,m_1,n_1\) and \(l_2,m_2,n_2\) are direction cosines of lines \(L_1\), \(L_2\), and \(\theta\) is the acute angle between them. Then',
  [r'\(\cos\theta=l_1l_2+m_1m_2+n_1n_2\)', r'\(\sin\theta=l_1l_2+m_1m_2+n_1n_2\)', r'\(\tan\theta=\dfrac{l_1}{l_2}+\dfrac{m_1}{m_2}+\dfrac{n_1}{n_2}\)', r'\(\cos\theta=|l_1l_2+m_1m_2+n_1n_2|\)'], 'D',
  model=r'\(l_1l_2+m_1m_2+n_1n_2\) can be negative (obtuse angle). For the acute angle take its absolute value.')
q(17, 311, 'direction', 1, r'Lines \(l_1\) and \(l_2\) have direction ratios \(\langle12,-3,9\rangle\) and \(\langle4,q,-p\rangle\). For which \(p,q\) are they parallel?',
  ['p = −1, q = 3', 'p = 3, q = 1', 'p = −3, q = −1', 'p = −1, q = −3'], 'C',
  model=r'Parallel means proportional: \(\dfrac4{12}=\dfrac q{-3}=\dfrac{-p}9=\dfrac13\). So \(q=-1\) and \(p=-3\).')
q(18, 313, 'independent', 1, r'\(E\), \(F\) are independent, \(P(E)=\dfrac3{10}\), \(P(E\cup F)=\dfrac12\). Find \(P(E|F)-P(F|E)\).',
  [r'\(\dfrac27\)', r'\(\dfrac3{35}\)', r'\(\dfrac1{70}\)', r'\(\dfrac17\)'], 'C',
  model=r'\(\dfrac12=\dfrac3{10}+P(F)-\dfrac3{10}P(F)\) gives \(P(F)=\dfrac27\). Independence: \(P(E|F)=P(E)=\dfrac3{10}\), \(P(F|E)=P(F)=\dfrac27\). Difference \(\dfrac{21-20}{70}=\dfrac1{70}\).')
q(19, 309, 'separable', 1, r'Assertion (A): One particular solution of \(\dfrac{dy}{dx}=e^{x+y}\) is \(e^x+e^{-y}=-2\).<br>Reason (R): \(e^x+e^{-y}=C\) is the general solution of \(\dfrac{dy}{dx}=e^{x+y}\).',
  ans='D', ar=True,
  model=r'(R) is true: \(e^{-y}dy=e^xdx\) gives \(-e^{-y}=e^x+c\). (A) is false: \(e^x+e^{-y}\) is always positive, so it can never equal \(-2\).')
q(20, 310, 'basics', 1, r'Assertion (A): For \(\vec a\ne\vec0\), the vectors \(\vec a\) and \(-2\vec a\) are collinear.<br>Reason (R): \(\vec a\cdot(-2\vec a)=0\).',
  ans='C', ar=True,
  model=r'(A) is true: \(-2\vec a\) is a scalar multiple of \(\vec a\). (R) is false: \(\vec a\cdot(-2\vec a)=-2|\vec a|^2\ne0\).')

# Section B
q(21, 305, 'parametric', 2, r'\(x=t+\dfrac1t\), \(y=t-\dfrac1t\). Find \(\dfrac{dy}{dx}\) at \(t=2\).',
  scheme=[(r'\(\dfrac{dx}{dt}=1-\dfrac1{t^2}\)', 0.5), (r'\(\dfrac{dy}{dt}=1+\dfrac1{t^2}\)', 0.5), (r'\(\dfrac{dy}{dx}=\dfrac{t^2+1}{t^2-1}\)', 0.5), (r'At \(t=2\): \(\dfrac53\)', 0.5)],
  model=r'\(\dfrac{dy}{dx}=\dfrac{1+1/t^2}{1-1/t^2}=\dfrac{t^2+1}{t^2-1}\). At \(t=2\): \(\dfrac53\).')
q(22, 306, 'increasing', 2, r'Find the sub-interval(s) of \(\left(0,\dfrac\pi2\right)\) in which \(f(x)=\tan x-4x\) is increasing.',
  scheme=[(r"\(f'(x)=\sec^2x-4\)", 1), (r"\(f'(x)=0\) at \(x=\dfrac\pi3\)", 0.5), (r'Increasing on \(\left(\dfrac\pi3,\dfrac\pi2\right)\)', 0.5)],
  model=r"\(f'(x)=\sec^2x-4>0\) when \(\sec x>2\), i.e. \(\cos x<\dfrac12\), i.e. \(x>\dfrac\pi3\). So \(f\) increases on \(\left(\dfrac\pi3,\dfrac\pi2\right)\).")
q('23a', 302, 'properties', 2, r'Find \(\sin\left[\cot^{-1}\left(\sqrt2\cos(\tan^{-1}1)\right)\right]\).',
  scheme=[(r'\(\tan^{-1}1=\dfrac\pi4\), \(\sqrt2\cos\dfrac\pi4=1\)', 1), (r'\(\sin(\cot^{-1}1)=\sin\dfrac\pi4=\dfrac1{\sqrt2}\)', 1)],
  model=r'\(\tan^{-1}1=\dfrac\pi4\) and \(\sqrt2\cdot\dfrac1{\sqrt2}=1\). Then \(\cot^{-1}1=\dfrac\pi4\) and \(\sin\dfrac\pi4=\dfrac1{\sqrt2}\).')
q('23b', 301, 'equivalence', 2, r'On \(A=\{1,2,3\}\), \(R=\{(1,1),(3,3),(1,2)\}\). Is \(R\) symmetric? Find the smallest relation \(R_1\) for which \(R\cup R_1\) is an equivalence relation on \(A\).',
  scheme=[(r'\((1,2)\in R\) but \((2,1)\notin R\): not symmetric', 1), (r'\(R_1=\{(2,2),(2,1)\}\)', 1)],
  model=r'Not symmetric: \((1,2)\in R\) but \((2,1)\notin R\). Reflexivity needs \((2,2)\); symmetry needs \((2,1)\). Then \(\{(1,1),(2,2),(3,3),(1,2),(2,1)\}\) is transitive too, so \(R_1=\{(2,2),(2,1)\}\).')
q(24, 310, 'dot', 2, r'For unit vectors \(\vec a\) and \(\vec b\), \(|\vec a+2\vec b|=|2\vec a-\vec b|\). Find the angle between them.',
  scheme=[(r'Square both sides', 0.5), (r'\(|\vec a|^2+4|\vec b|^2+4\vec a\cdot\vec b=4|\vec a|^2+|\vec b|^2-4\vec a\cdot\vec b\)', 0.5), (r'\(\vec a\cdot\vec b=0\)', 0.5), (r'Angle \(\dfrac\pi2\)', 0.5)],
  model=r'Squaring: \(1+4+4\vec a\cdot\vec b=4+1-4\vec a\cdot\vec b\), so \(8\vec a\cdot\vec b=0\). The angle is \(\dfrac\pi2\).')
q('25a', 311, 'angle', 2, r'The lines \(\dfrac{x-3}1=\dfrac{1-y}1=\dfrac{z+2}p\) and \(\dfrac{2-x}3=\dfrac{y+1}5=\dfrac{z+56}{2p}\) are perpendicular. Find \(p\).',
  scheme=[(r'Direction ratios \(\langle1,-1,p\rangle\)', 0.5), (r'and \(\langle-3,5,2p\rangle\)', 0.5), (r'\(-3-5+2p^2=0\)', 0.5), (r'\(p=\pm2\)', 0.5)],
  model=r'Rewrite \(1-y\) as \(-(y-1)\) and \(2-x\) as \(-(x-2)\): direction ratios \(\langle1,-1,p\rangle\) and \(\langle-3,5,2p\rangle\). Perpendicular: \(-3-5+2p^2=0\), so \(p=\pm2\).')
q('25b', 311, 'line', 2, r'Find the vector equation of the line through the origin perpendicular to \(\vec r=2\hat i-\hat j+2\hat k+\lambda(3\hat i+4\hat j+2\hat k)\) and \(\vec r=\mu(\hat i-\hat j+\hat k)\).',
  scheme=[(r'\((3\hat i+4\hat j+2\hat k)\times(\hat i-\hat j+\hat k)=6\hat i-\hat j-7\hat k\)', 1.5), (r'\(\vec r=\delta(6\hat i-\hat j-7\hat k)\)', 0.5)],
  model=r'A direction perpendicular to both is the cross product \((4+2)\hat i-(3-2)\hat j+(-3-4)\hat k=6\hat i-\hat j-7\hat k\). Line: \(\vec r=\delta(6\hat i-\hat j-7\hat k)\).')

# Section C
q('26a', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{dx}{x^{1/2}+x^{1/3}}\).',
  scheme=[(r'Put \(x=t^6\), \(dx=6t^5dt\)', 1), (r'\(6\displaystyle\int\frac{t^3}{t+1}dt=6\int\left(t^2-t+1-\frac1{t+1}\right)dt\)', 1), (r'\(2x^{1/2}-3x^{1/3}+6x^{1/6}-6\log|x^{1/6}+1|+C\)', 1)],
  model=r'With \(x=t^6\): \(\displaystyle\int\frac{6t^5}{t^3+t^2}dt=6\int\frac{t^3}{t+1}dt=6\left(\frac{t^3}3-\frac{t^2}2+t-\log|t+1|\right)+C\). Back in \(x\): \(2\sqrt x-3x^{1/3}+6x^{1/6}-6\log|x^{1/6}+1|+C\).')
q('26b', 307, 'parts', 3, r'Find \(\displaystyle\int\tan^{-1}\left(\frac{1-x}{1+x}\right)dx\).',
  scheme=[(r'\(\tan^{-1}\dfrac{1-x}{1+x}=\dfrac\pi4-\tan^{-1}x\)', 1), (r'\(\dfrac{\pi x}4-\left[x\tan^{-1}x-\displaystyle\int\frac{x}{1+x^2}dx\right]\)', 1.5), (r'\(\dfrac{\pi x}4-x\tan^{-1}x+\dfrac12\log(1+x^2)+C\)', 0.5)],
  model=r'Since \(\tan^{-1}1-\tan^{-1}x=\tan^{-1}\dfrac{1-x}{1+x}\), the integrand is \(\dfrac\pi4-\tan^{-1}x\). By parts, \(\displaystyle\int\tan^{-1}x\,dx=x\tan^{-1}x-\frac12\log(1+x^2)\). Answer: \(\dfrac{\pi x}4-x\tan^{-1}x+\dfrac12\log(1+x^2)+C\).')
q(27, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^\pi\frac{\sin^{2026}x}{\sin^{2026}x+\cos^{2026}x}\,dx\).',
  scheme=[(r'\(I=2\displaystyle\int_0^{\pi/2}\frac{\sin^{2026}x}{\sin^{2026}x+\cos^{2026}x}dx\)', 1), (r'\(I=2\displaystyle\int_0^{\pi/2}\frac{\cos^{2026}x}{\sin^{2026}x+\cos^{2026}x}dx\)', 1), (r'Adding: \(2I=2\cdot\dfrac\pi2\), \(I=\dfrac\pi2\)', 1)],
  model=r'The integrand is unchanged by \(x\to\pi-x\) (even powers), so \(I=2\displaystyle\int_0^{\pi/2}\). On \([0,\frac\pi2]\), \(x\to\frac\pi2-x\) swaps sin and cos. Adding the two forms: \(2I=2\displaystyle\int_0^{\pi/2}1\,dx=\pi\), so \(I=\dfrac\pi2\).')
q('28a', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{\cos x}{(2+\sin x)(4+\sin x)}\,dx\).',
  scheme=[(r'Put \(\sin x=t\)', 1), (r'\(\dfrac12\displaystyle\int\left(\frac1{2+t}-\frac1{4+t}\right)dt=\frac12\log\left|\frac{2+t}{4+t}\right|\)', 1.5), (r'\(\dfrac12\log\left|\dfrac{2+\sin x}{4+\sin x}\right|+C\)', 0.5)],
  model=r'With \(t=\sin x\): \(\displaystyle\int\frac{dt}{(2+t)(4+t)}=\frac12\int\left(\frac1{2+t}-\frac1{4+t}\right)dt=\frac12\log\left|\frac{2+\sin x}{4+\sin x}\right|+C\).')
q('28b', 307, 'special', 3, r'Find \(\displaystyle\int\frac{x+3}{x^2+4x+5}\,dx\).',
  scheme=[(r'\(x+3=\dfrac12(2x+4)+1\)', 1), (r'\(\dfrac12\log|x^2+4x+5|+\displaystyle\int\frac{dx}{(x+2)^2+1}\)', 1), (r'\(\dfrac12\log|x^2+4x+5|+\tan^{-1}(x+2)+C\)', 1)],
  model=r'Split \(x+3=\dfrac12(2x+4)+1\). The first part gives \(\dfrac12\log(x^2+4x+5)\); the second is \(\displaystyle\int\frac{dx}{(x+2)^2+1}=\tan^{-1}(x+2)\). Answer: \(\dfrac12\log(x^2+4x+5)+\tan^{-1}(x+2)+C\).')
q('29a', 309, 'homogeneous', 3, r'Find the general solution of \(2x^2\dfrac{dy}{dx}=y^2+2xy\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac12\left(\dfrac yx\right)^2+\dfrac yx\)', 0.5), (r'Put \(y=vx\)', 0.5), (r'\(\displaystyle\int\frac{dv}{v^2}=\int\frac{dx}{2x}\)', 1), (r'\(-\dfrac xy=\dfrac12\log|x|+C\)', 1)],
  model=r'With \(y=vx\): \(v+x\dfrac{dv}{dx}=\dfrac{v^2}2+v\), so \(\dfrac{dv}{v^2}=\dfrac{dx}{2x}\) and \(-\dfrac1v=\dfrac12\log|x|+C\). Solution: \(-\dfrac xy=\dfrac12\log|x|+C\).')
q('29b', 309, 'separable', 3, r'Find the particular solution of \((x+1)\dfrac{dy}{dx}=2e^{-y}-1\), given \(y=0\) when \(x=0\).',
  scheme=[(r'\(\displaystyle\int\frac{e^y}{2-e^y}dy=\int\frac{dx}{x+1}\)', 1), (r'Put \(2-e^y=t\): \(-\log|t|=\log|x+1|-\log|c|\)', 0.5), (r'\((x+1)(2-e^y)=c\)', 1), (r'\(c=1\): \((x+1)(2-e^y)=1\)', 0.5)],
  model=r'\(\dfrac{dy}{2e^{-y}-1}=\dfrac{e^y\,dy}{2-e^y}\). Integrating: \(-\log|2-e^y|=\log|x+1|-\log c\), so \((x+1)(2-e^y)=c\). At \(x=0,y=0\): \(c=1\). Solution: \((x+1)(2-e^y)=1\).')
q(30, 305, 'log-diff', 3, r'If \((\sin x)^y=y^{\cos x}\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(y\log\sin x=\cos x\log y\)', 1), (r"\(y\cot x+y'\log\sin x=\dfrac{\cos x}y\,y'-\sin x\log y\)", 1.5), (r'\(\dfrac{dy}{dx}=\dfrac{y(y\cot x+\sin x\log y)}{\cos x-y\log\sin x}\)', 0.5)],
  model=r"Take logs: \(y\log\sin x=\cos x\log y\). Differentiate: \(y'\log\sin x+y\cot x=-\sin x\log y+\dfrac{\cos x}y\,y'\). Collect \(y'\): \(\dfrac{dy}{dx}=\dfrac{y(y\cot x+\sin x\log y)}{\cos x-y\log\sin x}\).")
q(31, 313, 'independent', 3, r'Robotic knee replacement surgeries have a 90% success rate. One day, robotic surgery was done on three patients, one after another, with success or failure of each independent of the others. Find the probability that (i) exactly one surgery succeeds; (ii) at most two surgeries succeed.',
  scheme=[(r'\(P(S)=\dfrac9{10}\), \(P(F)=\dfrac1{10}\)', 0.5), (r'(i) \(3\cdot\dfrac9{10}\cdot\dfrac1{10}\cdot\dfrac1{10}=\dfrac{27}{1000}\)', 1), (r'All three succeed: \(\dfrac{729}{1000}\)', 1), (r'(ii) \(1-\dfrac{729}{1000}=\dfrac{271}{1000}\)', 0.5)],
  model=r'(i) The one success can be any of the three patients: \(3\times0.9\times0.1\times0.1=\dfrac{27}{1000}\). (ii) "At most two" is the complement of "all three": \(1-0.9^3=1-\dfrac{729}{1000}=\dfrac{271}{1000}\).')

# Section D
q(32, 301, 'function-types', 5, r'Show that \(f:\mathbb R\to\mathbb R\), \(f(x)=\dfrac{x}{\sqrt{1+x^2}}\), is one-one but not onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow x_1,x_2\) have the same sign', 1), (r'\(x_1^2(1+x_2^2)=x_2^2(1+x_1^2)\Rightarrow x_1=x_2\): one-one', 1.5), (r'\(y=\dfrac x{\sqrt{1+x^2}}\Rightarrow x=\pm\sqrt{\dfrac{y^2}{1-y^2}}\)', 1), (r'Defined only for \(y\in(-1,1)\): range \((-1,1)\)', 1), (r'Range \(\ne\) codomain: not onto', 0.5)],
  model=r'One-one: if \(\dfrac{x_1}{\sqrt{1+x_1^2}}=\dfrac{x_2}{\sqrt{1+x_2^2}}\), both have the same sign; squaring, \(x_1^2+x_1^2x_2^2=x_2^2+x_1^2x_2^2\), so \(x_1^2=x_2^2\) and (same sign) \(x_1=x_2\). Not onto: \(|f(x)|=\dfrac{|x|}{\sqrt{1+x^2}}<1\), so the range is \((-1,1)\); for example 2 has no pre-image.')
q(33, 312, 'corner-point', 5, r'Solve graphically: maximise \(Z=600x+400y\) subject to \(x+2y\le12\), \(4x+5y\ge20\), \(2x+y\le12\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and shaded feasible region', 3), (r'Corner points \((4,4),(6,0),(5,0),(0,4),(0,6)\) with \(Z\) values', 1.5), (r'Max \(Z=4000\) at \((4,4)\)', 0.5)],
  model=r'\(x+2y=12\) and \(2x+y=12\) meet at \((4,4)\). The region is bounded, with corners \((5,0)\): 3000; \((6,0)\): 3600; \((4,4)\): 4000; \((0,6)\): 2400; \((0,4)\): 1600. Maximum \(Z=4000\) at \(x=4,\ y=4\).')
q('34a', 304, 'linear-system', 5, r'At a showroom opening, 60 vouchers worth ₹1,000 and ₹500 were given out in a lucky draw. The number of ₹1,000 vouchers plus 3 times the number of ₹500 vouchers is 100. Write this as a system of linear equations and find the number of each voucher by the matrix method.',
  scheme=[(r'\(x+y=60,\ x+3y=100\)', 1), (r'\(AX=B\Rightarrow X=A^{-1}B\)', 1), (r'\(|A|=2\ne0\)', 0.5), (r'\(A^{-1}=\dfrac12\begin{bmatrix}3&-1\\-1&1\end{bmatrix}\)', 1.5), (r'\(x=40,\ y=20\)', 1)],
  model=r'\(x+y=60\), \(x+3y=100\): \(A=\begin{bmatrix}1&1\\1&3\end{bmatrix}\), \(|A|=2\), \(A^{-1}=\dfrac12\begin{bmatrix}3&-1\\-1&1\end{bmatrix}\). \(X=A^{-1}\begin{bmatrix}60\\100\end{bmatrix}=\dfrac12\begin{bmatrix}80\\40\end{bmatrix}\): 40 vouchers of ₹1,000 and 20 of ₹500.')
q('34b', 304, 'inverse', 5, r'\(P=\begin{bmatrix}2&-1\\3&4\end{bmatrix}\), \(Q=\begin{bmatrix}5&2\\7&4\end{bmatrix}\), \(R=\begin{bmatrix}2&5\\3&8\end{bmatrix}\). Find \(S\) such that \(PQ-RS\) is the null matrix.',
  scheme=[(r'\(PQ=\begin{bmatrix}3&0\\43&22\end{bmatrix}\)', 1), (r'\(RS=PQ\Rightarrow S=R^{-1}PQ\)', 1), (r'\(R^{-1}=\begin{bmatrix}8&-5\\-3&2\end{bmatrix}\)', 1.5), (r'\(S=\begin{bmatrix}-191&-110\\77&44\end{bmatrix}\)', 1.5)],
  model=r'\(PQ=\begin{bmatrix}10-7&4-4\\15+28&6+16\end{bmatrix}=\begin{bmatrix}3&0\\43&22\end{bmatrix}\). \(|R|=1\), \(R^{-1}=\begin{bmatrix}8&-5\\-3&2\end{bmatrix}\). \(S=R^{-1}PQ=\begin{bmatrix}24-215&-110\\-9+86&44\end{bmatrix}=\begin{bmatrix}-191&-110\\77&44\end{bmatrix}\).')
q('35a', 311, 'shortest-distance', 5, r'Write the lines \(l_1:\dfrac{x+3}{-3}=\dfrac{y-1}1=\dfrac{z-5}5\) and \(l_2:\dfrac{x+1}{-1}=\dfrac{2-y}{-2}=\dfrac{z-5}5\) in vector form, and check whether they intersect.',
  scheme=[(r'\(l_1:\vec r=(-3\hat i+\hat j+5\hat k)+\lambda(-3\hat i+\hat j+5\hat k)\)', 1), (r'\(l_2:\vec r=(-\hat i+2\hat j+5\hat k)+\mu(-\hat i+2\hat j+5\hat k)\)', 1), (r'\(\vec a_2-\vec a_1=2\hat i+\hat j\)', 1), (r'\(\vec b_1\times\vec b_2=-5\hat i+10\hat j-5\hat k\)', 1), (r'\((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=0\): they intersect', 1)],
  model=r'\(\dfrac{2-y}{-2}=\dfrac{y-2}2\), so \(l_2\) passes through \((-1,2,5)\) with direction \(\langle-1,2,5\rangle\). \(\vec a_2-\vec a_1=2\hat i+\hat j\), \(\vec b_1\times\vec b_2=-5\hat i+10\hat j-5\hat k\), and \((2)(-5)+(1)(10)+0=0\). The lines are not parallel and the shortest distance is 0, so they intersect.')
q('35b', 311, 'shortest-distance', 5, r'Opposite sides of a square lie along \(\vec r=\hat i+2\hat j-4\hat k+\lambda(2\hat i+3\hat j+6\hat k)\) and \(\vec r=3\hat i+3\hat j-5\hat k+\mu(2\hat i+3\hat j+6\hat k)\). The other pair of sides has direction ratios \(\langle-3,6,p\rangle\). Find the area of the square and \(p\).',
  scheme=[(r'\(\vec a_2-\vec a_1=2\hat i+\hat j-\hat k\)', 1), (r'\((\vec a_2-\vec a_1)\times\vec b=9\hat i-14\hat j+4\hat k\)', 1), (r'Magnitude \(\sqrt{293}\)', 0.5), (r'Distance \(\dfrac{\sqrt{293}}7\) = side of the square', 0.5), (r'Area \(\dfrac{293}{49}\) sq units', 1), (r'\(-6+18+6p=0\Rightarrow p=-2\)', 1)],
  model=r'The side length is the distance between the parallel lines: \(\dfrac{|(\vec a_2-\vec a_1)\times\vec b|}{|\vec b|}=\dfrac{|9\hat i-14\hat j+4\hat k|}{7}=\dfrac{\sqrt{293}}7\). Area \(=\dfrac{293}{49}\) square units. Adjacent sides are perpendicular: \(2(-3)+3(6)+6p=0\), so \(p=-2\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Light poles.</b> Vertical poles 22 m and 16 m tall stand on opposite sides of a 20 m wide road. Two ladders of lengths \(l_1\) (to the top of the 22 m pole) and \(l_2\) (to the top of the 16 m pole) stand at a common point \(R\) on the road, \(x\) m from the smaller pole.<br>(i) Express \(p(x)=l_1+l_2\) in terms of \(x\). [1]<br>(ii) Find \(p\,\'(x)\). [1]<br>(iii)(a) Find \(x\) for which \(l_1^2+l_2^2\) is minimum. [2]<br>OR (iii)(b) If the 22 m pole is replaced by a 16 m pole, how far from either pole should the ladders stand so that the sum of the squares of their lengths is minimum? [2]'.replace("\\'", "'"),
  scheme=[(r'(i) \(p(x)=\sqrt{22^2+(20-x)^2}+\sqrt{16^2+x^2}\)', 1), (r"(ii) \(p'(x)=\dfrac{x-20}{\sqrt{x^2-40x+884}}+\dfrac{x}{\sqrt{x^2+256}}\)", 1), (r"(iii)(a) \(q=2x^2-40x+1140\), \(q'=0\Rightarrow x=10\), \(q''=4>0\) (or (b): 10 m)", 2)],
  model=r"(i) \(p(x)=\sqrt{x^2-40x+884}+\sqrt{x^2+256}\). (ii) \(p'(x)=\dfrac{x-20}{\sqrt{x^2-40x+884}}+\dfrac{x}{\sqrt{x^2+256}}\). (iii)(a) \(q(x)=l_1^2+l_2^2=2x^2-40x+1140\); \(q'=4x-40=0\) at \(x=10\) and \(q''=4>0\): minimum at \(x=10\) m. (iii)(b) \(r(y)=16^2+y^2+16^2+(20-y)^2=2y^2-40y+912\), minimum at \(y=10\): 10 m from each pole.")
q(37, 313, 'bayes', 4, r'<b>Drop a year or not?</b> Of the students taking an entrance exam, 40% had dropped a year after Class XII and the rest were regular students. 5% of the droppers and 10% of the regular students qualify.<br>(i) Find the probability that a randomly chosen student is a regular student. [1]<br>(ii) A student is chosen from the droppers. Find the probability that the student does not qualify. [1]<br>(iii)(a) A randomly chosen student qualified. Find the probability that the student is not a dropper. [2]<br>OR (iii)(b) A randomly chosen student did not qualify. Find the probability that the student is a regular student. [2]',
  scheme=[(r'(i) \(\dfrac35\)', 1), (r'(ii) \(\dfrac{95}{100}=\dfrac{19}{20}\)', 1), (r'(iii)(a) Bayes: \(\dfrac34\) (or (b): \(\dfrac{27}{46}\))', 2)],
  model=r'(i) \(1-0.4=\dfrac35\). (ii) \(1-0.05=\dfrac{19}{20}\). (iii)(a) \(P(\text{regular}|Q)=\dfrac{0.6\times0.1}{0.4\times0.05+0.6\times0.1}=\dfrac{0.06}{0.08}=\dfrac34\). (iii)(b) \(P(\text{regular}|Q\')=\dfrac{0.6\times0.9}{0.4\times0.95+0.6\times0.9}=\dfrac{0.54}{0.92}=\dfrac{27}{46}\).'.replace("\\'", "'"))
q(38, 308, 'area-curve', 4, r'<b>Triangular park.</b> A park is the triangle \(A(0,4)\), \(B(-2,0)\), \(C(3,0)\). The \(y\)-axis splits it into region \(OAC\) (ball games allowed) and region \(AOB\) (no running games).<br>(i) Write the equation of side \(AB\). [1]<br>(ii) Write the equation of side \(AC\). [1]<br>(iii)(a) Using integration, find the area of region \(OAC\). [2]<br>OR (iii)(b) Using integration, find the area of region \(AOB\). [2]',
  scheme=[(r'(i) \(2x-y+4=0\)', 1), (r'(ii) \(4x+3y=12\)', 1), (r'(iii)(a) \(\displaystyle\int_0^3\frac{12-4x}3dx=6\) (or (b): \(\displaystyle\int_{-2}^0(2x+4)dx=4\))', 2)],
  model=r'(i) Through \((-2,0)\) and \((0,4)\): \(y=2x+4\). (ii) Through \((3,0)\) and \((0,4)\): \(\dfrac x3+\dfrac y4=1\), i.e. \(4x+3y=12\). (iii)(a) \(\displaystyle\int_0^3\frac{12-4x}3dx=\frac13\left[12x-2x^2\right]_0^3=6\) sq units. (iii)(b) \(\displaystyle\int_{-2}^0(2x+4)dx=\left[x^2+4x\right]_{-2}^0=4\) sq units.')
P.save()
