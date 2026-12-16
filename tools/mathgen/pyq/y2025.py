from lib import Paper
P = Paper(2025)
q = P.q

# Section A
q(1, 304, 'inverse', 1, r'Find \(A^{-1}\) for \(A=\begin{bmatrix}-1&0&0\\0&1&0\\0&0&1\end{bmatrix}\).',
  [r'\(\begin{bmatrix}-1&0&0\\0&-1&0\\0&0&-1\end{bmatrix}\)', r'\(\begin{bmatrix}1&0&0\\0&-1&0\\0&0&-1\end{bmatrix}\)', r'\(\begin{bmatrix}-1&0&0\\0&-1&0\\0&0&1\end{bmatrix}\)', r'\(\begin{bmatrix}-1&0&0\\0&1&0\\0&0&1\end{bmatrix}\)'], 'D',
  model=r'For a diagonal matrix, invert each diagonal entry: \(-1\to-1\), \(1\to1\). So \(A^{-1}=A\) (indeed \(A^2=I\)).')
q(2, 310, 'dot', 1, r'For \(\vec a=3\hat i+2\hat j-\hat k\) and \(\vec b=\hat i-\hat j+\hat k\), which statement is correct?',
  [r'\(\vec a\parallel\vec b\)', r'\(\vec a\perp\vec b\)', r'\(|\vec b|>|\vec a|\)', r'\(|\vec a|=|\vec b|\)'], 'B',
  model=r'\(\vec a\cdot\vec b=3-2-1=0\), so the vectors are perpendicular.')
q(3, 307, 'properties', 1, r'Evaluate \(\displaystyle\int_{-1}^{1}\frac{|x|}{x}\,dx\) (\(x\ne0\)).', ['−1', '0', '1', '2'], 'B',
  model=r'\(\dfrac{|x|}{x}\) is an odd function (\(-1\) for \(x<0\), \(1\) for \(x>0\)), so the integral over \([-1,1]\) is 0.')
q(4, 309, 'homogeneous', 1, r'Which of these is <b>not</b> a homogeneous function of \(x\) and \(y\)?',
  [r'\(y^2-xy\)', r'\(x-3y\)', r'\(\sin^2\dfrac yx+\dfrac yx\)', r'\(\tan x-\sec y\)'], 'D',
  model=r'Replacing \(x,y\) by \(\lambda x,\lambda y\) gives \(\lambda^n\) times the original for the first three (\(n=2,1,0\)). \(\tan\lambda x-\sec\lambda y\) cannot be written that way.')
q(5, 305, 'continuity', 1, r'For \(f(x)=|x|+|x-1|\), which is true at \(x=0\) and \(x=1\)?',
  ['continuous and differentiable', 'differentiable but not continuous', 'continuous but not differentiable', 'neither continuous nor differentiable'], 'C',
  model=r'A sum of modulus functions is continuous everywhere, but it has corners at \(x=0\) and \(x=1\), where the left and right derivatives differ.')
q(6, 304, 'inverse', 1, r'\(A\) is a square matrix of order 2 with \(\det A=4\). Find \(\det(4\operatorname{adj}A)\).', ['16', '64', '256', '512'], 'B',
  model=r'\(\det(4\operatorname{adj}A)=4^2\det(\operatorname{adj}A)=16|A|^{2-1}=16\times4=64\).')
q(7, 313, 'independent', 1, r"\(E\) and \(F\) are independent, \(P(E)=\dfrac23\) and \(P(F)=\dfrac37\). Find \(P(E|F')\).", [r'\(\dfrac16\)', r'\(\dfrac12\)', r'\(\dfrac23\)', r'\(\dfrac79\)'], 'C',
  model=r"\(E\) is independent of \(F\), hence of \(F'\), so \(P(E|F')=P(E)=\dfrac23\).")
q(8, 306, 'absolute-extrema', 1, r'Find the absolute maximum of \(f(x)=x^3-3x+2\) on \([0,2]\).', ['0', '2', '4', '5'], 'C',
  model=r"\(f'(x)=3x^2-3=0\) at \(x=1\). \(f(0)=2,\ f(1)=0,\ f(2)=4\). Maximum 4.")
