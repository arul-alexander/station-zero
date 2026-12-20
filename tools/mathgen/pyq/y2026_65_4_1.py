from lib import Paper
P = Paper(2026, '65/4/1')
q = P.q

# Section A
q(1, 302, 'domain-range', 1, r'A graph is drawn only for \(|x|\ge1\). It starts at \((1,\tfrac\pi2)\) and falls towards the \(x\)-axis as \(x\to\infty\); for \(x\le-1\) it starts at \((-1,-\tfrac\pi2)\) and rises towards the \(x\)-axis as \(x\to-\infty\). It never touches \(y=0\). The graph is of',
  [r'\(y=\cos^{-1}x\)', r'\(y=\sec^{-1}x\)', r'\(y=\tan^{-1}x\)', r'\(y=\csc^{-1}x\)'], 'D',
  model=r'\(\csc^{-1}x\) has domain \(|x|\ge1\) and range \(\left[-\dfrac\pi2,\dfrac\pi2\right]-\{0\}\), with \(\csc^{-1}1=\dfrac\pi2\) and \(\csc^{-1}(-1)=-\dfrac\pi2\).')
q(2, 303, 'transpose', 1, r"\(A=[a_{ij}]\) is \(2\times2\) with \(a_{ij}=\dfrac{|i-3j|}2\). Then \(A'=\)",
  [r'\(\begin{bmatrix}1&\frac52\\\frac12&2\end{bmatrix}\)', r'\(\begin{bmatrix}1&\frac12\\\frac52&2\end{bmatrix}\)', r'\(\begin{bmatrix}2&\frac52\\\frac12&1\end{bmatrix}\)', r'\(\begin{bmatrix}2&\frac12\\\frac52&1\end{bmatrix}\)'], 'B',
  model=r"\(a_{11}=1\), \(a_{12}=\dfrac52\), \(a_{21}=\dfrac12\), \(a_{22}=2\). Transposing swaps \(a_{12}\) and \(a_{21}\): \(A'=\begin{bmatrix}1&\frac12\\\frac52&2\end{bmatrix}\).")
q(3, 302, 'principal-value', 1, r'The principal value of \(\sec^{-1}(\sqrt2)+2\csc^{-1}(-\sqrt2)\) is',
  [r'\(-\dfrac\pi2\)', r'\(-\dfrac\pi4\)', r'\(\dfrac\pi4\)', r'\(\dfrac\pi2\)'], 'B',
  model=r'\(\sec^{-1}\sqrt2=\dfrac\pi4\) and \(\csc^{-1}(-\sqrt2)=-\dfrac\pi4\). So \(\dfrac\pi4-\dfrac\pi2=-\dfrac\pi4\).')
q(4, 304, 'area', 1, r'The points \((2,3)\), \((0,4)\) and \((p,2)\) are collinear. Find \(p\).',
  [r'\(\dfrac47\)', r'\(-\dfrac37\)', '4', '−4'], 'C',
  model=r'Area zero: \(\begin{vmatrix}2&3&1\\0&4&1\\p&2&1\end{vmatrix}=2(4-2)-3(0-p)+(0-4p)=4-p=0\), so \(p=4\).')
q(5, 305, 'chain', 1, r'The derivative of \(e^{e^x}\) with respect to \(x\) is',
  [r'\(\log x\)', r'\(e^{e^x}\)', r'\(e^x\cdot e^{e^x}\)', r'\((e^x)^2\)'], 'C',
  model=r'Chain rule: \(\dfrac{d}{dx}e^{u}=e^u\dfrac{du}{dx}\) with \(u=e^x\): \(e^{e^x}\cdot e^x\).')
q(6, 306, 'rate', 1, r'The volume of a sphere changes at the same rate as its radius. Its surface area at that moment is',
  [r'\(4\pi\) sq units', '1 sq unit', '4 sq units', r'\(\pi\) sq units'], 'B',
  model=r'\(\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}=\dfrac{dr}{dt}\) gives \(4\pi r^2=1\), and \(4\pi r^2\) is the surface area.')
q(7, 305, 'continuity', 1, r'\(f(x)=\begin{cases}\dfrac{\sin x}x+\cos x,&x\ne0\\k,&x=0\end{cases}\) is continuous at \(x=0\). Find \(k\).',
  ['0', '−2', '−1', '2'], 'D',
  model=r'\(\lim_{x\to0}\left(\dfrac{\sin x}x+\cos x\right)=1+1=2\), so \(k=2\).')
q(8, 305, 'continuity', 1, r'The greatest integer function \(f(x)=[x]\), \(0<x<3\), is not differentiable at how many points?',
  ['only one point', 'only two points', 'no point', 'three points'], 'B',
  model=r'\([x]\) jumps at every integer. Inside \((0,3)\) the integers are 1 and 2, so it is not differentiable (not even continuous) at two points.')
