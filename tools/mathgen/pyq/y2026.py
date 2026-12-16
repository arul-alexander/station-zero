from lib import Paper
P = Paper(2026)
q = P.q

# Section A
q(1, 302, 'domain-range', 1, r'If \(y=2\cos^{-1}x\) (principal value), which inequality gives the possible values of \(y\)?',
  [r'\(0\le y\le\pi\)', r'\(-\pi\le y\le\pi\)', r'\(0\le y\le2\pi\)', r'\(-\pi\le y\le0\)'], 'C',
  model=r'The principal range of \(\cos^{-1}x\) is \([0,\pi]\), so \(2\cos^{-1}x\) lies in \([0,2\pi]\).')
q(2, 303, 'operations', 1, r'Which of these can <b>not</b> be the order of a row matrix?',
  [r'\(2\times1\)', r'\(1\times2\)', r'\(1\times1\)', r'\(1\times n\)'], 'A',
  model=r'A row matrix has exactly one row, so its order is \(1\times n\). A \(2\times1\) matrix has two rows (it is a column matrix).')
q(3, 303, 'transpose', 1, r"For matrices of suitable order and a scalar \(k\), consider: (i) \((A+B)'=A'+B'\); (ii) \((A-B)'=B'-A'\); (iii) \((AB)'=A'B'\); (iv) \((kAB)'=kB'A'\). Which are true?",
  ['(i) only', '(i), (ii) and (iii)', '(i) and (ii)', '(i) and (iv)'], 'D',
  model=r"\((A-B)'=A'-B'\), not \(B'-A'\), and the transpose of a product reverses the order: \((AB)'=B'A'\). So only (i) and (iv) hold.")
q(4, 304, 'properties', 1, r'\(\Delta_1=\begin{vmatrix}1&0&0\\0&2&0\\0&0&3\end{vmatrix}\) and \(\Delta_2=\begin{vmatrix}0&2&0\\1&0&0\\0&0&6\end{vmatrix}\). Which is true?',
  [r'\(\Delta_1=2\Delta_2\)', r'\(\Delta_2=-2\Delta_1\)', r'\(\Delta_1=\Delta_2\)', r'\(\Delta_2=-\Delta_1\)'], 'B',
  model=r'\(\Delta_1=6\). Expanding \(\Delta_2\) along the first row: \(-2(1\cdot6-0)=-12\). So \(\Delta_2=-2\Delta_1\).')
q(5, 304, 'value', 1, r'If \(\begin{vmatrix}\cos x&\sin x\\-\cos x&\sin x\end{vmatrix}=1\), one value of \(x\) is',
  ['0', r'\(\dfrac\pi4\)', r'\(\dfrac\pi3\)', r'\(\dfrac\pi2\)'], 'B',
  model=r'The determinant is \(\cos x\sin x+\sin x\cos x=\sin2x=1\), so \(2x=\dfrac\pi2\), \(x=\dfrac\pi4\).')
q(6, 303, 'transpose', 1, r'\(A\) and \(B\) are skew-symmetric matrices of the same order. Which of these is also skew-symmetric?',
  [r'\(AB\)', r'\(AB+BA\)', r'\((A+B)^2\)', r'\(A-B\)'], 'D',
  model=r"\((A-B)'=A'-B'=-A+B=-(A-B)\). Products such as \(AB+BA\) and \((A+B)^2\) turn out symmetric instead.")
q(7, 306, 'absolute-extrema', 1, r'Find the least value of \(f(x)=x^3-12x\) on \([0,3]\).', ['−16', '−9', '0', '16'], 'A',
  model=r"\(f'(x)=3x^2-12=0\) at \(x=2\). \(f(0)=0,\ f(2)=-16,\ f(3)=-9\). Least value \(-16\).")
q(8, 307, 'substitution', 1, r'\(\displaystyle\int\frac{3ax}{b^2+c^2x^2}\,dx=A\log|b^2+c^2x^2|+K\). Find \(A\).',
  [r'\(3a\)', r'\(\dfrac{3a}{2b^2}\)', r'\(\dfrac{3a}{b^2c^2}\)', r'\(\dfrac{3a}{2c^2}\)'], 'D',
  model=r'Put \(t=b^2+c^2x^2\), \(dt=2c^2x\,dx\): the integral is \(\dfrac{3a}{2c^2}\log|t|+K\).')