q(9, 303, 'operations', 1, r'\(A=\begin{bmatrix}1&-2&-1\\0&4&-1\\-3&2&1\end{bmatrix}\), \(B=\begin{bmatrix}-2\\-5\\-7\end{bmatrix}\), \(C=\begin{bmatrix}9&8&7\end{bmatrix}\). Which products are defined?',
  [r'only \(AB\)', r'only \(AC\)', r'only \(BA\)', r'all of \(AB\), \(AC\) and \(BA\)'], 'A',
  model=r'\(A\) is \(3\times3\), \(B\) is \(3\times1\), \(C\) is \(1\times3\). \(AB\) is \(3\times1\); \(AC\) and \(BA\) do not match in size.')
q(10, 307, 'substitution', 1, r'\(\displaystyle\int\frac{2^{1/x}}{x^2}\,dx=k\cdot2^{1/x}+C\). Find \(k\).', [r'\(-\dfrac1{\log2}\)', r'\(-\log2\)', '−1', r'\(\dfrac12\)'], 'A',
  model=r'Put \(t=\dfrac1x\), \(dt=-\dfrac{dx}{x^2}\): \(-\int2^t\,dt=-\dfrac{2^t}{\log2}+C\). So \(k=-\dfrac1{\log2}\).')
q(11, 310, 'dot', 1, r'\(\vec a+\vec b+\vec c=\vec 0\), \(|\vec a|=\sqrt{37}\), \(|\vec b|=3\), \(|\vec c|=4\). Find the angle between \(\vec b\) and \(\vec c\).',
  [r'\(\dfrac\pi6\)', r'\(\dfrac\pi4\)', r'\(\dfrac\pi3\)', r'\(\dfrac\pi2\)'], 'C',
  model=r'\(\vec b+\vec c=-\vec a\): \(9+16+2\vec b\cdot\vec c=37\), so \(\vec b\cdot\vec c=6\) and \(\cos\theta=\dfrac6{12}=\dfrac12\), \(\theta=\dfrac\pi3\).')
q(12, 309, 'linear', 1, r'Find the integrating factor of \((x+2y^3)\dfrac{dy}{dx}=2y\).', [r'\(e^{y^2/2}\)', r'\(\dfrac1{\sqrt y}\)', r'\(\dfrac1{y^2}\)', r'\(e^{-1/y^2}\)'], 'B',
  model=r'Treat \(x\) as the unknown: \(\dfrac{dx}{dy}-\dfrac{1}{2y}x=y^2\). IF \(=e^{-\int\frac{dy}{2y}}=y^{-1/2}=\dfrac1{\sqrt y}\).')
q(13, 303, 'transpose', 1, r'\(A=\begin{bmatrix}7&0&x\\0&7&0\\0&0&y\end{bmatrix}\) is a scalar matrix. Find \(y^x\).', ['0', '1', '7', r'\(\pm7\)'], 'B',
  model=r'A scalar matrix is diagonal with equal diagonal entries, so \(x=0\) and \(y=7\). Then \(y^x=7^0=1\).')
q(14, 312, 'corner-point', 1, r'An LPP has corner points \((2,72),\ (15,20),\ (40,15)\) and objective \(Z=18x+9y\). Which is right?',
  [r'max at \((2,72)\), min at \((15,20)\)', r'max at \((15,20)\), min at \((40,15)\)', r'max at \((40,15)\), min at \((15,20)\)', r'max at \((40,15)\), min at \((2,72)\)'], 'C',
  model=r'\(Z(2,72)=684\), \(Z(15,20)=450\), \(Z(40,15)=855\). Max at \((40,15)\), min at \((15,20)\). (The same item appeared in 2023.)')
q(15, 304, 'inverse', 1, r'\(A\) and \(B\) are invertible. Which statement is <b>not</b> correct?',
  [r'\((A+B)^{-1}=B^{-1}+A^{-1}\)', r'\((AB)^{-1}=B^{-1}A^{-1}\)', r'\(\operatorname{adj}A=|A|A^{-1}\)', r'\(|A|^{-1}=|A^{-1}|\)'], 'A',
  model=r'There is no rule for the inverse of a sum; for example \(A=B=I\) gives \((2I)^{-1}=\tfrac12I\ne2I\). The other three are standard results.')
q(16, 312, 'corner-point', 1, r'The feasible region of an LPP with objective \(Z=ax+by\) is bounded. Then \(Z\)',
  ['has only a maximum', 'has only a minimum', 'has both a maximum and a minimum', 'has neither'], 'C',
  model=r'On a bounded feasible region both extreme values exist and occur at corner points.')