q(9, 307, 'special', 1, r'\(\displaystyle\int\frac{dx}{\sqrt{25-16x^2}}=\)',
  [r'\(\dfrac15\sin^{-1}4x+C\)', r'\(\dfrac1{25}\sin^{-1}16x+C\)', r'\(\dfrac14\sin^{-1}\dfrac{4x}5+C\)', r'\(\dfrac1{16}\sin^{-1}\dfrac{4x}5+C\)'], 'C',
  model=r'\(\sqrt{25-16x^2}=4\sqrt{\left(\frac54\right)^2-x^2}\), so the integral is \(\dfrac14\sin^{-1}\dfrac{x}{5/4}=\dfrac14\sin^{-1}\dfrac{4x}5+C\).')
q(10, 307, 'definite', 1, r'\(\displaystyle\int_0^1\frac{dx}{e^x+e^{-x}}=\tan^{-1}e+k\). Find \(k\).',
  ['e', r'\(\dfrac\pi4\)', '0', r'\(-\dfrac\pi4\)'], 'D',
  model=r'\(\displaystyle\int\frac{e^x}{e^{2x}+1}dx=\tan^{-1}e^x\). From 0 to 1: \(\tan^{-1}e-\tan^{-1}1=\tan^{-1}e-\dfrac\pi4\).')
q(11, 308, 'area-curve', 1, r'The area bounded by \(y=x\), the \(x\)-axis, \(x=0\) and \(x=2\) is',
  ['2 sq units', r'\(\dfrac12\) sq unit', '1 sq unit', '4 sq units'], 'A',
  model=r'\(\displaystyle\int_0^2x\,dx=\left[\frac{x^2}2\right]_0^2=2\) (a triangle with base 2 and height 2).')
q(12, 309, 'order-degree', 1, r'Find the product of the order and degree of \(1+\left(\dfrac{dy}{dx}\right)^3=\lambda\left(\dfrac{d^3y}{dx^3}\right)^2\).',
  ['5', '6', '2', '3'], 'B',
  model=r'Highest derivative \(\dfrac{d^3y}{dx^3}\): order 3. Its power is 2: degree 2. Product 6.')
q(13, 309, 'linear', 1, 'Which of these is <b>not</b> a linear differential equation?',
  [r'\((1+x^2)dy+2xy\,dx=\cot x\,dx\)', r'\(y+\dfrac{d}{dx}(xy)=x(\sin x+\log x)\)', r'\(x(1+y^2)dx-y(1+x^2)dy=0\)', r'\(y\,dx-(x+3y^2)dy=0\)'], 'C',
  model=r'(C) gives \(\dfrac{dy}{dx}=\dfrac{x(1+y^2)}{y(1+x^2)}\), which has \(y^2\) and \(\frac1y\): not linear in \(y\), and solving for \(\frac{dx}{dy}\) gives \(x^2\) terms. (A) and (B) are linear in \(y\); (D) is linear in \(x\): \(\dfrac{dx}{dy}-\dfrac xy=3y\).')
q(14, 312, 'corner-point', 1, r'The region given by \(3x+y\ge3\), \(2x-y\ge-5\), \(x,y\ge0\) is',
  ['unbounded in the first quadrant', 'bounded in the first quadrant', 'unbounded in the second quadrant', 'bounded in the second quadrant'], 'A',
  model=r'With \(x,y\ge0\) the region is in the first quadrant. It lies above \(3x+y=3\) and below \(y=2x+5\), and both conditions hold for every large \(x\) (e.g. \((10,0)\)), so it is unbounded.')
q(15, 312, 'corner-point', 1, r'The feasible region of an LPP is \(OABC\) with \(O(0,0)\), \(A(0,5)\), \(B(3,4)\), \(C(5,0)\); side \(AB\) lies on the line through \((0,5)\) and \((15,0)\). For \(Z=px+qy\) (\(p,q>0\)), every point of segment \(AB\) gives the maximum. Then',
  [r'\(p=2q\)', r'\(p=3q\)', r'\(q=3p\)', r'\(q=2p\)'], 'C',
  model=r'\(AB\) lies on \(x+3y=15\). \(Z\) is the same all along it when \(Z\) is a multiple of \(x+3y\): \(p:q=1:3\), i.e. \(q=3p\). (Check: \(Z(A)=5q\), \(Z(B)=3p+4q\); equal gives \(q=3p\).)')
q(16, 310, 'cross', 1, r'\((3\hat i-2\hat j+5\hat k)\times(4\hat i+p\hat j+q\hat k)=\vec0\). Find \(p\) and \(q\).',
  [r'\(p=-\dfrac23,\ q=\dfrac53\)', r'\(p=-\dfrac83,\ q=\dfrac{20}3\)', r'\(p=\dfrac{20}3,\ q=-\dfrac83\)', r'\(p=0,\ q=0\)'], 'B',
  model=r'Zero cross product means parallel: \(\dfrac43=\dfrac p{-2}=\dfrac q5\). So \(p=-\dfrac83\), \(q=\dfrac{20}3\).')
