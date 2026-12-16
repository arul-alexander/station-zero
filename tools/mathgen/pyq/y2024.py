from lib import Paper
P = Paper(2024)
q = P.q

# Section A
q(1, 301, 'function-types', 1, r'Let \(\mathbb{R}_+\) be the set of non-negative real numbers and let \(f:\mathbb{R}_+\to\mathbb{R}\) be given by \(f(x)=4x+3\). Which statement about \(f\) is true?',
  ['one-one but not onto', 'onto but not one-one', 'both one-one and onto', 'neither one-one nor onto'], 'A',
  model=r'\(f(x_1)=f(x_2)\Rightarrow 4x_1+3=4x_2+3\Rightarrow x_1=x_2\), so \(f\) is one-one. For \(x\ge 0\), \(f(x)\ge 3\), so values such as \(0\) are never reached and \(f\) is not onto \(\mathbb{R}\).')
q(2, 303, 'operations', 1, r'A matrix has 36 entries. How many different orders can it have?', ['13', '3', '5', '9'], 'D',
  model=r'An order \(m\times n\) needs \(mn=36\). The divisors of 36 are 1, 2, 3, 4, 6, 9, 12, 18, 36, so there are 9 orders.')
q(3, 305, 'continuity', 1, r'Let \(f(x)=x^2+3\) for \(x\ne 0\) and \(f(0)=1\). Which statement is true?',
  [r'\(f\) is continuous and differentiable for every \(x\in\mathbb{R}\)', r'\(f\) is continuous for every \(x\in\mathbb{R}\)', r'\(f\) is continuous and differentiable for every \(x\in\mathbb{R}-\{0\}\)', r'\(f\) is discontinuous at infinitely many points'], 'C',
  model=r'\(\lim_{x\to 0}f(x)=3\ne f(0)=1\), so \(f\) breaks at \(x=0\) only. Away from 0 it is a polynomial, so it is continuous and differentiable on \(\mathbb{R}-\{0\}\).')
q(4, 306, 'increasing', 1, r'\(f\) is continuous on \([a,b]\) and differentiable on \((a,b)\). Which condition makes \(f\) strictly increasing on \((a,b)\)?',
  [r"\(f'(x)<0\) for all \(x\in(a,b)\)", r"\(f'(x)>0\) for all \(x\in(a,b)\)", r"\(f'(x)=0\) for all \(x\in(a,b)\)", r"\(f(x)>0\) for all \(x\in(a,b)\)"], 'B',
  model=r"A positive derivative throughout \((a,b)\) makes \(f\) strictly increasing there.")
q(5, 303, 'equality', 1, r'Given \(\begin{bmatrix}x+y & 2\\ 5 & xy\end{bmatrix}=\begin{bmatrix}6 & 2\\ 5 & 8\end{bmatrix}\), find \(\dfrac{24}{x}+\dfrac{24}{y}\).', ['7', '6', '8', '18'], 'D',
  model=r'Equal matrices give \(x+y=6\) and \(xy=8\). Then \(\dfrac{24}{x}+\dfrac{24}{y}=\dfrac{24(x+y)}{xy}=\dfrac{24\cdot 6}{8}=18\).')
q(6, 307, 'properties', 1, r'Which integral is always equal to \(\int_a^b f(x)\,dx\)?',
  [r'\(\int_a^b f(a-x)\,dx\)', r'\(\int_a^b f(a+b-x)\,dx\)', r'\(\int_a^b f(x-(a+b))\,dx\)', r'\(\int_a^b f((a-x)+(b-x))\,dx\)'], 'B',
  model=r'Put \(t=a+b-x\): the limits swap and \(dx=-dt\), so \(\int_a^b f(x)\,dx=\int_a^b f(a+b-x)\,dx\).')
q(7, 310, 'dot', 1, r'The angle \(\theta\) between unit vectors \(\hat a\) and \(\hat b\) satisfies \(\sin\theta=\dfrac35\). What is \(\hat a\cdot\hat b\)?',
  [r'\(\pm\dfrac35\)', r'\(\pm\dfrac34\)', r'\(\pm\dfrac45\)', r'\(\pm\dfrac43\)'], 'C',
  model=r'\(\hat a\cdot\hat b=\cos\theta=\pm\sqrt{1-\tfrac{9}{25}}=\pm\dfrac45\) (the sign depends on whether \(\theta\) is acute or obtuse).')