q(17, 308, 'area-curve', 1, r'Which integral gives the area between the upper half of \(y^2=x\), the line \(x=4\) and the \(x\)-axis?',
  [r'\(\int_0^4x\,dx\)', r'\(\int_0^2y^2\,dy\)', r'\(2\int_0^4\sqrt x\,dx\)', r'\(\int_0^4\sqrt x\,dx\)'], 'D',
  model=r'The upper branch is \(y=\sqrt x\) for \(0\le x\le4\), so the area is \(\int_0^4\sqrt x\,dx\).')
q(18, 302, 'domain-range', 1, r'A graph shows \(y=\cos x\) for \(-\tfrac\pi2\le x\le\pi\). Which describes the graph of its inverse (principal branch)?',
  [r'an increasing curve from \(\left(-1,-\tfrac\pi2\right)\) through the origin to \(\left(1,\tfrac\pi2\right)\)', r'an increasing curve through the origin defined for all real \(x\)', r'a decreasing curve from \((-1,\pi)\) to \((1,0)\), passing through \(\left(0,\tfrac\pi2\right)\)', r'a decreasing curve defined for all real \(x\), between the lines \(y=0\) and \(y=\pi\)'], 'C',
  model=r'\(\cos^{-1}:[-1,1]\to[0,\pi]\) is decreasing, with \(\cos^{-1}(-1)=\pi\), \(\cos^{-1}0=\tfrac\pi2\), \(\cos^{-1}1=0\).')
q(19, 301, 'function-types', 1, r'Assertion (A): \(f:\mathbb{Z}\to\mathbb{Z}\), \(f(x)=3x-5\), is a bijection.<br>Reason (R): A function is a bijection when it is both one-one and onto.',
  ans='D', ar=True,
  model=r'\(f\) is one-one, but not onto \(\mathbb{Z}\): \(3x-5=0\) has no integer solution. So A is false; R is the definition and is true.')
q(20, 305, 'continuity', 1, r'Assertion (A): \(f(x)=3x-8\) for \(x\le5\) and \(f(x)=2k\) for \(x>5\) is continuous at \(x=5\) when \(k=\dfrac52\).<br>Reason (R): \(f\) is continuous at \(x=a\) when \(\lim_{x\to a^-}f(x)=\lim_{x\to a^+}f(x)=f(a)\).',
  ans='D', ar=True,
  model=r'\(f(5)=7\), so we need \(2k=7\), \(k=\dfrac72\), not \(\dfrac52\). A is false and R is true.')

# Section B
q('21a', 305, 'chain', 2, r'Differentiate \(2^{\cos^2x}\) with respect to \(\cos^2x\).',
  scheme=[(r'Put \(u=\cos^2x\); the function is \(2^u\)', 1), (r'\(\dfrac{d}{du}2^u=2^u\log2=2^{\cos^2x}\log2\)', 1)],
  model=r'With \(u=\cos^2x\) we need \(\dfrac{d}{du}2^u=2^u\log2=2^{\cos^2x}\log2\).')
q('21b', 305, 'implicit', 2, r'If \(\tan^{-1}(x^2+y^2)=a^2\), find \(\dfrac{dy}{dx}\).',
  scheme=[(r'\(x^2+y^2=\tan a^2\), a constant', 1), (r'\(2x+2y\dfrac{dy}{dx}=0\Rightarrow\dfrac{dy}{dx}=-\dfrac xy\)', 1)],
  model=r'\(x^2+y^2=\tan(a^2)\) is constant, so \(2x+2yy\'=0\) and \(\dfrac{dy}{dx}=-\dfrac xy\).'.replace("\\'", "'"))
q(22, 302, 'principal-value', 2, r'Evaluate \(\tan^{-1}\left[2\sin\left(2\cos^{-1}\dfrac{\sqrt3}2\right)\right]\).',
  scheme=[(r'\(\cos^{-1}\tfrac{\sqrt3}2=\tfrac\pi6\), so \(2\sin\tfrac\pi3=\sqrt3\)', 1), (r'\(\tan^{-1}\sqrt3=\tfrac\pi3\)', 1)],
  model=r'\(\cos^{-1}\tfrac{\sqrt3}2=\tfrac\pi6\); \(2\sin\tfrac\pi3=\sqrt3\); \(\tan^{-1}\sqrt3=\tfrac\pi3\).')