q(17, 310, 'cross', 1, r'Find the area of \(\triangle ABC\) with \(A(0,1,1)\), \(B(2,0,-1)\), \(C(1,0,3)\).',
  [r'\(\dfrac{\sqrt{53}}2\) sq units', r'\(\sqrt{53}\) sq units', r'\(\dfrac{\sqrt{11}}2\) sq units', r'\(\sqrt{11}\) sq units'], 'A',
  model=r'\(\overrightarrow{AB}=2\hat i-\hat j-2\hat k\), \(\overrightarrow{AC}=\hat i-\hat j+2\hat k\). \(\overrightarrow{AB}\times\overrightarrow{AC}=-4\hat i-6\hat j-\hat k\), magnitude \(\sqrt{53}\). Area \(=\dfrac{\sqrt{53}}2\).')
q(18, 313, 'independent', 1, r'A box has 4 red, 5 blue and 1 green marble. A child draws a marble, notes its colour and puts it back. This is done 3 times. Find the probability that at least one marble is red.',
  [r'\(\dfrac{27}{125}\)', r'\(\dfrac8{125}\)', r'\(\dfrac2{125}\)', r'\(\dfrac{98}{125}\)'], 'D',
  model=r'Each draw is not red with probability \(\dfrac6{10}=\dfrac35\), independently. \(P(\text{no red})=\dfrac{27}{125}\), so \(P(\text{at least one red})=\dfrac{98}{125}\).')
q(19, 303, 'operations', 1, r'Assertion (A): If \(A\) and \(B\) are square matrices with \(AB\) and \(BA\) defined, \(AB\) need not equal \(BA\).<br>Reason (R): The product of two diagonal matrices of the same order is commutative.',
  ans='B', ar=True,
  model=r'Both are true: matrix multiplication is not commutative in general, and diagonal matrices do commute (multiply the diagonal entries). (R) is a special case, so it does not explain (A).')
q(20, 301, 'function-types', 1, r'Assertion (A): \(f:\mathbb N\to\mathbb N\), \(f(x)=x^3+2\), is one-one but not onto.<br>Reason (R): Some \(y\in\mathbb N\) (for example \(y=1\)) has no \(x=(y-2)^{1/3}\) in \(\mathbb N\), so no \(x\in\mathbb N\) gives \(f(x)=y\).',
  ans='A', ar=True,
  model=r'\(x^3+2\) is strictly increasing, so one-one. Values 1, 2, 4, ... are never reached (the smallest value is 3), which is exactly why \(f\) is not onto: (R) explains (A). (The board paper said "for every \(y\)"; that is too strong, since \(y=3\) does come from \(x=1\). The reason is reworded here.)')

# Section B
q(21, 302, 'principal-value', 2, r'Evaluate \(\tan^{-1}\left(-\dfrac1{\sqrt3}\right)+\cot^{-1}\left(\dfrac1{\sqrt3}\right)+\tan^{-1}\left(\sin\left(-\dfrac\pi2\right)\right)+\tan^{-1}\left(\tan\dfrac{2\pi}3\right)\).',
  scheme=[(r'\(-\dfrac\pi6+\dfrac\pi3-\dfrac\pi4-\dfrac\pi3\) (any three correct)', 1.5), (r'\(-\dfrac{5\pi}{12}\)', 0.5)],
  model=r'The terms are \(-\dfrac\pi6\), \(\dfrac\pi3\), \(\tan^{-1}(-1)=-\dfrac\pi4\), and \(\tan^{-1}\left(\tan\dfrac{2\pi}3\right)=\tan^{-1}(-\sqrt3)=-\dfrac\pi3\) (not \(\frac{2\pi}3\), which is outside the principal range). Sum \(-\dfrac{5\pi}{12}\).')
q('22a', 305, 'continuity', 2, r'Show that \(f(x)=\begin{cases}\dfrac{\cos x}{\frac\pi2-x},&x\ne\dfrac\pi2\\1,&x=\dfrac\pi2\end{cases}\) is continuous at \(x=\dfrac\pi2\).',
  scheme=[(r'\(\lim_{x\to\pi/2}f(x)=1\)', 1), (r'\(f(\pi/2)=1\)', 0.5), (r'Equal, so continuous', 0.5)],
  model=r'Put \(h=\dfrac\pi2-x\): \(\cos x=\sin h\), so \(f=\dfrac{\sin h}h\to1\) as \(h\to0\). This equals \(f\left(\frac\pi2\right)=1\), so \(f\) is continuous there.')
q('22b', 305, 'continuity', 2, r'Is \(f(x)=\begin{cases}x-1,&x<2\\2x-3,&x\ge2\end{cases}\) differentiable at \(x=2\)?',
  scheme=[(r'LHD \(=1\)', 1), (r'RHD \(=2\)', 0.5), (r'LHD \(\ne\) RHD: not differentiable', 0.5)],
  model=r'\(f\) is continuous at 2 (both pieces give 1). Left derivative: slope of \(x-1\) is 1. Right derivative: slope of \(2x-3\) is 2. They differ, so \(f\) is not differentiable at \(x=2\).')