q(8, 309, 'linear', 1, r'Find the integrating factor of \((1-x^2)\dfrac{dy}{dx}+xy=ax\), where \(-1<x<1\).',
  [r'\(\dfrac{1}{x^2-1}\)', r'\(\dfrac{1}{\sqrt{x^2-1}}\)', r'\(\dfrac{1}{1-x^2}\)', r'\(\dfrac{1}{\sqrt{1-x^2}}\)'], 'D',
  model=r'Standard form: \(\dfrac{dy}{dx}+\dfrac{x}{1-x^2}y=\dfrac{ax}{1-x^2}\). IF \(=e^{\int \frac{x}{1-x^2}dx}=e^{-\frac12\log(1-x^2)}=\dfrac{1}{\sqrt{1-x^2}}\).')
q(9, 311, 'direction', 1, r'A line has direction cosines \(\sqrt3k,\ \sqrt3k,\ \sqrt3k\). Find \(k\).',
  [r'\(\pm 1\)', r'\(\pm\sqrt3\)', r'\(\pm 3\)', r'\(\pm\dfrac13\)'], 'D',
  model=r'Direction cosines satisfy \(l^2+m^2+n^2=1\): \(3k^2+3k^2+3k^2=9k^2=1\), so \(k=\pm\dfrac13\).')
q(10, 312, 'corner-point', 1, r'A linear programming problem is about finding the best value of which kind of function?',
  ['a logarithmic function', 'a linear function', 'a quadratic function', 'an exponential function'], 'B',
  model=r'The objective \(Z=ax+by\) and all the constraints are linear.')
q(11, 313, 'conditional', 1, r"Events \(A\) and \(B\) satisfy \(P(A|B)=P(A'|B)\). Which of these must be true?",
  [r"\(P(A)=P(A')\)", r'\(P(A)=2P(B)\)', r'\(P(A\cap B)=\dfrac12P(B)\)', r'\(P(A\cap B)=2P(B)\)'], 'C',
  model=r"\(P(A|B)+P(A'|B)=1\) and the two are equal, so \(P(A|B)=\dfrac12\), that is \(P(A\cap B)=\dfrac12P(B)\).")
q(12, 304, 'value', 1, r'Evaluate \(\begin{vmatrix}x+1 & x-1\\ x^2+x+1 & x^2-x+1\end{vmatrix}\).', [r'\(2x^3\)', '2', '0', r'\(2x^3-2\)'], 'B',
  model=r'\((x+1)(x^2-x+1)-(x-1)(x^2+x+1)=(x^3+1)-(x^3-1)=2\).')
q(13, 305, 'chain', 1, r'Find the derivative of \(\sin(x^2)\) with respect to \(x\) at \(x=\sqrt\pi\).', ['1', '−1', r'\(-2\sqrt\pi\)', r'\(2\sqrt\pi\)'], 'C',
  model=r'\(\dfrac{d}{dx}\sin(x^2)=2x\cos(x^2)\). At \(x=\sqrt\pi\): \(2\sqrt\pi\cos\pi=-2\sqrt\pi\).')
q(14, 309, 'order-degree', 1, r'Give the order and the degree of \(\left[1+\left(\dfrac{dy}{dx}\right)^2\right]^3=\dfrac{d^2y}{dx^2}\).', ['1, 2', '2, 3', '2, 1', '2, 6'], 'C',
  model=r'The highest derivative is \(\dfrac{d^2y}{dx^2}\) (order 2) and it appears to the power 1 in a polynomial equation (degree 1).')
q(15, 310, 'basics', 1, r'A vector starts at \(B(3,-4,7)\) and ends at \(A(2,-3,5)\). Write it in component form.',
  [r'\(\hat i-\hat j+2\hat k\)', r'\(\hat i+\hat j+2\hat k\)', r'\(-\hat i-\hat j-2\hat k\)', r'\(-\hat i+\hat j-2\hat k\)'], 'D',
  model=r'\(\vec{BA}=\vec A-\vec B=(2-3)\hat i+(-3+4)\hat j+(5-7)\hat k=-\hat i+\hat j-2\hat k\).')
q(16, 311, 'direction', 1, r'How far is the point \(P(a,b,c)\) from the \(y\)-axis?', ['\\(b\\)', '\\(b^2\\)', r'\(\sqrt{a^2+c^2}\)', r'\(a^2+c^2\)'], 'C',
  model=r'The foot of the perpendicular on the \(y\)-axis is \((0,b,0)\), so the distance is \(\sqrt{a^2+c^2}\).')
q(17, 312, 'corner-point', 1, r'How many corner points does the feasible region of \(x\ge 0,\ y\ge 0,\ x+y\ge 4\) have?', ['0', '1', '2', '3'], 'C',
  model=r'The region is unbounded with corners \((4,0)\) and \((0,4)\) only.')