q(23, 310, 'cross', 2, r'The diagonals of a parallelogram are \(\vec a=2\hat i-\hat j+\hat k\) and \(\vec b=\hat i+3\hat j-\hat k\). Find its area.',
  scheme=[(r'\(\vec a\times\vec b=-2\hat i+3\hat j+7\hat k\)', 1), (r'Area \(=\tfrac12|\vec a\times\vec b|=\tfrac{\sqrt{62}}2\) square units', 1)],
  model=r'\(\vec a\times\vec b=-2\hat i+3\hat j+7\hat k\), \(|\vec a\times\vec b|=\sqrt{62}\). Area from diagonals \(=\tfrac12\sqrt{62}\) square units.')
q(24, 306, 'increasing', 2, r'Find where \(f(x)=5x^{3/2}-3x^{5/2}\) (\(x>0\)) is (i) increasing, (ii) decreasing.',
  scheme=[(r"\(f'(x)=\tfrac{15}2x^{1/2}-\tfrac{15}2x^{3/2}=\tfrac{15}2\sqrt x(1-x)\)", 1), (r'Increasing on \((0,1)\), decreasing on \((1,\infty)\)', 1)],
  model=r"\(f'(x)=\tfrac{15}{2}\sqrt x\,(1-x)\). It is positive for \(0<x<1\) and negative for \(x>1\): increasing on \((0,1)\), decreasing on \((1,\infty)\).")
q('25a', 310, 'dot', 2, r'Two kite strings cross and are modelled by \(\vec a=3\hat i+\hat j+2\hat k\) and \(\vec b=2\hat i-2\hat j+4\hat k\). Find the angle between them (the strings are taut).',
  scheme=[(r'\(\vec a\cdot\vec b=12\), \(|\vec a|=\sqrt{14}\), \(|\vec b|=\sqrt{24}\)', 1), (r'\(\cos\theta=\dfrac{12}{\sqrt{336}}=\dfrac{\sqrt{21}}7\), \(\theta=\cos^{-1}\dfrac{\sqrt{21}}7\)', 1)],
  model=r'\(\cos\theta=\dfrac{6-2+8}{\sqrt{14}\sqrt{24}}=\dfrac{12}{4\sqrt{21}}=\dfrac{\sqrt{21}}{7}\), so \(\theta=\cos^{-1}\dfrac{\sqrt{21}}7\).')
q('25b', 310, 'basics', 2, r'Find a vector of magnitude 21 pointing opposite to \(\vec{AB}\), where \(A(2,1,3)\) and \(B(8,-1,0)\).',
  scheme=[(r'\(\vec{AB}=6\hat i-2\hat j-3\hat k\), \(|\vec{AB}|=7\)', 1), (r'Required vector \(=-21\cdot\dfrac{\vec{AB}}7=-18\hat i+6\hat j+9\hat k\)', 1)],
  model=r'\(\vec{AB}=6\hat i-2\hat j-3\hat k\) with length 7. Opposite direction, length 21: \(-3\vec{AB}=-18\hat i+6\hat j+9\hat k\).')

# Section C
q(26, 306, 'rate', 3, r'Each side of an equilateral triangle grows at 3 cm/s. How fast is the area growing when a side is 15 cm?',
  scheme=[(r'\(A=\tfrac{\sqrt3}4a^2\)', 1), (r'\(\dfrac{dA}{dt}=\tfrac{\sqrt3}2a\dfrac{da}{dt}\)', 1), (r'\(=\tfrac{\sqrt3}2\cdot15\cdot3=\tfrac{45\sqrt3}2\ \text{cm}^2/\text{s}\)', 1)],
  model=r'\(A=\tfrac{\sqrt3}4a^2\), so \(\dfrac{dA}{dt}=\tfrac{\sqrt3}2a\dfrac{da}{dt}=\tfrac{\sqrt3}2(15)(3)=\tfrac{45\sqrt3}2\ \text{cm}^2/\text{s}\).')
q(27, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=x+2y\) subject to \(x-y\ge0,\ x-2y\ge-2,\ x\ge0,\ y\ge0\).',
  scheme=[('Correct graph with the (unbounded) feasible region shaded', 1.5), (r'Corners \((0,0)\to0\) and \((2,2)\to6\)', 1), (r'The region is unbounded and \(x+2y>6\) meets it, so \(Z\) has no maximum', 0.5)],
  model=r'Corners: \((0,0)\) with \(Z=0\) and \((2,2)\) with \(Z=6\). The region is unbounded and the half-plane \(x+2y>6\) shares points with it (for example \((6,3)\) gives 12), so \(Z\) has no maximum value.')