q(9, 307, 'properties', 1, r'Evaluate \(\displaystyle\int_{-1}^{1}\frac{x^3}{x^2+2|x|+1}\,dx\).', ['0', r'\(\log2\)', r'\(2\log2\)', r'\(\dfrac12\log2\)'], 'A',
  model=r'The denominator is even and \(x^3\) is odd, so the integrand is odd and its integral over \([-1,1]\) is 0.')
q(10, 308, 'area-curve', 1, r'Find the area bounded by \(y=x|x|\), the \(x\)-axis and the lines \(x=-1\), \(x=1\).', ['0', r'\(\dfrac13\)', r'\(\dfrac23\)', r'\(\dfrac43\)'], 'C',
  model=r'\(y=x^2\) for \(x\ge0\) and \(-x^2\) for \(x<0\). The two halves have equal area: \(2\int_0^1x^2\,dx=\dfrac23\). (The signed integral is 0, which is a trap.)')
q(11, 309, 'linear', 1, r'\(P\), \(Q\) and \(R\) are functions of \(y\). Find the integrating factor of \(R\dfrac{dx}{dy}+Px=Q\).',
  [r'\(e^{\int\frac PQ\,dy}\)', r'\(e^{\int P\,dy}\)', r'\(e^{\int\frac PR\,dy}\)', r'\(e^{\int\frac PR\,dx}\)'], 'C',
  model=r'Divide by \(R\): \(\dfrac{dx}{dy}+\dfrac PR\,x=\dfrac QR\). The IF is \(e^{\int\frac PR\,dy}\).')
q(12, 309, 'order-degree', 1, r'Find the order and degree of \(\dfrac{d}{dx}\left(e^{y}\right)=0\).', ['0, 1', '1, 1', '2, 1', '1, not defined'], 'B',
  model=r"The equation is \(e^y\dfrac{dy}{dx}=0\): the highest derivative is first order and appears to power 1.")
q(13, 310, 'dot', 1, r'For what value of \(p\) is \(\hat i+2\hat j+3\hat k\) perpendicular to \(2\hat i-p\hat j+\hat k\)?', ['0', '1', r'\(\dfrac52\)', r'\(-\dfrac52\)'], 'C',
  model=r'Dot product \(2-2p+3=0\), so \(p=\dfrac52\).')
q(14, 310, 'basics', 1, r'Points with position vectors \(-\hat i-\hat j+2\hat k\), \(2\hat i+m\hat j+5\hat k\) and \(3\hat i+11\hat j+6\hat k\) are collinear. Find \(m\).', ['8', '−8', '2', r'\(\dfrac52\)'], 'A',
  model=r'\(\vec{AB}=3\hat i+(m+1)\hat j+3\hat k\) and \(\vec{AC}=4\hat i+12\hat j+4\hat k\) must be parallel: \(\dfrac34=\dfrac{m+1}{12}\), so \(m=8\).')
q(15, 310, 'cross', 1, r'\(|\vec a|=8\), \(|\vec b|=3\) and \(|\vec a\times\vec b|=12\). Find \(|\vec a\cdot\vec b|\).', [r'\(6\sqrt3\)', r'\(8\sqrt3\)', r'\(12\sqrt3\)', r'\(3\sqrt{12}\)'], 'C',
  model=r'\(24\sin\theta=12\), so \(\sin\theta=\dfrac12\) and \(|\cos\theta|=\dfrac{\sqrt3}2\). \(|\vec a\cdot\vec b|=24\cdot\dfrac{\sqrt3}2=12\sqrt3\).')
q(16, 311, 'direction', 1, r'Find the length of the perpendicular from \((2,5,7)\) to the \(x\)-axis.', ['2', '5', r'\(\sqrt{74}\)', r'\(\sqrt{78}\)'], 'C',
  model=r'The foot of the perpendicular is \((2,0,0)\), so the distance is \(\sqrt{5^2+7^2}=\sqrt{74}\).')