q(18, 303, 'operations', 1, r'\(A\) and \(B\) are non-zero square matrices of the same order with \((A+B)^2=A^2+B^2\). Then',
  [r'\(AB=O\)', r'\(AB=-BA\)', r'\(BA=O\)', r'\(AB=BA\)'], 'B',
  model=r'\((A+B)^2=A^2+AB+BA+B^2\). Equating with \(A^2+B^2\) gives \(AB+BA=O\), i.e. \(AB=-BA\).')
q(19, 304, 'value', 1, r'Assertion (A): For \(A=\begin{bmatrix}1&\cos\theta&1\\-\cos\theta&1&\cos\theta\\-1&-\cos\theta&1\end{bmatrix}\) with \(\theta\in[0,2\pi]\), the value of \(|A|\) lies in \([2,4]\).<br>Reason (R): \(\cos\theta\in[-1,1]\) for every \(\theta\in[0,2\pi]\).',
  ans='A', ar=True,
  model=r'Expanding, \(|A|=2+2\cos^2\theta\). Since \(\cos\theta\in[-1,1]\), \(\cos^2\theta\in[0,1]\) and \(|A|\in[2,4]\). Both are true and R explains A.')
q(20, 311, 'direction', 1, r'Assertion (A): No line in space can be perpendicular to all three coordinate axes.<br>Reason (R): If a line makes angles \(\alpha,\beta,\gamma\) with the positive \(x\)-, \(y\)- and \(z\)-axes, then \(\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1\).',
  ans='A', ar=True,
  model=r'Perpendicular to all three axes would need \(\cos\alpha=\cos\beta=\cos\gamma=0\), making the sum 0, not 1. Both are true and R explains A.')

# Section B
q('21a', 305, 'continuity', 2, r'Is \(f(x)=x^2|x|\) differentiable at \(x=0\)? Justify.',
  scheme=[(r'Write \(f(x)=x^3\) for \(x\ge 0\) and \(f(x)=-x^3\) for \(x<0\)', 0.5), (r"Right-hand derivative at 0: \(\lim_{h\to0^+}\dfrac{h^3}{h}=0\)", 0.5), (r"Left-hand derivative at 0: \(\lim_{h\to0^-}\dfrac{-h^3}{h}=0\)", 0.5), (r'Equal, so \(f\) is differentiable at 0 with \(f\'(0)=0\)'.replace("\\'", "'"), 0.5)],
  model=r"\(f(x)=x^3\) for \(x\ge0\), \(-x^3\) for \(x<0\). RHD \(=\lim_{h\to0^+}h^2=0\), LHD \(=\lim_{h\to0^-}(-h^2)=0\). They agree, so \(f\) is differentiable at 0 and \(f'(0)=0\).")
q('21b', 305, 'chain', 2, r'If \(y=\sqrt{\tan\sqrt x}\), show that \(\sqrt x\,\dfrac{dy}{dx}=\dfrac{1+y^4}{4y}\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{1}{2\sqrt{\tan\sqrt x}}\cdot\sec^2\sqrt x\cdot\dfrac{1}{2\sqrt x}\)', 1), (r'Use \(\sec^2\sqrt x=1+\tan^2\sqrt x=1+y^4\) and \(\sqrt{\tan\sqrt x}=y\) to reach the result', 1)],
  model=r'Chain rule: \(\dfrac{dy}{dx}=\dfrac{\sec^2\sqrt x}{2\sqrt{\tan\sqrt x}}\cdot\dfrac{1}{2\sqrt x}\). So \(\sqrt x\dfrac{dy}{dx}=\dfrac{1+\tan^2\sqrt x}{4y}=\dfrac{1+y^4}{4y}\), since \(\tan\sqrt x=y^2\).')
q(22, 306, 'maxima-minima', 2, r'Prove that \(f(x)=4x^3-18x^2+27x-7\) has no local maximum and no local minimum.',
  scheme=[(r"\(f'(x)=12x^2-36x+27=3(2x-3)^2\)", 1), (r"\(f'(x)\ge0\) for all \(x\) and does not change sign at \(x=\tfrac32\), so there is no maximum or minimum", 1)],
  model=r"\(f'(x)=12x^2-36x+27=3(2x-3)^2\ge 0\). The only critical point is \(x=\tfrac32\), and \(f'\) stays non-negative on both sides of it, so \(f\) is increasing throughout and has neither a maximum nor a minimum.")