q(23, 306, 'increasing', 2, r'Find the values of \(x\) for which \(f(x)=x^x\), \(x>0\), is increasing.',
  scheme=[(r"\(f'(x)=x^x(1+\log x)\)", 1), (r"\(f'(x)=0\Rightarrow x=\dfrac1e\)", 0.5), (r'Increasing on \(\left[\dfrac1e,\infty\right)\)', 0.5)],
  model=r"\(\log f=x\log x\), so \(f'(x)=x^x(1+\log x)\). Since \(x^x>0\), \(f'>0\) when \(\log x>-1\), i.e. \(x>\dfrac1e\). So \(f\) increases on \(\left[\dfrac1e,\infty\right)\).")
q(24, 310, 'basics', 2, r'\(A\), \(B\), \(C\) have position vectors \(3\hat i+\hat j\), \(5\hat i+6\hat j-3\hat k\) and \(4\hat j\). Show that they form an isosceles triangle.',
  scheme=[(r'\(\overrightarrow{AB}=2\hat i+5\hat j-3\hat k,\ \overrightarrow{BC}=-5\hat i-2\hat j+3\hat k,\ \overrightarrow{CA}=3\hat i-3\hat j\)', 1), (r'\(|AB|=|BC|=\sqrt{38},\ |CA|=\sqrt{18}\)', 0.5), (r'Two sides equal and they form a triangle: isosceles', 0.5)],
  model=r'\(|\overrightarrow{AB}|=\sqrt{4+25+9}=\sqrt{38}\), \(|\overrightarrow{BC}|=\sqrt{25+4+9}=\sqrt{38}\), \(|\overrightarrow{CA}|=\sqrt{9+9}=\sqrt{18}\). No side equals the sum of the other two, so the points form a triangle, and two of its sides are equal: isosceles.')
q('25a', 310, 'cross', 2, r'Two rods on the ground are along \(4\hat i-\hat j+3\hat k\) and \(-2\hat i+\hat j-2\hat k\). Find a vector for a flag-post of height 5 m standing perpendicular to both rods.',
  scheme=[(r'\(\vec a\times\vec b=-\hat i+2\hat j+2\hat k\)', 1), (r'\(5\dfrac{\vec a\times\vec b}{|\vec a\times\vec b|}=-\dfrac53\hat i+\dfrac{10}3\hat j+\dfrac{10}3\hat k\) (or its negative)', 1)],
  model=r'\(\vec a\times\vec b=\begin{vmatrix}\hat i&\hat j&\hat k\\4&-1&3\\-2&1&-2\end{vmatrix}=-\hat i+2\hat j+2\hat k\), magnitude 3. A vector of length 5 along it: \(\dfrac53(-\hat i+2\hat j+2\hat k)=-\dfrac53\hat i+\dfrac{10}3\hat j+\dfrac{10}3\hat k\) (or the opposite vector).')
q('25b', 311, 'direction', 2, r'A unit vector \(\vec a\) makes angle \(\dfrac\pi4\) with the \(x\)-axis, \(\dfrac\pi3\) with the \(y\)-axis and an acute angle \(\theta\) with the \(z\)-axis. Find \(\theta\) and the components of \(\vec a\).',
  scheme=[(r'\(\cos^2\frac\pi4+\cos^2\frac\pi3+\cos^2\theta=1\Rightarrow\cos\theta=\dfrac12\)', 1), (r'\(\theta=\dfrac\pi3\); components \(\dfrac1{\sqrt2},\dfrac12,\dfrac12\)', 1)],
  model=r'\(\dfrac12+\dfrac14+\cos^2\theta=1\), so \(\cos\theta=\dfrac12\) (acute) and \(\theta=\dfrac\pi3\). \(\vec a=\dfrac1{\sqrt2}\hat i+\dfrac12\hat j+\dfrac12\hat k\).')

# Section C
q('26a', 301, 'function-types', 3, r'\(A=\mathbb R-\{3\}\), \(B=\mathbb R-\{1\}\), \(f:A\to B\), \(f(x)=\dfrac{x-2}{x-3}\). Is \(f\) one-one and onto?',
  scheme=[(r'\(f(a)=f(b)\Rightarrow a=b\)', 1), (r'One-one', 0.5), (r'\(x=\dfrac{3y-2}{y-1}\) for every \(y\ne1\)', 1), (r'Range \(=\mathbb R-\{1\}=B\): onto', 0.5)],
  model=r'One-one: \(\dfrac{a-2}{a-3}=\dfrac{b-2}{b-3}\) gives \(ab-2b-3a+6=ab-3b-2a+6\), so \(a=b\). Onto: for \(y\ne1\), \(x=\dfrac{3y-2}{y-1}\) is in \(A\) (it is never 3) and \(f(x)=y\). So \(f\) is one-one and onto.')
q('26b', 301, 'equivalence', 3, r'\(n\) is a fixed positive integer and \(R=\{(x,y):x-y\text{ is divisible by }n\}\) on \(\mathbb Z\). Is \(R\) an equivalence relation?',
  scheme=[(r'Reflexive: \(a-a=0\) divisible by \(n\)', 0.5), (r'Symmetric: \(a-b=np\Rightarrow b-a=n(-p)\)', 1), (r'Transitive: \(a-c=(a-b)+(b-c)=n(p+r)\)', 1), (r'Equivalence relation', 0.5)],
  model=r'Reflexive: \(a-a=0=n\cdot0\). Symmetric: if \(a-b=np\), then \(b-a=n(-p)\). Transitive: if \(a-b=np\) and \(b-c=nr\), then \(a-c=n(p+r)\). So \(R\) is an equivalence relation.')