q('28a', 307, 'special', 3, r'Find \(\displaystyle\int\frac{x+\sin x}{1+\cos x}\,dx\).',
  scheme=[(r'\(\dfrac{x+\sin x}{1+\cos x}=\tfrac x2\sec^2\tfrac x2+\tan\tfrac x2\)', 1), (r'By parts, \(\int\tfrac x2\sec^2\tfrac x2\,dx=x\tan\tfrac x2-\int\tan\tfrac x2\,dx\)', 1), (r'\(=x\tan\tfrac x2+C\)', 1)],
  model=r'\(1+\cos x=2\cos^2\tfrac x2\) and \(\sin x=2\sin\tfrac x2\cos\tfrac x2\), so the integrand is \(\tfrac x2\sec^2\tfrac x2+\tan\tfrac x2\). Integrating the first part by parts cancels the second: \(x\tan\tfrac x2+C\).')
q('28b', 307, 'substitution', 3, r'Evaluate \(\displaystyle\int_0^{\pi/4}\frac{dx}{\cos^3x\sqrt{2\sin2x}}\).',
  scheme=[(r'\(\sqrt{2\sin2x}=2\sqrt{\sin x\cos x}\); integrand \(=\dfrac{\sec^4x}{2\sqrt{\tan x}}\)', 1), (r'Put \(\tan x=t\): \(\tfrac12\int_0^1\dfrac{1+t^2}{\sqrt t}dt\)', 1), (r'\(=\tfrac12\left[2\sqrt t+\tfrac25t^{5/2}\right]_0^1=\tfrac65\)', 1)],
  model=r'Write the integrand as \(\dfrac{\sec^2x\cdot\sec^2x}{2\sqrt{\tan x}}\). With \(t=\tan x\): \(\tfrac12\int_0^1(t^{-1/2}+t^{3/2})dt=\tfrac12\left(2+\tfrac25\right)=\tfrac65\).')
q('29a', 311, 'shortest-distance', 3, r'Show that \(\vec r=(1-\lambda)\hat i+(\lambda-2)\hat j+(3-2\lambda)\hat k\) and \(\vec r=(\mu+1)\hat i+(2\mu-1)\hat j-(2\mu+1)\hat k\) are skew, and find the shortest distance between them.',
  scheme=[(r'\(\vec a_1=\hat i-2\hat j+3\hat k,\ \vec b_1=-\hat i+\hat j-2\hat k;\ \vec a_2=\hat i-\hat j-\hat k,\ \vec b_2=\hat i+2\hat j-2\hat k\)', 1), (r'\(\vec b_1\times\vec b_2=2\hat i-4\hat j-3\hat k\); \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=8\ne0\), so skew', 1), (r'\(d=\dfrac{8}{\sqrt{29}}\) units', 1)],
  model=r'\(\vec b_1\times\vec b_2=2\hat i-4\hat j-3\hat k\) (not zero, so not parallel) and \((\vec a_2-\vec a_1)\cdot(\vec b_1\times\vec b_2)=(0,1,-4)\cdot(2,-4,-3)=8\ne0\), so the lines do not meet: they are skew. \(d=\dfrac{8}{\sqrt{29}}\) units.')
q('29b', 310, 'basics', 3, r'In a cricket match the bowler, wicket keeper and leg-slip fielder stand on a line at \(\vec B=2\hat i+8\hat j\), \(\vec W=6\hat i+12\hat j\) and \(\vec F=12\hat i+18\hat j\). In what ratio does the wicket keeper divide the segment from bowler to fielder?',
  scheme=[(r'\(\vec W=\dfrac{m\vec F+n\vec B}{m+n}\)', 1), (r'\(6(m+n)=12m+2n\Rightarrow 6m=4n\)', 1), (r'Ratio \(2:3\) (internally)', 1)],
  model=r'Section formula: \(6=\dfrac{12m+2n}{m+n}\) gives \(m:n=2:3\); the \(y\)-coordinates agree: \(\dfrac{18\cdot2+8\cdot3}{5}=12\). So \(W\) divides \(BF\) internally in the ratio \(2:3\).')