q('23a', 307, 'substitution', 2, r'Find \(\int x\sqrt{1+2x}\,dx\).',
  scheme=[(r'Put \(1+2x=t\): \(x=\tfrac{t-1}{2}\), \(dx=\tfrac{dt}{2}\), integral \(=\tfrac14\int (t^{3/2}-t^{1/2})\,dt\)', 1), (r'\(=\tfrac{1}{10}(1+2x)^{5/2}-\tfrac16(1+2x)^{3/2}+C\)', 1)],
  model=r'With \(t=1+2x\): \(\int x\sqrt{1+2x}\,dx=\tfrac14\int(t^{3/2}-t^{1/2})dt=\tfrac{1}{10}(1+2x)^{5/2}-\tfrac16(1+2x)^{3/2}+C\).')
q('23b', 307, 'definite', 2, r'Evaluate \(\displaystyle\int_0^{\pi^2/4}\frac{\sin\sqrt x}{\sqrt x}\,dx\).',
  scheme=[(r'Put \(\sqrt x=t\), \(\tfrac{dx}{2\sqrt x}=dt\); limits \(0\) to \(\tfrac\pi2\): \(2\int_0^{\pi/2}\sin t\,dt\)', 1), (r'\(=2[-\cos t]_0^{\pi/2}=2\)', 1)],
  model=r'With \(t=\sqrt x\): \(\int_0^{\pi^2/4}\dfrac{\sin\sqrt x}{\sqrt x}dx=2\int_0^{\pi/2}\sin t\,dt=2\).')
q(24, 310, 'dot', 2, r'Non-zero vectors \(\vec a\) and \(\vec b\) satisfy \((\vec a+\vec b)\perp\vec a\) and \((2\vec a+\vec b)\perp\vec b\). Prove that \(|\vec b|=\sqrt2\,|\vec a|\).',
  scheme=[(r'\((\vec a+\vec b)\cdot\vec a=0\Rightarrow |\vec a|^2+\vec a\cdot\vec b=0\)', 0.5), (r'\((2\vec a+\vec b)\cdot\vec b=0\Rightarrow 2\vec a\cdot\vec b+|\vec b|^2=0\)', 0.5), (r'Eliminate \(\vec a\cdot\vec b\): \(|\vec b|^2=2|\vec a|^2\), so \(|\vec b|=\sqrt2|\vec a|\)', 1)],
  model=r'From the first condition \(\vec a\cdot\vec b=-|\vec a|^2\). The second gives \(|\vec b|^2=-2\vec a\cdot\vec b=2|\vec a|^2\), so \(|\vec b|=\sqrt2|\vec a|\).')
q(25, 310, 'cross', 2, r'\(ABCD\) is a parallelogram with \(\vec{AB}=2\hat i-4\hat j+5\hat k\) and diagonal \(\vec{DB}=3\hat i-6\hat j+2\hat k\). Find \(\vec{AD}\) and the area of \(ABCD\).',
  scheme=[(r'\(\vec{AD}=\vec{AB}+\vec{BD}=\vec{AB}-\vec{DB}=-\hat i+2\hat j+3\hat k\)', 1), (r'Area \(=|\vec{AB}\times\vec{AD}|=|-22\hat i-11\hat j|=11\sqrt5\) square units', 1)],
  model=r'\(\vec{AD}=\vec{AB}-\vec{DB}=-\hat i+2\hat j+3\hat k\). \(\vec{AB}\times\vec{AD}=-22\hat i-11\hat j+0\hat k\), so the area is \(\sqrt{484+121}=11\sqrt5\) square units.')

# Section C
q('26a', 301, 'relation-types', 3, r'On \(A=\{1,2,3,4,5\}\) define \(R=\{(x,y):|x^2-y^2|<8\}\). Is \(R\) reflexive? Symmetric? Transitive?',
  scheme=[(r'Reflexive: \(|x^2-x^2|=0<8\) for every \(x\)', 1), (r'Symmetric: \(|x^2-y^2|=|y^2-x^2|\)', 1), (r'Not transitive: \((1,2),(2,3)\in R\) but \(|1-9|=8\not<8\), so \((1,3)\notin R\)', 1)],
  model=r'Reflexive since \(|x^2-x^2|=0<8\). Symmetric since \(|x^2-y^2|=|y^2-x^2|\). Not transitive: \((1,2)\in R\) (3 < 8) and \((2,3)\in R\) (5 < 8), but \(|1^2-3^2|=8\), so \((1,3)\notin R\).')