q(17, 312, 'corner-point', 1, r'A bounded feasible region has corners \((0,0)\), \((0,2)\), \((3,4)\) and \((7,0)\). For \(Z=5x+7y\), find (maximum of \(Z\)) − (minimum of \(Z\)).', ['8', '29', '35', '43'], 'D',
  model=r'\(Z=0,\ 14,\ 43,\ 35\) at the four corners. Maximum 43, minimum 0, difference 43.')
q(18, 312, 'corner-point', 1, r'What is the degree of the objective function of a linear programming problem?', ['0', '1', '2', 'any natural number'], 'B',
  model=r'The objective function is linear, \(Z=ax+by\), so its degree is 1.')
q(19, 313, 'conditional', 1, r'Assertion (A): A fair die is thrown. Given that the number is odd, the probability that it is prime is \(\dfrac23\).<br>Reason (R): \(P(A|B)=\dfrac{P(A\cup B)}{P(B)}\).',
  ans='C', ar=True,
  model=r'Odd outcomes \(\{1,3,5\}\); primes among them \(\{3,5\}\), so A is true. R is false: the formula uses \(P(A\cap B)\), not \(P(A\cup B)\).')
q(20, 311, 'angle', 1, r"Assertion (A): The lines \(x=py+q,\ z=ry+s\) and \(x=p'y+q',\ z=r'y+s'\) are perpendicular when \(pp'+rr'=1\).<br>Reason (R): Lines with direction ratios \(\vec b_1\), \(\vec b_2\) are perpendicular if and only if \(\vec b_1\cdot\vec b_2=0\).",
  ans='D', ar=True,
  model=r"The direction ratios are \((p,1,r)\) and \((p',1,r')\). Perpendicular means \(pp'+1+rr'=0\), i.e. \(pp'+rr'=-1\). A is false; R is true.")

# Section B
q('21a', 305, 'continuity', 2, r'\(f(x)=\dfrac{|x-3|}{2(x-3)}\) for \(x<3\) and \(f(x)=\dfrac{x-6}{6}\) for \(x\ge3\). Check whether \(f\) is continuous at \(x=3\).',
  scheme=[(r'Left limit: for \(x<3\), \(|x-3|=-(x-3)\), so \(f(x)=-\dfrac12\)', 1), (r'Right limit and \(f(3)\) both \(-\dfrac12\), so \(f\) is continuous at 3', 1)],
  model=r'For \(x<3\): \(f(x)=-\dfrac12\). \(f(3)=\dfrac{-3}6=-\dfrac12\) and the right-hand limit is also \(-\dfrac12\). All three agree, so \(f\) is continuous at \(x=3\).')
q('21b', 305, 'implicit', 2, r'If \(\sqrt3(x^2+y^2)=4xy\), find \(\dfrac{dy}{dx}\) at \(\left(\dfrac12,\dfrac{\sqrt3}2\right)\).',
  scheme=[(r"\(\sqrt3(2x+2yy')=4y+4xy'\Rightarrow y'=\dfrac{2y-\sqrt3x}{\sqrt3y-2x}\)", 1), (r'At the point: \(\dfrac{\sqrt3-\frac{\sqrt3}2}{\frac32-1}=\sqrt3\)', 1)],
  model=r"Differentiate: \(\sqrt3(2x+2yy')=4y+4xy'\), so \(y'=\dfrac{2y-\sqrt3x}{\sqrt3y-2x}\). At \(\left(\tfrac12,\tfrac{\sqrt3}2\right)\): numerator \(\tfrac{\sqrt3}2\), denominator \(\tfrac12\), so \(y'=\sqrt3\).")
q(22, 306, 'rate', 2, r'A room freshener is an inverted cone with semi-vertical angle \(\dfrac\pi6\). Its liquid evaporates so that the volume falls at \(1\ \text{mm}^3\) per minute. How fast is the liquid level falling when it is 10 mm deep?',
  scheme=[(r'\(r=h\tan\tfrac\pi6=\dfrac h{\sqrt3}\), so \(V=\dfrac13\pi r^2h=\dfrac{\pi h^3}9\)', 1), (r'\(\dfrac{dV}{dt}=\dfrac{\pi h^2}3\dfrac{dh}{dt}=-1\Rightarrow\dfrac{dh}{dt}=-\dfrac{3}{100\pi}\); level falls at \(\dfrac3{100\pi}\) mm/min', 1)],
  model=r'\(V=\dfrac{\pi h^3}9\). \(\dfrac{dV}{dt}=\dfrac{\pi h^2}{3}\dfrac{dh}{dt}=-1\); at \(h=10\), \(\dfrac{dh}{dt}=-\dfrac{3}{100\pi}\). The level falls at \(\dfrac{3}{100\pi}\) mm per minute.')