q(27, 303, 'operations', 3, r'\(A=\begin{bmatrix}3&2&0\\1&4&0\\0&0&5\end{bmatrix}\). Compute \(A^2-7A+10I\).',
  scheme=[(r'\(A^2=\begin{bmatrix}11&14&0\\7&18&0\\0&0&25\end{bmatrix}\)', 1.5), (r'Substitution', 1), (r'\(A^2-7A+10I=O\)', 0.5)],
  model=r'\(A^2=\begin{bmatrix}11&14&0\\7&18&0\\0&0&25\end{bmatrix}\). \(7A=\begin{bmatrix}21&14&0\\7&28&0\\0&0&35\end{bmatrix}\). \(A^2-7A+10I=\begin{bmatrix}0&0&0\\0&0&0\\0&0&0\end{bmatrix}\).')
q('28a', 305, 'implicit', 3, r'If \(xy=e^{x-y}\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(\log x+\log y=x-y\)', 1), (r"\(\dfrac1x+\dfrac{y'}y=1-y'\)", 1), (r'\(\dfrac{dy}{dx}=\dfrac{y(x-1)}{x(y+1)}\)', 1)],
  model=r"Take logs: \(\log x+\log y=x-y\). Differentiate: \(\dfrac1x+\dfrac{y'}y=1-y'\), so \(y'\left(\dfrac1y+1\right)=1-\dfrac1x\) and \(\dfrac{dy}{dx}=\dfrac{y(x-1)}{x(y+1)}\).")
q('28b', 305, 'inverse-trig-derivative', 3, r'Differentiate \(\tan^{-1}\left(\dfrac{\sqrt{1+x^2}-\sqrt{1-x^2}}{\sqrt{1+x^2}+\sqrt{1-x^2}}\right)\) with respect to \(\cos^{-1}x^2\).',
  scheme=[(r'Put \(x^2=\cos\theta\)', 0.5), (r'\(\sqrt{1\pm\cos\theta}\) in half angles: \(\tan^{-1}\left(\tan\left(\dfrac\pi4-\dfrac\theta2\right)\right)\)', 1.5), (r'\(y=\dfrac\pi4-\dfrac\theta2\Rightarrow\dfrac{dy}{d\theta}=-\dfrac12\)', 1)],
  model=r'With \(x^2=\cos\theta\) (so \(\theta=\cos^{-1}x^2\)): \(\sqrt{1+\cos\theta}=\sqrt2\cos\frac\theta2\), \(\sqrt{1-\cos\theta}=\sqrt2\sin\frac\theta2\). The fraction is \(\dfrac{\cos\frac\theta2-\sin\frac\theta2}{\cos\frac\theta2+\sin\frac\theta2}=\tan\left(\dfrac\pi4-\dfrac\theta2\right)\). So \(y=\dfrac\pi4-\dfrac\theta2\) and the derivative is \(-\dfrac12\).')
q(29, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=200x+120y\) subject to \(x+y\le300\), \(3x+y\le600\), \(x-y\ge-100\), \(x,y\ge0\).',
  scheme=[(r'Correct graph and shading', 1.5), (r'Corner points \((0,0),(200,0),(150,150),(100,200),(0,100)\) with \(Z\)', 1), (r'Max \(48000\) at \((150,150)\)', 0.5)],
  model=r'Corners: \(O(0,0)\): 0; \((200,0)\): 40000; \((150,150)\) (where \(x+y=300\) meets \(3x+y=600\)): 48000; \((100,200)\) (where \(x+y=300\) meets \(y=x+100\)): 44000; \((0,100)\): 12000. Maximum \(Z=48000\) at \(x=150,\ y=150\).')
q('30a', 311, 'line', 3, r'Find the points on the line \(\dfrac{x-2}3=\dfrac{1-y}2=\dfrac{z-3}2\) at a distance \(\sqrt2\) units from \((1,2,3)\).',
  scheme=[(r'General point \((3k+2,\,-2k+1,\,2k+3)\)', 1), (r'\((3k+1)^2+(2k+1)^2+(2k)^2=2\Rightarrow17k^2+10k=0\)', 1), (r'\(k=0\) or \(-\dfrac{10}{17}\)', 0.5), (r'\((2,1,3)\) and \(\left(\dfrac4{17},\dfrac{37}{17},\dfrac{31}{17}\right)\)', 0.5)],
  model=r'Since \(\dfrac{1-y}2=\dfrac{y-1}{-2}\), a general point is \((3k+2,\,1-2k,\,2k+3)\). Distance squared to \((1,2,3)\): \((3k+1)^2+(2k+1)^2+4k^2=17k^2+10k+2=2\), so \(k=0\) or \(k=-\dfrac{10}{17}\). Points \((2,1,3)\) and \(\left(\dfrac4{17},\dfrac{37}{17},\dfrac{31}{17}\right)\).')