q('26b', 301, 'function-types', 3, r'\(f:\mathbb{R}\to\mathbb{R}\) is \(f(x)=ax+b\) with \(f(1)=1\) and \(f(2)=3\). Find \(f(x)\) and decide whether \(f\) is one-one and onto.',
  scheme=[(r'\(a+b=1,\ 2a+b=3\Rightarrow a=2,\ b=-1\), \(f(x)=2x-1\)', 1), (r'One-one: \(2x_1-1=2x_2-1\Rightarrow x_1=x_2\)', 1), (r'Onto: for any \(y\), \(x=\tfrac{y+1}{2}\in\mathbb{R}\) gives \(f(x)=y\)', 1)],
  model=r'\(a+b=1\) and \(2a+b=3\) give \(f(x)=2x-1\). It is one-one (\(2x_1-1=2x_2-1\Rightarrow x_1=x_2\)) and onto (\(x=\tfrac{y+1}2\) maps to \(y\)), so it is a bijection.')
q('27a', 305, 'implicit', 3, r'Given \(\sqrt{1-x^2}+\sqrt{1-y^2}=a(x-y)\), prove that \(\dfrac{dy}{dx}=\sqrt{\dfrac{1-y^2}{1-x^2}}\).',
  scheme=[(r'Put \(x=\sin A,\ y=\sin B\): \(\cos A+\cos B=a(\sin A-\sin B)\)', 1), (r'Sum-to-product gives \(\cot\tfrac{A-B}{2}=a\), so \(\sin^{-1}x-\sin^{-1}y=2\cot^{-1}a\)', 1), (r'Differentiate: \(\dfrac{1}{\sqrt{1-x^2}}-\dfrac{1}{\sqrt{1-y^2}}\dfrac{dy}{dx}=0\), giving the result', 1)],
  model=r'With \(x=\sin A\), \(y=\sin B\): \(2\cos\tfrac{A+B}2\cos\tfrac{A-B}2=2a\cos\tfrac{A+B}2\sin\tfrac{A-B}2\), so \(\cot\tfrac{A-B}{2}=a\) and \(\sin^{-1}x-\sin^{-1}y=2\cot^{-1}a\), a constant. Differentiating, \(\dfrac{dy}{dx}=\sqrt{\dfrac{1-y^2}{1-x^2}}\).')
q('27b', 305, 'log-diff', 3, r'Find \(\dfrac{dy}{dx}\) when \(y=(\tan x)^x\).',
  scheme=[(r'\(\log y=x\log\tan x\)', 1), (r'\(\dfrac1y\dfrac{dy}{dx}=\log\tan x+x\cdot\dfrac{\sec^2x}{\tan x}\)', 1), (r'\(\dfrac{dy}{dx}=(\tan x)^x\left[\log\tan x+\dfrac{x\sec^2x}{\tan x}\right]\)', 1)],
  model=r'Take logs: \(\log y=x\log\tan x\). Differentiate: \(\dfrac{dy}{dx}=(\tan x)^x\left[\log\tan x+x\sec^2x\cot x\right]\) (equivalently \(\log\tan x+2x\,\mathrm{cosec}\,2x\)).')
q('28a', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{x^2}{(x^2+4)(x^2+9)}\,dx\).',
  scheme=[(r'Put \(x^2=t\): \(\dfrac{t}{(t+4)(t+9)}=\dfrac{-4/5}{t+4}+\dfrac{9/5}{t+9}\)', 1.5), (r'\(=-\dfrac25\tan^{-1}\dfrac x2+\dfrac35\tan^{-1}\dfrac x3+C\)', 1.5)],
  model=r'\(\dfrac{x^2}{(x^2+4)(x^2+9)}=-\dfrac{4}{5(x^2+4)}+\dfrac{9}{5(x^2+9)}\). Integrating: \(-\dfrac25\tan^{-1}\dfrac x2+\dfrac35\tan^{-1}\dfrac x3+C\).')
q('28b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_1^3\left(|x-1|+|x-2|+|x-3|\right)dx\).',
  scheme=[(r'On \([1,3]\): \(|x-1|=x-1\), \(|x-3|=3-x\); split \(|x-2|\) at 2', 1), (r'\(\int_1^3(x-1)dx=2,\ \int_1^3|x-2|dx=1,\ \int_1^3(3-x)dx=2\)', 1.5), ('Total = 5', 0.5)],
  model=r'\(\int_1^3(x-1)dx=2\), \(\int_1^3|x-2|dx=\tfrac12+\tfrac12=1\), \(\int_1^3(3-x)dx=2\). The integral is \(5\).')