q(23, 310, 'basics', 2, r'\(P(1,3,2)\) and \(Q(-1,0,8)\) are two points. Find a vector of magnitude 14 in the direction of \(\vec{QP}\).',
  scheme=[(r'\(\vec{QP}=2\hat i+3\hat j-6\hat k\), \(|\vec{QP}|=7\)', 1), (r'Required vector \(=14\cdot\dfrac{\vec{QP}}7=4\hat i+6\hat j-12\hat k\)', 1)],
  model=r'\(\vec{QP}=P-Q=2\hat i+3\hat j-6\hat k\) with length 7. Scale the unit vector by 14: \(4\hat i+6\hat j-12\hat k\).')
q(24, 310, 'basics', 2, r'\(\vec a=3\hat i-2\hat j+2\hat k\) and \(\vec b=\hat i+2\hat k\) are adjacent sides of a parallelogram. Find its diagonals and their lengths.',
  scheme=[(r'\(\vec a+\vec b=4\hat i-2\hat j+4\hat k\), length 6', 1), (r'\(\vec a-\vec b=2\hat i-2\hat j\), length \(2\sqrt2\)', 1)],
  model=r'Diagonals are \(\vec a+\vec b=4\hat i-2\hat j+4\hat k\) (length \(\sqrt{36}=6\)) and \(\vec a-\vec b=2\hat i-2\hat j\) (length \(\sqrt8=2\sqrt2\)).')
q('25a', 302, 'properties', 2, r'Simplify \(\tan^{-1}\left(\dfrac{\cos2x-\sin2x}{\cos2x+\sin2x}\right)\) for \(0<x<\dfrac\pi4\).',
  scheme=[(r'Divide by \(\cos2x\): \(\dfrac{1-\tan2x}{1+\tan2x}=\tan\left(\dfrac\pi4-2x\right)\)', 1), (r'\(\dfrac\pi4-2x\in\left(-\dfrac\pi4,\dfrac\pi4\right)\), so the value is \(\dfrac\pi4-2x\)', 1)],
  model=r'\(\dfrac{1-\tan2x}{1+\tan2x}=\tan\left(\dfrac\pi4-2x\right)\), and \(\dfrac\pi4-2x\) lies in the principal range, so the answer is \(\dfrac\pi4-2x\).')
q('25b', 302, 'principal-value', 2, r'Find the value of \(\tan\left(\sin^{-1}1-\cos^{-1}\left(-\dfrac12\right)\right)\).',
  scheme=[(r'\(\sin^{-1}1=\dfrac\pi2\), \(\cos^{-1}\left(-\dfrac12\right)=\dfrac{2\pi}3\)', 1), (r'\(\tan\left(-\dfrac\pi6\right)=-\dfrac1{\sqrt3}\)', 1)],
  model=r'\(\dfrac\pi2-\dfrac{2\pi}3=-\dfrac\pi6\), and \(\tan\left(-\dfrac\pi6\right)=-\dfrac1{\sqrt3}\).')

# Section C
q(26, 307, 'parts', 3, r'Evaluate \(\displaystyle\int_0^1x\tan^{-1}x\,dx\).',
  scheme=[(r'By parts: \(\left[\dfrac{x^2}2\tan^{-1}x\right]_0^1-\dfrac12\int_0^1\dfrac{x^2}{1+x^2}dx\)', 1), (r'\(\dfrac{x^2}{1+x^2}=1-\dfrac1{1+x^2}\), so the second integral is \(1-\dfrac\pi4\)', 1), (r'\(\dfrac\pi8-\dfrac12+\dfrac\pi8=\dfrac\pi4-\dfrac12\)', 1)],
  model=r'Take \(\tan^{-1}x\) as the first function: \(\dfrac\pi8-\dfrac12\left(1-\dfrac\pi4\right)=\dfrac\pi4-\dfrac12\).')