q('30b', 311, 'shortest-distance', 3, r'Find the shortest distance between \(\vec r=(4+\lambda)\hat i+(2\lambda-1)\hat j-3\lambda\hat k\) and \(\vec r=(1+2\mu)\hat i+(4\mu-1)\hat j+(2-\mu)\hat k\).',
  scheme=[(r'\(\vec a_1=4\hat i-\hat j,\ \vec b_1=\hat i+2\hat j-3\hat k,\ \vec a_2=\hat i-\hat j+2\hat k,\ \vec b_2=2\hat i+4\hat j-\hat k\)', 1), (r'\(\vec a_2-\vec a_1=-3\hat i+2\hat k\), \(\vec b_1\times\vec b_2=10\hat i-5\hat j\)', 1.5), (r'Distance \(\dfrac{6}{\sqrt5}\)', 0.5)],
  model=r'\(\vec b_1\times\vec b_2=\begin{vmatrix}\hat i&\hat j&\hat k\\1&2&-3\\2&4&-1\end{vmatrix}=10\hat i-5\hat j\), magnitude \(5\sqrt5\). \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=-30\). Distance \(=\dfrac{30}{5\sqrt5}=\dfrac6{\sqrt5}=\dfrac{6\sqrt5}5\). (The marking scheme printed \(\vec b_2\) with \(-5\hat k\); the paper gives \(-\hat k\), and both give the same answer.)')
q(31, 313, 'conditional', 3, r'In a school, the probability of a debate competition is \(\dfrac13\) and of a quiz competition is \(\dfrac23\). Team A has 4 girls and 6 boys; team B has 7 girls and 3 boys. For a debate, students are chosen from team A; for a quiz, from team B. If two students are chosen, find the probability that one is a girl and the other a boy.',
  scheme=[(r'\(P(E|D)=2\cdot\dfrac4{10}\cdot\dfrac69=\dfrac8{15}\)', 1), (r'\(P(E|Q)=2\cdot\dfrac7{10}\cdot\dfrac39=\dfrac7{15}\)', 1), (r'\(P(E)=\dfrac13\cdot\dfrac8{15}+\dfrac23\cdot\dfrac7{15}=\dfrac{22}{45}\)', 1)],
  model=r'Choosing two without replacement from team A: one girl and one boy with probability \(\dfrac{4\cdot6}{\binom{10}2}=\dfrac{24}{45}=\dfrac8{15}\); from team B: \(\dfrac{7\cdot3}{45}=\dfrac7{15}\). Total probability: \(\dfrac13\cdot\dfrac8{15}+\dfrac23\cdot\dfrac7{15}=\dfrac{8+14}{45}=\dfrac{22}{45}\).')

# Section D
q('32a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{x}{(x-1)(x^2+4)}\,dx\).',
  scheme=[(r'\(\dfrac{A}{x-1}+\dfrac{Bx+C}{x^2+4}\)', 1), (r'\(A=\dfrac15,\ B=-\dfrac15,\ C=\dfrac45\)', 1.5), (r'\(\dfrac15\log|x-1|-\dfrac1{10}\log(x^2+4)+\dfrac25\tan^{-1}\dfrac x2+C\)', 2.5)],
  model=r'\(x=A(x^2+4)+(Bx+C)(x-1)\). \(x=1\): \(A=\dfrac15\). \(x^2\): \(A+B=0\Rightarrow B=-\dfrac15\). Constant: \(4A-C=0\Rightarrow C=\dfrac45\). Integrating: \(\dfrac15\log|x-1|-\dfrac1{10}\log(x^2+4)+\dfrac25\tan^{-1}\dfrac x2+C\).')
q('32b', 307, 'definite', 5, r'Evaluate \(\displaystyle\int_0^1\frac{x\tan^{-1}x}{(1+x^2)^{3/2}}\,dx\).',
  scheme=[(r'Put \(x=\tan t\), \(dx=\sec^2t\,dt\)', 1), (r'\(\displaystyle\int_0^{\pi/4}t\sin t\,dt\)', 2), (r'\(\left[-t\cos t+\sin t\right]_0^{\pi/4}\)', 1), (r'\(\dfrac{4-\pi}{4\sqrt2}\)', 1)],
  model=r'With \(x=\tan t\): \(\dfrac{\tan t\cdot t}{\sec^3t}\sec^2t=t\sin t\), limits 0 to \(\dfrac\pi4\). By parts: \(\left[-t\cos t+\sin t\right]_0^{\pi/4}=-\dfrac\pi{4\sqrt2}+\dfrac1{\sqrt2}=\dfrac{4-\pi}{4\sqrt2}\).')