q('30a', 313, 'random-variable', 3, r'The number \(X\) of students absent on a Saturday has distribution \(X=0,2,4,5\) with probabilities \(p,2p,3p,p\). (i) Find \(p\). [1] (ii) Find the mean number absent. [2]',
  scheme=[(r'(i) \(7p=1\Rightarrow p=\tfrac17\)', 1), (r'(ii) \(E(X)=0\cdot p+2\cdot2p+4\cdot3p+5\cdot p=21p\)', 1), (r'\(=3\)', 1)],
  model=r'(i) \(p+2p+3p+p=1\), so \(p=\tfrac17\). (ii) \(E(X)=4p+12p+5p=21p=3\).')
q('30b', 313, 'bayes', 3, r'3000 people apply for a job; two-thirds are women. In the written test a man gets a distinction with probability 0.4 and a woman with probability 0.35. Find the probability that a randomly chosen candidate gets a distinction.',
  scheme=[(r'\(P(M)=\tfrac13,\ P(W)=\tfrac23\)', 1), (r'\(P(D)=\tfrac13(0.4)+\tfrac23(0.35)\)', 1), (r'\(=\tfrac{1.1}3=\tfrac{11}{30}\)', 1)],
  model=r'Total probability: \(P(D)=\tfrac13\times0.4+\tfrac23\times0.35=\tfrac{0.4+0.7}{3}=\tfrac{11}{30}\).')
q(31, 308, 'area-curve', 3, r'Sketch \(y=|x+3|\) and use integration to find the area between it, the \(x\)-axis, \(x=-6\) and \(x=0\).',
  scheme=[('Correct sketch (V shape with vertex at \\((-3,0)\\))', 1), (r'Area \(=\int_{-6}^{-3}-(x+3)\,dx+\int_{-3}^{0}(x+3)\,dx\)', 1), (r'\(=\tfrac92+\tfrac92=9\) square units', 1)],
  model=r'\(|x+3|=-(x+3)\) for \(x<-3\) and \(x+3\) for \(x\ge-3\). Area \(=\int_{-6}^{-3}-(x+3)dx+\int_{-3}^0(x+3)dx=\tfrac92+\tfrac92=9\) square units.')

# Section D
q('32a', 305, 'implicit', 5, r'If \(\sqrt{1-x^2}+\sqrt{1-y^2}=a(x-y)\), prove that \(\dfrac{dy}{dx}=\sqrt{\dfrac{1-y^2}{1-x^2}}\).',
  scheme=[(r'Put \(x=\sin A,\ y=\sin B\)', 1), (r'\(\cos A+\cos B=a(\sin A-\sin B)\Rightarrow\cot\tfrac{A-B}2=a\)', 2), (r'\(\sin^{-1}x-\sin^{-1}y=2\cot^{-1}a\)', 1), (r'Differentiate to get the result', 1)],
  model=r'With \(x=\sin A,\ y=\sin B\), sum-to-product gives \(\cot\tfrac{A-B}{2}=a\), so \(\sin^{-1}x-\sin^{-1}y\) is constant. Differentiating: \(\dfrac1{\sqrt{1-x^2}}-\dfrac1{\sqrt{1-y^2}}\dfrac{dy}{dx}=0\). (The same item appeared in 2024 as a 3-mark question.)')
q('32b', 305, 'parametric', 5, r'\(x=a\left(\cos\theta+\log\tan\dfrac\theta2\right)\) and \(y=\sin\theta\). Find \(\dfrac{d^2y}{dx^2}\) at \(\theta=\dfrac\pi4\).',
  scheme=[(r'\(\dfrac{dx}{d\theta}=a\left(-\sin\theta+\dfrac1{\sin\theta}\right)=\dfrac{a\cos^2\theta}{\sin\theta}\)', 1.5), (r'\(\dfrac{dy}{dx}=\dfrac{\cos\theta}{a\cos^2\theta/\sin\theta}=\dfrac{\tan\theta}a\)', 1), (r'\(\dfrac{d^2y}{dx^2}=\dfrac{\sec^2\theta}{a}\cdot\dfrac{\sin\theta}{a\cos^2\theta}\)', 1.5), (r'At \(\tfrac\pi4\): \(\dfrac{2\sqrt2}{a^2}\)', 1)],
  model=r'\(\dfrac{dx}{d\theta}=\dfrac{a\cos^2\theta}{\sin\theta}\), \(\dfrac{dy}{d\theta}=\cos\theta\), so \(\dfrac{dy}{dx}=\dfrac{\tan\theta}{a}\). Then \(\dfrac{d^2y}{dx^2}=\dfrac{\sec^2\theta}{a}\cdot\dfrac{\sin\theta}{a\cos^2\theta}=\dfrac{\sin\theta}{a^2\cos^4\theta}\), which is \(\dfrac{2\sqrt2}{a^2}\) at \(\theta=\tfrac\pi4\).')