q('27a', 307, 'special', 3, r'Find \(\displaystyle\int\sqrt{\frac{x+2}{x-2}}\,dx\) (\(x>2\)).',
  scheme=[(r'Rationalise: \(\displaystyle\int\frac{x+2}{\sqrt{x^2-4}}dx=\int\frac{x}{\sqrt{x^2-4}}dx+2\int\frac{dx}{\sqrt{x^2-4}}\)', 1), (r'First part \(=\sqrt{x^2-4}\)', 1), (r'Second part \(=2\log\left|x+\sqrt{x^2-4}\right|\); add \(C\)', 1)],
  model=r'Multiply top and bottom by \(\sqrt{x+2}\): \(\displaystyle\int\frac{x+2}{\sqrt{x^2-4}}dx=\sqrt{x^2-4}+2\log\left|x+\sqrt{x^2-4}\right|+C\).')
q('27b', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^2}{(x^2+9)(x^2+16)}\,dx\).',
  scheme=[(r'With \(t=x^2\): \(\dfrac{t}{(t+9)(t+16)}=\dfrac{-9/7}{t+9}+\dfrac{16/7}{t+16}\)', 1), (r'\(-\dfrac97\cdot\dfrac13\tan^{-1}\dfrac x3\)', 1), (r'\(+\dfrac{16}7\cdot\dfrac14\tan^{-1}\dfrac x4+C\)', 1)],
  model=r'Partial fractions in \(x^2\): \(-\dfrac{9}{7(x^2+9)}+\dfrac{16}{7(x^2+16)}\). Answer \(-\dfrac37\tan^{-1}\dfrac x3+\dfrac47\tan^{-1}\dfrac x4+C\).')
q(28, 307, 'properties', 3, r'\(I_1=\displaystyle\int_{-\pi/4}^{\pi/4}\frac{dx}{1+\cos2x}\) and \(I_2=\displaystyle\int_{-1/2}^{1/2}|x|\,dx\). Show that \(I_1-4I_2=0\).',
  scheme=[(r'\(1+\cos2x=2\cos^2x\): \(I_1=\dfrac12[\tan x]_{-\pi/4}^{\pi/4}=1\)', 1.5), (r'\(I_2=2\int_0^{1/2}x\,dx=\dfrac14\), so \(I_1-4I_2=0\)', 1.5)],
  model=r'\(I_1=\dfrac12\int\sec^2x\,dx=\dfrac12(1-(-1))=1\). \(|x|\) is even, so \(I_2=2\cdot\dfrac18=\dfrac14\). Hence \(I_1-4I_2=0\).')
q('29a', 309, 'homogeneous', 3, r'Find the general solution of \(x^2\dfrac{dy}{dx}=x^2+xy+y^2\).',
  scheme=[(r'Homogeneous: put \(y=vx\), giving \(v+x\dfrac{dv}{dx}=1+v+v^2\)', 1), (r'\(\displaystyle\int\frac{dv}{1+v^2}=\int\frac{dx}x\)', 1), (r'\(\tan^{-1}\dfrac yx=\log|x|+C\)', 1)],
  model=r'\(\dfrac{dy}{dx}=1+\dfrac yx+\dfrac{y^2}{x^2}\). With \(y=vx\): \(x\dfrac{dv}{dx}=1+v^2\), so \(\tan^{-1}v=\log|x|+C\), i.e. \(\tan^{-1}\dfrac yx=\log|x|+C\).')
q('29b', 309, 'separable', 3, r'Solve \(xy\dfrac{dy}{dx}=(x+2)(y+2)\), given \(y=-1\) when \(x=1\).',
  scheme=[(r'Separate: \(\dfrac{y}{y+2}dy=\dfrac{x+2}{x}dx\)', 1), (r'\(y-2\log|y+2|=x+2\log|x|+C\)', 1), (r'\(x=1,\ y=-1\): \(C=-2\); \(y-2\log|y+2|=x+2\log|x|-2\)', 1)],
  model=r'\(\left(1-\dfrac2{y+2}\right)dy=\left(1+\dfrac2x\right)dx\) gives \(y-2\log|y+2|=x+2\log|x|+C\). At \((1,-1)\): \(-1=1+C\), \(C=-2\).')