q(33, 308, 'area-curve', 5, r'Using integration, find the area enclosed by \(y=|x-6|\), the \(x\)-axis and the lines \(x=4\) and \(x=8\).',
  scheme=[(r'Correct graph', 1), (r'Area \(=\displaystyle\int_4^8|x-6|\,dx\)', 1), (r'\(-\displaystyle\int_4^6(x-6)dx+\int_6^8(x-6)dx\)', 1), (r'\(2+2=4\) sq units', 2)],
  model=r'Split at 6: \(\displaystyle\int_4^6(6-x)dx=\left[6x-\frac{x^2}2\right]_4^6=2\) and \(\displaystyle\int_6^8(x-6)dx=\left[\frac{(x-6)^2}2\right]_6^8=2\). Area 4 sq units.')
q('34a', 309, 'linear', 5, r'Solve \(ye^y\,dx=(y^3+2xe^y)\,dy\), given \(y(0)=1\).',
  scheme=[(r'\(\dfrac{dx}{dy}-\dfrac2yx=y^2e^{-y}\)', 1), (r'IF \(=\dfrac1{y^2}\)', 1), (r'\(\dfrac x{y^2}=\displaystyle\int e^{-y}dy\)', 1), (r'\(\dfrac x{y^2}=-e^{-y}+c\)', 1), (r'\(c=e^{-1}\)', 0.5), (r'\(x=y^2(e^{-1}-e^{-y})\)', 0.5)],
  model=r'Treat \(x\) as a function of \(y\): \(\dfrac{dx}{dy}=\dfrac{y^2}{e^y}+\dfrac{2x}y\). IF \(=e^{-\int\frac2ydy}=\dfrac1{y^2}\), so \(\dfrac x{y^2}=\displaystyle\int e^{-y}dy=-e^{-y}+c\). At \(x=0,y=1\): \(c=e^{-1}\). Solution: \(x=y^2\left(e^{-1}-e^{-y}\right)\).')
q('34b', 309, 'homogeneous', 5, r'Find the general solution of \((x^3-3xy^2)\,dx=(y^3-3x^2y)\,dy\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{x^3-3xy^2}{y^3-3x^2y}\)', 1), (r'Put \(y=vx\)', 1), (r'\(\displaystyle\int\frac{3v-v^3}{v^4-1}dv=\int\frac{dx}x\)', 1), (r'\(\dfrac34\log\left|\dfrac{v^2-1}{v^2+1}\right|-\dfrac14\log|v^4-1|=\log|x|+c\)', 1.5), (r'Back in \(x,y\)', 0.5)],
  model=r'With \(y=vx\): \(x\dfrac{dv}{dx}=\dfrac{1-3v^2}{v^3-3v}-v=\dfrac{1-v^4}{v^3-3v}\), so \(\dfrac{3v-v^3}{v^4-1}dv=\dfrac{dx}x\). Splitting, \(\dfrac{3v-v^3}{v^4-1}=\dfrac{3v}{v^4-1}-\dfrac{v^3}{v^4-1}\), which integrates to \(\dfrac34\log\left|\dfrac{v^2-1}{v^2+1}\right|-\dfrac14\log|v^4-1|\). Solution: \(\dfrac34\log\left|\dfrac{y^2-x^2}{y^2+x^2}\right|-\dfrac14\log\left|\dfrac{y^4-x^4}{x^4}\right|=\log|x|+c\) (this simplifies to \(y^2-x^2=c(x^2+y^2)^2\)).')
q(35, 311, 'line', 5, r'Find, in vector and Cartesian form, the line through the intersection of \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}4\) and \(\dfrac{x-4}5=\dfrac{y-1}2=z\), parallel to \(3\hat i+2\hat j-8\hat k\).',
  scheme=[(r'General points \((2a+1,3a+2,4a+3)\) and \((5b+4,2b+1,b)\)', 1), (r'Solving: \(a=b=-1\)', 1), (r'Point \((-1,-1,-1)\)', 1), (r'\(\dfrac{x+1}3=\dfrac{y+1}2=\dfrac{z+1}{-8}\)', 1), (r'\(\vec r=(-\hat i-\hat j-\hat k)+\lambda(3\hat i+2\hat j-8\hat k)\)', 1)],
  model=r'Equate \((2a+1,3a+2,4a+3)\) and \((5b+4,2b+1,b)\): \(2a-5b=3\), \(3a-2b=-1\) give \(a=b=-1\), and \(4a+3=b\) checks. The point is \((-1,-1,-1)\). Line: \(\dfrac{x+1}3=\dfrac{y+1}2=\dfrac{z+1}{-8}\), i.e. \(\vec r=-\hat i-\hat j-\hat k+\lambda(3\hat i+2\hat j-8\hat k)\).')