q(29, 309, 'homogeneous', 3, r'Solve \(x^2\dfrac{dy}{dx}-xy=x^2\cos^2\!\left(\dfrac{y}{2x}\right)\) given that \(y=\dfrac\pi2\) when \(x=1\).',
  scheme=[(r'Homogeneous: put \(y=vx\): \(x\dfrac{dv}{dx}=\cos^2\dfrac v2\)', 1), (r'\(\int\sec^2\dfrac v2\,dv=\int\dfrac{dx}{x}\Rightarrow 2\tan\dfrac{y}{2x}=\log|x|+C\)', 1), (r'\(x=1,\ y=\tfrac\pi2\Rightarrow C=2\): \(2\tan\dfrac{y}{2x}=\log|x|+2\)', 1)],
  model=r'Divide by \(x^2\): \(\dfrac{dy}{dx}=\dfrac yx+\cos^2\dfrac{y}{2x}\). With \(y=vx\): \(x\dfrac{dv}{dx}=\cos^2\dfrac v2\), so \(2\tan\dfrac v2=\log|x|+C\). The condition gives \(C=2\): \(2\tan\dfrac{y}{2x}=\log|x|+2\).')
q(30, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=500x+300y\) subject to \(x+2y\le12,\ 2x+y\le12,\ 4x+5y\ge20,\ x\ge0,\ y\ge0\).',
  scheme=[('Correct graph and shaded feasible region', 1.5), (r'Corner points \((5,0),(6,0),(4,4),(0,6),(0,4)\) with \(z=2500,3000,3200,1800,1200\)', 1), (r'Maximum \(z=3200\) at \((4,4)\)', 0.5)],
  model=r'Corners: \((5,0)\to2500\), \((6,0)\to3000\), \((4,4)\to3200\), \((0,6)\to1800\), \((0,4)\to1200\). The region is bounded, so the maximum is \(3200\) at \(x=4,\ y=4\).')
q(31, 313, 'independent', 3, r"\(E\) and \(F\) are independent with \(P(E')=0.6\) and \(P(E\cup F)=0.6\). Find \(P(F)\) and \(P(E'\cup F')\).",
  scheme=[(r'\(P(E)=0.4\); \(0.6=0.4+P(F)-0.4P(F)\)', 1), (r'\(P(F)=\tfrac13\)', 1), (r"\(P(E'\cup F')=1-P(E\cap F)=1-\tfrac{0.4}{3}=\tfrac{13}{15}\)", 1)],
  model=r"\(P(E)=0.4\). Independence: \(0.6=0.4+0.6P(F)\), so \(P(F)=\tfrac13\). Then \(P(E'\cup F')=1-P(E)P(F)=1-\tfrac{2}{15}=\tfrac{13}{15}\).")

# Section D
q('32a', 304, 'linear-system', 5, r'For \(A=\begin{bmatrix}1&-2&0\\2&-1&-1\\0&-2&1\end{bmatrix}\), find \(A^{-1}\) and use it to solve \(x-2y=10,\ 2x-y-z=8,\ -2y+z=7\).',
  scheme=[(r'\(|A|=1\)', 1), (r'\(\operatorname{adj}A=\begin{bmatrix}-3&2&2\\-2&1&1\\-4&2&3\end{bmatrix}\), so \(A^{-1}=\operatorname{adj}A\)', 2), (r'\(X=A^{-1}B\) with \(B=[10,8,7]^T\)', 1), (r'\(x=0,\ y=-5,\ z=-3\)', 1)],
  model=r'\(|A|=1\), \(A^{-1}=\begin{bmatrix}-3&2&2\\-2&1&1\\-4&2&3\end{bmatrix}\). The system is \(AX=B\) with \(B=\begin{bmatrix}10\\8\\7\end{bmatrix}\), so \(X=A^{-1}B\): \(x=0,\ y=-5,\ z=-3\).')
q('32b', 304, 'inverse', 5, r'Given \(A=\begin{bmatrix}-1&a&2\\1&2&x\\3&1&1\end{bmatrix}\) and \(A^{-1}=\begin{bmatrix}1&-1&1\\-8&7&-5\\b&y&3\end{bmatrix}\), find \((a+x)-(b+y)\).',
  scheme=[(r'Use \(AA^{-1}=I\) (or \(A^{-1}A=I\)) entry by entry', 1), (r'Get \(a=1\) and \(x=3\)', 2), (r'Get \(b=5\) and \(y=-4\)', 1), (r'\((a+x)-(b+y)=4-1=3\)', 1)],
  model=r'Comparing entries of \(A^{-1}A=I\) and \(AA^{-1}=I\) gives \(a=1,\ x=3,\ b=5,\ y=-4\). Hence \((a+x)-(b+y)=4-1=3\).')