q(30, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=13x-15y\) subject to \(x+y\le7\), \(2x-3y+6\ge0\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Correct graph and feasible region', 1.5), (r'Corners \((0,0),(7,0),(3,4),(0,2)\) with \(Z=0,\ 91,\ -21,\ -30\)', 1), (r'Minimum \(Z=-30\) at \((0,2)\)', 0.5)],
  model=r'The lines \(x+y=7\) and \(2x-3y=-6\) meet at \((3,4)\). Corners: \((0,0)\to0\), \((7,0)\to91\), \((3,4)\to-21\), \((0,2)\to-30\). The region is bounded, so the minimum is \(-30\) at \((0,2)\).')
q('31a', 313, 'bayes', 3, r'Bag I has 3 red and 4 white balls; bag II has 8 red and 6 white. A die is thrown: if it shows a number less than 3, a ball is drawn from bag I, otherwise from bag II. Find the probability that the ball is red.',
  scheme=[(r'\(P(\text{I})=\dfrac13,\ P(\text{II})=\dfrac23\)', 1), (r'\(P(R|\text{I})=\dfrac37,\ P(R|\text{II})=\dfrac8{14}\)', 1), (r'\(\dfrac13\cdot\dfrac37+\dfrac23\cdot\dfrac47=\dfrac{11}{21}\)', 1)],
  model=r'Total probability: \(\dfrac17+\dfrac8{21}=\dfrac{11}{21}\).')
q('31b', 313, 'conditional', 3, r"For events \(X\) and \(Y\), the probability that at least one occurs is \(a\) and the probability that exactly one occurs is \(b\). Prove that \(P(X')+P(Y')=2-2a+b\).",
  scheme=[(r'\(P(X\cup Y)=a\) and \(P(X\cup Y)-P(X\cap Y)=b\), so \(P(X\cap Y)=a-b\)', 1), (r'\(P(X)+P(Y)=P(X\cup Y)+P(X\cap Y)=2a-b\)', 1), (r"\(P(X')+P(Y')=2-(2a-b)=2-2a+b\)", 1)],
  model=r"Exactly one \(=P(X\cup Y)-P(X\cap Y)\), so \(P(X\cap Y)=a-b\). Then \(P(X)+P(Y)=2a-b\), and \(P(X')+P(Y')=2-2a+b\).")

# Section D
q('32a', 301, 'equivalence', 5, r'\(p\) is a prime. On \(\mathbb Z\), define \(R=\{(x,y):|x-y|\text{ is divisible by }p\}\). Show that \(R\) is an equivalence relation.',
  scheme=[(r'Reflexive: \(|x-x|=0\) is divisible by \(p\)', 1), (r'Symmetric: \(|x-y|=|y-x|\)', 1.5), (r'Transitive: \(x-y=pk_1,\ y-z=pk_2\Rightarrow x-z=p(k_1+k_2)\); so \(R\) is an equivalence relation', 2.5)],
  model=r'Reflexive since 0 is divisible by \(p\). Symmetric since \(|x-y|=|y-x|\). Transitive: if \(x-y=pk_1\) and \(y-z=pk_2\) then \(x-z=p(k_1+k_2)\). Hence an equivalence relation.')
q('32b', 301, 'function-types', 5, r'Show that \(f:\mathbb R-\left\{\dfrac35\right\}\to\mathbb R-\left\{\dfrac35\right\}\), \(f(x)=\dfrac{3x+2}{5x-3}\), is one-one and onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow(3x_1+2)(5x_2-3)=(3x_2+2)(5x_1-3)\Rightarrow19x_1=19x_2\)', 2), (r'For \(y\ne\dfrac35\), \(x=\dfrac{3y+2}{5y-3}\) lies in the domain', 2), (r'and \(f(x)=y\), so \(f\) is onto; hence a bijection', 1)],
  model=r'One-one: cross-multiplying gives \(-19x_1=-19x_2\). Onto: solving \(y=\dfrac{3x+2}{5x-3}\) gives \(x=\dfrac{3y+2}{5y-3}\), which is defined and \(\ne\dfrac35\) for every \(y\ne\dfrac35\), and \(f(x)=y\). (Note \(f\) is its own inverse.)')