q(33, 306, 'absolute-extrema', 5, r'Find the absolute maximum and absolute minimum of \(f(x)=2x^3-15x^2+36x+1\) on \([1,5]\).',
  scheme=[(r"\(f'(x)=6(x-2)(x-3)\), critical points \(x=2,3\)", 2), (r'\(f(1)=24,\ f(2)=29,\ f(3)=28,\ f(5)=56\)', 2), (r'Absolute max 56 at \(x=5\); absolute min 24 at \(x=1\)', 1)],
  model=r"\(f'(x)=6x^2-30x+36=6(x-2)(x-3)\). Values: \(f(1)=24,\ f(2)=29,\ f(3)=28,\ f(5)=56\). Absolute maximum 56 at \(x=5\), absolute minimum 24 at \(x=1\).")
q('34a', 311, 'line', 5, r"Find the reflection \(A'\) of \(A(1,6,3)\) in the line \(\dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\), and the equation of the line \(AA'\).",
  scheme=[(r'Foot \(M(\lambda,2\lambda+1,3\lambda+2)\) with \(\vec{AM}\cdot(1,2,3)=0\)', 1), (r'\(14\lambda-14=0\Rightarrow\lambda=1\), \(M(1,3,5)\)', 2), (r"\(A'=2M-A=(1,0,7)\)", 1), (r"Line \(AA'\): \(\dfrac{x-1}0=\dfrac{y-6}{-3}=\dfrac{z-3}{2}\)", 1)],
  model=r"Foot \(M=(\lambda,2\lambda+1,3\lambda+2)\): \((\lambda-1)+2(2\lambda-5)+3(3\lambda-1)=0\) gives \(\lambda=1\), \(M=(1,3,5)\). Then \(A'=(1,0,7)\) and \(AA'\) has direction \((0,-6,4)\): \(\dfrac{x-1}0=\dfrac{y-6}{-3}=\dfrac{z-3}2\).")
q('34b', 311, 'line', 5, r'Find a point \(P\) on \(\dfrac{x+5}1=\dfrac{y+3}4=\dfrac{z-6}{-9}\) whose distance from \(Q(2,4,-1)\) is 7 units, and the equation of the line \(PQ\).',
  scheme=[(r'\(P(\lambda-5,4\lambda-3,6-9\lambda)\)', 1), (r'\((\lambda-7)^2+(4\lambda-7)^2+(7-9\lambda)^2=49\Rightarrow98\lambda^2-196\lambda+98=0\)', 2), (r'\(\lambda=1\), \(P(-4,1,-3)\)', 1), (r'\(PQ\): \(\dfrac{x-2}6=\dfrac{y-4}3=\dfrac{z+1}2\)', 1)],
  model=r'A point on the line is \((\lambda-5,4\lambda-3,6-9\lambda)\). \(PQ^2=49\) gives \(98(\lambda-1)^2=0\), so \(\lambda=1\) and \(P=(-4,1,-3)\). \(\vec{PQ}=(6,3,2)\): \(\dfrac{x-2}6=\dfrac{y-4}3=\dfrac{z+1}2\).')
q(35, 304, 'linear-system', 5, r'A school places 180 students in Sports, Music and Drama clubs. Sports has as many students as Music and Drama together, and Music has 20 more than half of Sports. Use the matrix method to find each club\'s size.'.replace("\\'", "'"),
  scheme=[(r'\(s-m-d=0,\ -s+2m=40,\ s+m+d=180\)', 1), (r'\(|A|=4\ne0\) and \(A^{-1}\) (or adjoint) found', 2), (r'\(X=A^{-1}B\)', 1), (r'Sports 90, Music 65, Drama 25', 1)],
  model=r'Equations: \(s=m+d\), \(m=\tfrac s2+20\), \(s+m+d=180\), i.e. \(\begin{bmatrix}1&-1&-1\\-1&2&0\\1&1&1\end{bmatrix}\begin{bmatrix}s\\m\\d\end{bmatrix}=\begin{bmatrix}0\\40\\180\end{bmatrix}\). \(|A|=4\); solving \(X=A^{-1}B\): \(s=90,\ m=65,\ d=25\).')