q('33a', 307, 'definite', 5, r'Evaluate \(\displaystyle\int_0^{\pi/4}\frac{\sin x+\cos x}{9+16\sin2x}\,dx\).',
  scheme=[(r'Put \(\sin x-\cos x=t\); \(\sin2x=1-t^2\); limits \(-1\) to \(0\)', 2), (r'\(\int_{-1}^0\dfrac{dt}{25-16t^2}=\dfrac1{40}\left[\log\left|\dfrac{5+4t}{5-4t}\right|\right]_{-1}^0\)', 2), (r'\(=\dfrac1{20}\log3\)', 1)],
  model=r'With \(t=\sin x-\cos x\): \(dt=(\cos x+\sin x)dx\), \(9+16\sin2x=25-16t^2\). So the integral is \(\int_{-1}^0\dfrac{dt}{25-16t^2}=\dfrac1{40}\left(0-\log\tfrac19\right)=\dfrac{\log 3}{20}\).')
q('33b', 307, 'parts', 5, r'Evaluate \(\displaystyle\int_0^{\pi/2}\sin2x\,\tan^{-1}(\sin x)\,dx\).',
  scheme=[(r'Put \(\sin x=t\): \(2\int_0^1 t\tan^{-1}t\,dt\)', 1), (r'By parts: \(\left[t^2\tan^{-1}t\right]_0^1-\int_0^1\dfrac{t^2}{1+t^2}dt\)', 2), (r'\(=\dfrac\pi4-\left(1-\dfrac\pi4\right)=\dfrac\pi2-1\)', 2)],
  model=r'\(\sin2x\,dx=2\sin x\cos x\,dx=2t\,dt\). So \(I=2\int_0^1t\tan^{-1}t\,dt=\left[t^2\tan^{-1}t\right]_0^1-\int_0^1\left(1-\dfrac{1}{1+t^2}\right)dt=\dfrac\pi4-1+\dfrac\pi4=\dfrac\pi2-1\).')
q(34, 308, 'area-curve', 5, r'Using integration, find the area of the part of the ellipse \(\dfrac{x^2}{16}+\dfrac{y^2}{4}=1\) that lies between the lines \(x=-2\) and \(x=2\).',
  scheme=[('Correct figure', 1), (r'Area \(=4\int_0^2\tfrac12\sqrt{16-x^2}\,dx=2\int_0^2\sqrt{16-x^2}\,dx\)', 1), (r'\(=2\left[\tfrac x2\sqrt{16-x^2}+8\sin^{-1}\tfrac x4\right]_0^2\)', 2), (r'\(=4\sqrt3+\dfrac{8\pi}{3}\cdot 2=8\sqrt3+\dfrac{16\pi}3\) square units', 1)],
  model=r'\(y=\tfrac12\sqrt{16-x^2}\). By symmetry the area is \(4\int_0^2\tfrac12\sqrt{16-x^2}\,dx=2\left[\tfrac x2\sqrt{16-x^2}+8\sin^{-1}\tfrac x4\right]_0^2=2\left(2\sqrt3+\tfrac{4\pi}{3}\right)=8\sqrt3+\dfrac{16\pi}{3}\) square units.')
q(35, 311, 'line', 5, r'The reflection of a point \(P(x,y,z)\) in the line \(\dfrac x1=\dfrac{y-1}2=\dfrac{z-2}3\) is \(P\'(1,0,7)\). Find \(P\).'.replace("\\'", "'"),
  scheme=[(r'General point of the line \(Q(\lambda,2\lambda+1,3\lambda+2)\)', 1), (r'\(\vec{P\'Q}\cdot(1,2,3)=0\Rightarrow 14\lambda=14,\ \lambda=1\)'.replace("\\'", "'"), 2), (r'Foot \(Q(1,3,5)\) is the midpoint of \(PP\'\)'.replace("\\'", "'"), 1), (r'\(P=(1,6,3)\)', 1)],
  model=r"Let \(Q(\lambda,2\lambda+1,3\lambda+2)\) be the foot of the perpendicular from \(P'\). \((\lambda-1)+2(2\lambda+1)+3(3\lambda-5)=0\) gives \(\lambda=1\), so \(Q=(1,3,5)\). \(Q\) is the midpoint of \(PP'\): \(P=2Q-P'=(1,6,3)\).")