q('33a', 304, 'linear-system', 5, r'\(A=\begin{bmatrix}0&2&1\\-2&-1&-2\\1&-1&0\end{bmatrix}\). Find \(A^{-1}\) and use it to solve \(-2y+z=7\), \(2x-y-z=8\), \(x-2y=10\).',
  scheme=[(r'\(|A|=-1\)', 1), (r'\(A^{-1}=\begin{bmatrix}2&1&3\\2&1&2\\-3&-2&-4\end{bmatrix}\)', 2), (r"The system is \(A'X=B\), so \(X=(A^{-1})'B\)", 1), (r'\(x=0,\ y=-5,\ z=-3\)', 1)],
  model=r"\(|A|=-1\) and \(A^{-1}=\begin{bmatrix}2&1&3\\2&1&2\\-3&-2&-4\end{bmatrix}\). The coefficient matrix of the system is \(A'\), and \((A')^{-1}=(A^{-1})'\). With \(B=(7,8,10)\): \(x=0,\ y=-5,\ z=-3\).")
q('33b', 304, 'value', 5, r'Find all \(x\in\left[0,\dfrac\pi2\right]\) for which \(\begin{bmatrix}3&-1&\sin3x\\-7&4&\cos2x\\-11&7&2\end{bmatrix}\) is singular.',
  scheme=[(r'Expand: \(\sin3x(-49+44)-\cos2x(21-11)+2(12-7)\)', 1.5), (r'\(=-5\sin3x-10\cos2x+10=20\sin^2x-5\sin3x\)', 1.5), (r'\(=5\sin x(2\sin x-1)(2\sin x+3)=0\)', 1), (r'\(x=0\) or \(x=\dfrac\pi6\)', 1)],
  model=r'The determinant is \(20\sin^2x-5\sin3x=5\sin x(4\sin^2x+4\sin x-3)=5\sin x(2\sin x-1)(2\sin x+3)\). In \(\left[0,\tfrac\pi2\right]\): \(\sin x=0\) or \(\tfrac12\), so \(x=0,\ \tfrac\pi6\).')
q(34, 305, 'second-derivative', 5, r'If \(x=\cos t\) and \(y=\cos mt\), prove that \((1-x^2)\dfrac{d^2y}{dx^2}-x\dfrac{dy}{dx}+m^2y=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{m\sin mt}{\sin t}\), i.e. \(\sqrt{1-x^2}\,y_1=m\sin mt\)', 2), (r"Square: \((1-x^2)y_1^2=m^2(1-y^2)\)", 1), (r'Differentiate and divide by \(2y_1\): \((1-x^2)y_2-xy_1+m^2y=0\)', 2)],
  model=r'\(y_1=\dfrac{-m\sin mt}{-\sin t}\), so \((1-x^2)y_1^2=m^2\sin^2mt=m^2(1-y^2)\). Differentiating: \(2(1-x^2)y_1y_2-2xy_1^2=-2m^2yy_1\); divide by \(2y_1\).')
q(35, 311, 'line', 5, r'Show that the lines \(\dfrac{x-1}2=\dfrac{y-2}3=\dfrac{z-3}4\) and \(\dfrac{x-4}5=\dfrac{y-1}2=z\) are not parallel, and find whether they meet. If they do, find the point.',
  scheme=[(r'Directions \((2,3,4)\) and \((5,2,1)\) are not proportional, so not parallel', 1), (r'General points \((2\lambda+1,3\lambda+2,4\lambda+3)\) and \((5\mu+4,2\mu+1,\mu)\)', 1), (r'Equate two coordinates: \(\lambda=\mu=-1\)', 2), (r'Third coordinate also matches; they meet at \((-1,-1,-1)\)', 1)],
  model=r'Not parallel since \(\tfrac25\ne\tfrac32\). Equating \(x\) and \(y\): \(2\lambda-5\mu=3\), \(3\lambda-2\mu=-1\), so \(\lambda=\mu=-1\). Then \(z\): \(4(-1)+3=-1=\mu\). They intersect at \((-1,-1,-1)\).')