# Section E
q(36, 306, 'maxima-minima', 4, r'<b>Solar panel roof.</b> A rectangular solar panel area is fenced with 300 m of edging, including one partition parallel to one pair of sides that splits it into two parts. Let \(x\) m be the side perpendicular to the partition and \(y\) m the side parallel to it.<br>(i) Write the equation for the total edging in terms of \(x\) and \(y\). [1]<br>(ii) Write the area as a function of \(x\). [1]<br>(iii)(a) Find the critical point and use the second derivative test to find the maximum area. [2]<br>OR (iii)(b) Use the first derivative test to find the maximum area. [2]',
  scheme=[(r'(i) \(2x+3y=300\)', 1), (r'(ii) \(A(x)=xy=\dfrac{x(300-2x)}3=100x-\dfrac23x^2\)', 1), (r"(iii) \(A'(x)=100-\tfrac43x=0\Rightarrow x=75\); \(A''<0\) (or \(A'\) changes from + to −); \(y=50\), maximum area \(3750\ \text{m}^2\)", 2)],
  model=r"(i) Two sides of length \(x\) plus three of length \(y\) (two sides and the partition): \(2x+3y=300\). (ii) \(A=x\cdot\dfrac{300-2x}{3}\). (iii) \(A'(x)=100-\tfrac43x=0\) at \(x=75\); \(A''=-\tfrac43<0\), so this is a maximum: \(y=50\), area \(3750\ \text{m}^2\).")
q(37, 301, 'relation-types', 4, r'<b>Five relations.</b> On \(A=\{1,2,3\}\): \(R_1=\{(2,3)\), \((3,2)\}\), \(R_2=\{(1,2)\), \((1,3)\), \((3,2)\}\), \(R_3=\{(1,2)\), \((2,1)\), \((1,1)\}\), \(R_4=\{(1,1)\), \((1,2)\), \((3,3)\), \((2,2)\}\), \(R_5=\{(1,1)\), \((1,2)\), \((3,3)\), \((2,2)\), \((2,1)\), \((2,3)\), \((3,2)\}\).<br>(i) Which is reflexive and transitive but not symmetric? [1]<br>(ii) Which is reflexive and symmetric but not transitive? [1]<br>(iii)(a) Which are symmetric but neither reflexive nor transitive? [2]<br>OR (iii)(b) Which pairs must be added to \(R_2\) to make it an equivalence relation? [2]',
  scheme=[(r'(i) \(R_4\)', 1), (r'(ii) \(R_5\) (it has \((1,2)\), \((2,3)\) but not \((1,3)\))', 1), (r'(iii)(a) \(R_1\) and \(R_3\); or (iii)(b) add \((1,1)\), \((2,2)\), \((3,3)\), \((2,1)\), \((3,1)\), \((2,3)\)', 2)],
  model=r'(i) \(R_4\): all \((a,a)\) present, transitive, but \((1,2)\) without \((2,1)\). (ii) \(R_5\): reflexive and symmetric, but \((1,2)\), \((2,3)\in R_5\) while \((1,3)\notin R_5\). (iii)(a) \(R_1\) and \(R_3\) (\(R_1\) lacks \((2,2)\); \(R_3\) lacks \((2,2)\)). (iii)(b) Add \((1,1)\), \((2,2)\), \((3,3)\) for reflexivity and \((2,1)\), \((3,1)\), \((2,3)\) for symmetry; the result is all of \(A\times A\), which is transitive.')
q(38, 313, 'bayes', 4, r'<b>Bank loans.</b> Customers take a fixed, floating or variable rate loan with probabilities 10%, 20% and 70%. The chance of defaulting is 5%, 3% and 1% for these three types.<br>(i) Find the probability that a customer defaults. [2]<br>(ii) A customer has defaulted. Find the probability that the loan was at a variable rate. [2]',
  scheme=[(r'(i) \(0.1(0.05)+0.2(0.03)+0.7(0.01)=0.018\)', 2), (r'(ii) \(\dfrac{0.007}{0.018}=\dfrac7{18}\)', 2)],
  model=r'(i) Total probability: \(0.005+0.006+0.007=0.018\). (ii) Bayes: \(P(V|D)=\dfrac{0.007}{0.018}=\dfrac{7}{18}\).')

P.save()