# Section E
q(36, 306, 'rate', 4, r'<b>Speed camera.</b> A camera sits on top of a pole 5 m high. A car drives straight away from the foot of the pole at 20 m/s. When the car is \(x\) m from the foot of the pole, the angle of elevation of the camera seen from the car is \(\theta\).<br>(i) Write \(\theta\) in terms of the height of the pole and \(x\). [1]<br>(ii) Find \(\dfrac{d\theta}{dx}\). [1]<br>(iii)(a) Find the rate at which \(\theta\) changes with time when the car is 50 m from the pole. [2]<br>OR (iii)(b) For another car 50 m from the pole, \(\theta\) is changing at \(\dfrac{3}{101}\) rad/s. Find that car\'s speed. [2]'.replace("\\'", "'"),
  scheme=[(r'(i) \(\theta=\tan^{-1}\dfrac5x\)', 1), (r'(ii) \(\dfrac{d\theta}{dx}=-\dfrac{5}{x^2+25}\)', 1), (r'(iii)(a) \(\dfrac{d\theta}{dt}=-\dfrac{5}{2525}\cdot20=-\dfrac{4}{101}\) rad/s (decreasing at \(\tfrac4{101}\) rad/s); or (iii)(b) \(\dfrac{5}{2525}v=\dfrac3{101}\Rightarrow v=15\) m/s', 2)],
  model=r'(i) \(\tan\theta=\dfrac5x\), so \(\theta=\tan^{-1}\dfrac5x\). (ii) \(\dfrac{d\theta}{dx}=\dfrac{1}{1+25/x^2}\cdot\left(-\dfrac5{x^2}\right)=-\dfrac5{x^2+25}\). (iii)(a) \(\dfrac{d\theta}{dt}=\dfrac{d\theta}{dx}\cdot\dfrac{dx}{dt}=-\dfrac{5}{2525}\times20=-\dfrac4{101}\) rad/s. (iii)(b) \(\dfrac{5}{2525}\,v=\dfrac3{101}\) gives \(v=15\) m/s.')
q(37, 313, 'bayes', 4, r'<b>Turbulence and late flights.</b> A plane meets severe, moderate or light turbulence, each equally likely. It reaches late with probability 55%, 37% and 17% in these three cases.<br>(i) Find the probability that a plane reaches late. [2]<br>(ii) A plane reached late. Find the probability that it met moderate turbulence. [2]',
  scheme=[(r'(i) \(P(L)=\tfrac13(0.55+0.37+0.17)=\tfrac{109}{300}\)', 2), (r'(ii) \(P(M|L)=\dfrac{\tfrac13\cdot0.37}{\tfrac{109}{300}}=\dfrac{37}{109}\)', 2)],
  model=r'(i) Total probability: \(P(L)=\tfrac13(0.55)+\tfrac13(0.37)+\tfrac13(0.17)=\tfrac{1.09}{3}=\tfrac{109}{300}\). (ii) Bayes: \(P(M|L)=\dfrac{0.37/3}{1.09/3}=\dfrac{37}{109}\).')
q(38, 302, 'domain-range', 4, r'<b>Inverse sine.</b> Sine is neither one-one nor onto on \(\mathbb{R}\). If we restrict it to a set \(A\) so that \(\sin:A\to[-1,1]\) is a bijection, \(\sin^{-1}:[-1,1]\to A\) exists.<br>(i) Give one interval \(A\) that works, other than the principal value branch. [1]<br>(ii) Using the principal branch, find \(\sin^{-1}\!\left(-\tfrac12\right)-\sin^{-1}(1)\). [1]<br>(iii)(a) Sketch \(y=\sin^{-1}x\) on \([-1,1]\) for the principal branch. [2]<br>OR (iii)(b) Find the domain and range of \(f(x)=2\sin^{-1}(1-x)\). [2]',
  scheme=[(r'(i) For example \(\left[\tfrac\pi2,\tfrac{3\pi}2\right]\) (any interval of length \(\pi\) between consecutive odd multiples of \(\tfrac\pi2\))', 1), (r'(ii) \(-\tfrac\pi6-\tfrac\pi2=-\tfrac{2\pi}3\)', 1), (r'(iii)(a) Increasing curve from \(\left(-1,-\tfrac\pi2\right)\) through \((0,0)\) to \(\left(1,\tfrac\pi2\right)\); or (iii)(b) \(-1\le1-x\le1\Rightarrow\) domain \([0,2]\), range \([-\pi,\pi]\)', 2)],
  model=r'(i) \(\left[\tfrac\pi2,\tfrac{3\pi}2\right]\) (or \(\left[-\tfrac{3\pi}2,-\tfrac\pi2\right]\)). (ii) \(-\tfrac\pi6-\tfrac\pi2=-\tfrac{2\pi}{3}\). (iii)(a) The graph rises from \(\left(-1,-\tfrac\pi2\right)\) through the origin to \(\left(1,\tfrac\pi2\right)\). (iii)(b) Need \(-1\le1-x\le1\), so the domain is \([0,2]\); \(\sin^{-1}\) takes values in \(\left[-\tfrac\pi2,\tfrac\pi2\right]\), so the range of \(f\) is \([-\pi,\pi]\).')

P.save()