# Section E (case studies)
q(36, 306, 'maxima-minima', 4, r'<b>Newspaper delivery.</b> A delivery company has 5000 subscribers paying ₹300 a year. A survey shows that for every ₹1 rise in the fee, 10 subscribers will leave. Let the rise be ₹\(x\).<br>(i) How many subscribers leave? [1]<br>(ii) Write the yearly revenue \(R(x)\). [1]<br>(iii)(a) Find the rise that gives the most revenue. [2]<br>OR (iii)(b) On \((0,500)\), where is \(R\) increasing and where decreasing? [2]',
  scheme=[(r'(i) \(10x\)', 1), (r'(ii) \(R(x)=(300+x)(5000-10x)\)', 1), (r"(iii) \(R'(x)=2000-20x=0\Rightarrow x=100\) (max, \(R''<0\)); or increasing on \((0,100)\), decreasing on \((100,500)\)", 2)],
  model=r"(i) \(10x\) leave. (ii) \(R=(300+x)(5000-10x)\). (iii) \(R'(x)=5000-10x-10(300+x)=2000-20x\), zero at \(x=100\), and \(R''=-20<0\): a rise of ₹100 maximises revenue. \(R'>0\) on \((0,100)\) and \(<0\) on \((100,500)\).")
q(37, 313, 'random-variable', 4, r'<b>Charity lottery.</b> 100000 tickets are sold. There is one prize of ₹3,00,000, two of ₹2,00,000 and three of ₹50,000. A person buys one ticket.<br>(i) List the amounts the person can win. [1]<br>(ii)(a) Find the probability of winning at least ₹2,00,000. [2]<br>OR (ii)(b) Find the probability of winning nothing. [2]<br>(iii) The person also buys a ticket in a second draw where a single jackpot has a 1 in 100000 chance. Find the probability that exactly one of the two tickets wins. [1]',
  scheme=[(r'(i) ₹3,00,000, ₹2,00,000, ₹50,000 (or nothing)', 1), (r'(ii)(a) \(\dfrac{3}{100000}\); or (ii)(b) \(\dfrac{99994}{100000}\)', 2), (r'(iii) \(\dfrac{6}{10^5}\cdot\dfrac{99999}{10^5}+\dfrac{99994}{10^5}\cdot\dfrac1{10^5}=\dfrac{699988}{10^{10}}\)', 1)],
  model=r'(i) The prize amounts, or nothing. (ii)(a) One ₹3 lakh plus two ₹2 lakh tickets: \(\dfrac3{100000}\). (ii)(b) 6 winning tickets, so \(\dfrac{99994}{100000}=\dfrac{49997}{50000}\). (iii) First wins and second loses, or first loses and second wins: \(\dfrac{6\times99999+99994}{10^{10}}=\dfrac{699988}{10^{10}}\approx7\times10^{-5}\).')
q(38, 308, 'area-curve', 4, r'<b>Roundabout.</b> A circular roundabout is modelled by \(x^2+y^2=64\), with a circular pond at its centre, \(x^2+y^2=4\) (units in metres).<br>(i) Sketch both circles. [1]<br>(ii) Write each circle as \(y=f(x)\). [1]<br>(iii)(a) Use integration to find the area of the roundabout. [2]<br>OR (iii)(b) Use integration to find the area of the pond. [2]',
  scheme=[(r'(i) Two concentric circles of radii 8 and 2', 1), (r'(ii) \(y=\pm\sqrt{64-x^2}\) and \(y=\pm\sqrt{4-x^2}\)', 1), (r'(iii) \(4\int_0^8\sqrt{64-x^2}\,dx=64\pi\); or \(4\int_0^2\sqrt{4-x^2}\,dx=4\pi\) square metres', 2)],
  model=r'(ii) Each circle splits into upper and lower halves. (iii) Using \(\int\sqrt{a^2-x^2}dx=\dfrac x2\sqrt{a^2-x^2}+\dfrac{a^2}2\sin^{-1}\dfrac xa\): \(4\cdot\dfrac{64}2\cdot\dfrac\pi2=64\pi\) for the roundabout and \(4\pi\) for the pond.')

P.save()