# Section E
q(36, 306, 'rate', 4, r'<b>Juice in conical cups.</b> Each cup is a cone 15 cm deep with top radius 5 cm (vertex down). Juice is poured in at \(0.1\) cm³/s. When the juice is \(h\) cm deep, its surface has radius \(r\); the semi-vertical angle is \(\alpha\).<br>(i) Find a relation between \(h\) and \(r\). [1]<br>(ii) How fast is the juice level rising when it is 6 cm deep? [1]<br>(iii)(a) When the juice is 6 cm deep, how fast is the area of its top surface increasing? [2]<br>OR (iii)(b) When the juice is 6 cm deep, how fast is the wetted (curved) surface area of the cup increasing? [2]',
  scheme=[(r'(i) \(\tan\alpha=\dfrac5{15}\Rightarrow r=\dfrac h3\)', 1), (r'(ii) \(\dfrac{dh}{dt}=\dfrac1{40\pi}\) cm/s', 1), (r'(iii)(a) \(\dfrac{dA}{dt}=\dfrac1{30}\) cm²/s (or (b): \(\dfrac{\sqrt{10}}{30}\) cm²/s)', 2)],
  model=r'(i) \(r=h\tan\alpha=\dfrac h3\). (ii) \(V=\dfrac13\pi r^2h=\dfrac{\pi h^3}{27}\), \(\dfrac{dV}{dt}=\dfrac{\pi h^2}9\dfrac{dh}{dt}\); at \(h=6\), \(0.1=4\pi\dfrac{dh}{dt}\), so \(\dfrac{dh}{dt}=\dfrac1{40\pi}\) cm/s. (iii)(a) \(A=\pi r^2=\dfrac{\pi h^2}9\), \(\dfrac{dA}{dt}=\dfrac{2\pi h}9\cdot\dfrac1{40\pi}=\dfrac1{30}\) cm²/s. (iii)(b) Slant \(l=\dfrac{\sqrt{10}}3h\), \(S=\pi rl=\dfrac{\sqrt{10}\pi h^2}9\), \(\dfrac{dS}{dt}=\dfrac{2\sqrt{10}\pi h}9\cdot\dfrac1{40\pi}=\dfrac{\sqrt{10}}{30}\) cm²/s.')
q(37, 304, 'linear-system', 4, r'<b>Wooden box.</b> A cuboid box has length \(l\), breadth \(b\), height \(h\) (cm). Length plus breadth is 3 cm more than the height. Twice the length, three times the breadth and the height add up to 10 cm. Breadth plus 7 times the height is 1 cm less than 3 times the length.<br>(i) Write the equations as a matrix equation \(AX=B\). [1]<br>(ii) Does \(A^{-1}\) exist? Justify. [1]<br>(iii)(a) Find \(A^{-1}\). [2]<br>OR (iii)(b) Find \(A^2+7I\). [2]',
  scheme=[(r'(i) \(\begin{bmatrix}1&1&-1\\2&3&1\\-3&1&7\end{bmatrix}\begin{bmatrix}l\\b\\h\end{bmatrix}=\begin{bmatrix}3\\10\\-1\end{bmatrix}\)', 1), (r'(ii) \(|A|=-8\ne0\): \(A^{-1}\) exists', 1), (r'(iii)(a) \(A^{-1}=-\dfrac18\begin{bmatrix}20&-8&4\\-17&4&-3\\11&-4&1\end{bmatrix}\) (or (b): \(\begin{bmatrix}13&3&-7\\5&19&8\\-22&7&60\end{bmatrix}\))', 2)],
  model=r'(i) \(l+b-h=3\), \(2l+3b+h=10\), \(-3l+b+7h=-1\). (ii) \(|A|=1(21-1)-1(14+3)-1(2+9)=-8\ne0\), so \(A\) is invertible. (iii)(a) \(A^{-1}=\dfrac1{|A|}\operatorname{adj}A=-\dfrac18\begin{bmatrix}20&-8&4\\-17&4&-3\\11&-4&1\end{bmatrix}\) (the box is 3 by 1 by 1 cm). (iii)(b) \(A^2=\begin{bmatrix}6&3&-7\\5&12&8\\-22&7&53\end{bmatrix}\), so \(A^2+7I=\begin{bmatrix}13&3&-7\\5&19&8\\-22&7&60\end{bmatrix}\). (Writing the equations in another order gives a different \(A\); check against your own \(A\).)')
q(38, 313, 'bayes', 4, r'<b>Woollen caps.</b> Box I has 30 red caps, Box II has 20 red and 10 green caps, Box III has 30 green caps. Box \(i\) is chosen with probability \(\dfrac i6\) (\(i=1,2,3\)) and a cap is picked from it.<br>(i) Find the probability that the cap is red. [2]<br>(ii) The cap is green. Find the probability that it came from Box II. [2]',
  scheme=[(r'\(P(B_1)=\dfrac16,\ P(B_2)=\dfrac26,\ P(B_3)=\dfrac36\)', 1), (r'(i) \(\dfrac16\cdot1+\dfrac26\cdot\dfrac23+\dfrac36\cdot0=\dfrac7{18}\)', 1), (r'\(P(\text{green})=\dfrac{11}{18}\)', 1), (r'(ii) \(\dfrac{\frac26\cdot\frac13}{\frac{11}{18}}=\dfrac2{11}\)', 1)],
  model=r'(i) \(P(R)=\dfrac16(1)+\dfrac13\cdot\dfrac23+\dfrac12(0)=\dfrac7{18}\). (ii) \(P(G)=1-\dfrac7{18}=\dfrac{11}{18}\). \(P(B_2|G)=\dfrac{\frac13\cdot\frac13}{\frac{11}{18}}=\dfrac{1/9}{11/18}=\dfrac2{11}\).')
P.save()
