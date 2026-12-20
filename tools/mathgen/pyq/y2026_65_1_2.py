from lib import Paper
P = Paper(2026, '65/1/2')
q, same = P.q, P.same
# Set 2 of series 1: repeated questions point at the set-1 item; only changed questions are written below.

q(5, 309, 'order-degree', 1, r'Give the order and the degree of \(\dfrac{d}{dx}(\sin y)=y^2\).',
  ['1, 1', '2, 1', '2, 2', '1, 2'], 'A',
  model=r'\(\dfrac{d}{dx}(\sin y)=\cos y\,\dfrac{dy}{dx}\), so the equation is \(\cos y\,\dfrac{dy}{dx}=y^2\): highest derivative is the first, appearing to power 1.')
q(9, 311, 'line', 1, r'Find the length of the perpendicular from \((1,2,3)\) to the line \(\dfrac x0=\dfrac y1=\dfrac z0\).',
  ['2', '6', r'\(\sqrt{10}\)', r'\(\sqrt{14}\)'], 'C',
  model=r'The line is the \(y\)-axis. The foot of the perpendicular is \((0,2,0)\), so the length is \(\sqrt{1^2+3^2}=\sqrt{10}\).')
q(12, 302, 'domain-range', 1, r'If \(\tan^{-1}x=3y\), then',
  [r'\(-\dfrac\pi2<y<\dfrac\pi2\)', r'\(-\dfrac{3\pi}2<y<\dfrac{3\pi}2\)', r'\(-\dfrac\pi6<y<\dfrac\pi6\)', r'\(-\dfrac\pi6\le y\le\dfrac\pi6\)'], 'C',
  model=r'The principal value of \(\tan^{-1}x\) lies in the open interval \(\left(-\dfrac\pi2,\dfrac\pi2\right)\), so \(-\dfrac\pi2<3y<\dfrac\pi2\).')
q(13, 303, 'operations', 1, r'Which of these can <b>not</b> be the order of a column matrix?',
  [r'\(1\times2\)', r'\(2\times1\)', r'\(1\times1\)', r'\(m\times1,\ m\in\mathbb N\)'], 'A',
  model=r'A column matrix has exactly one column, so its order is \(m\times1\). \(1\times2\) has two columns.')
q(17, 303, 'transpose', 1, r'\(A\) and \(B\) are symmetric matrices of the same order. Which of these is skew-symmetric?',
  [r'\(A^2+B^2\)', r'\(A^2-B^2\)', r'\(AB+BA\)', r'\(AB-BA\)'], 'D',
  model=r"\((AB-BA)'=B'A'-A'B'=BA-AB=-(AB-BA)\). The other three are symmetric.")
q(18, 306, 'absolute-extrema', 1, r'Find the absolute maximum value of \(f(x)=x^2+1\) on \([-5,2]\).',
  ['26', '1', '5', '2'], 'A',
  model=r'\(f\) is smallest at \(x=0\) and grows with \(|x|\). The farthest point from 0 in \([-5,2]\) is \(-5\): \(f(-5)=26\).')

q(21, 310, 'basics', 2, r'\(\vec a\) has magnitude 14 and points along \(2\hat i+3\hat j-6\hat k\) (direction ratios \(\langle2,3,-6\rangle\)). Find the projection of \(\vec a\) on \(\hat i\).',
  scheme=[(r'\(|2\hat i+3\hat j-6\hat k|=7\), so \(\vec a=\dfrac{14}7(2\hat i+3\hat j-6\hat k)=4\hat i+6\hat j-12\hat k\)', 1), (r'Projection on \(\hat i\) \(=\vec a\cdot\hat i=4\)', 1)],
  model=r'\(\vec a=14\cdot\dfrac{2\hat i+3\hat j-6\hat k}{7}=4\hat i+6\hat j-12\hat k\). The projection on the unit vector \(\hat i\) is \(\vec a\cdot\hat i=4\).')
q('25a', 302, 'properties', 2, r'Simplify \(\cot^{-1}\sqrt{\dfrac{1+\cos2x}{1-\cos2x}}\) for \(x\in\left(0,\dfrac\pi2\right)\).',
  scheme=[(r'\(\dfrac{1+\cos2x}{1-\cos2x}=\dfrac{2\cos^2x}{2\sin^2x}=\cot^2x\); on \(\left(0,\tfrac\pi2\right)\) the root is \(\cot x\)', 1), (r'\(\cot^{-1}(\cot x)=x\)', 1)],
  model=r'The fraction is \(\cot^2x\) and \(\cot x>0\) here, so the expression is \(\cot^{-1}(\cot x)=x\), since \(x\) lies in \((0,\pi)\).')
q('25b', 302, 'principal-value', 2, r'Find \(\sin\left(\tan^{-1}(-\sqrt3)-\sec^{-1}2\right)\).',
  scheme=[(r'\(\tan^{-1}(-\sqrt3)=-\dfrac\pi3\), \(\sec^{-1}2=\dfrac\pi3\)', 1), (r'\(\sin\left(-\dfrac{2\pi}3\right)=-\dfrac{\sqrt3}2\)', 1)],
  model=r'Principal values: \(-\dfrac\pi3\) and \(\dfrac\pi3\). Their difference is \(-\dfrac{2\pi}3\), and \(\sin\left(-\dfrac{2\pi}3\right)=-\dfrac{\sqrt3}2\).')

q('27a', 309, 'homogeneous', 3, r'Solve \(y^2\,dx+(x^2-xy+y^2)\,dy=0\) (general solution).',
  scheme=[(r'\(\dfrac{dx}{dy}=-\dfrac{x^2-xy+y^2}{y^2}\), homogeneous; put \(x=vy\)', 1), (r'\(y\dfrac{dv}{dy}=-(1+v^2)\), so \(\displaystyle\int\frac{dv}{1+v^2}=-\int\frac{dy}y\)', 1), (r'\(\tan^{-1}\dfrac xy+\log|y|=C\)', 1)],
  model=r'With \(x=vy\): \(v+y\dfrac{dv}{dy}=-(v^2-v+1)\), so \(y\dfrac{dv}{dy}=-(1+v^2)\). Separating, \(\tan^{-1}v=-\log|y|+C\), i.e. \(\tan^{-1}\dfrac xy+\log|y|=C\).')
q('27b', 309, 'separable', 3, r'Solve \(\dfrac{dy}{dx}=y\tan x\), given \(y=2\) when \(x=0\).',
  scheme=[(r'\(\displaystyle\int\frac{dy}y=\int\tan x\,dx\)', 1), (r'\(\log|y|=\log|\sec x|+C\), i.e. \(y=k\sec x\)', 1), (r'\(y(0)=2\Rightarrow k=2\): \(y=2\sec x\)', 1)],
  model=r'Separating the variables gives \(\log|y|=\log|\sec x|+C\), so \(y=k\sec x\). At \(x=0\), \(y=k=2\). The solution is \(y=2\sec x\).')
q(30, 307, 'parts', 3, r'Evaluate \(\displaystyle\int_0^1x\sin^{-1}x\,dx\).',
  scheme=[(r'By parts: \(\left[\dfrac{x^2}2\sin^{-1}x\right]_0^1-\dfrac12\displaystyle\int_0^1\frac{x^2}{\sqrt{1-x^2}}\,dx\)', 1), (r'\(\displaystyle\int_0^1\frac{x^2}{\sqrt{1-x^2}}\,dx=\frac\pi4\) (put \(x=\sin\theta\))', 1), (r'\(\dfrac\pi4-\dfrac\pi8=\dfrac\pi8\)', 1)],
  model=r'First term \(=\dfrac\pi4\). With \(x=\sin\theta\), \(\displaystyle\int_0^{\pi/2}\sin^2\theta\,d\theta=\frac\pi4\), so the answer is \(\dfrac\pi4-\dfrac12\cdot\dfrac\pi4=\dfrac\pi8\).')

q(32, 305, 'second-derivative', 5, r'\(x=3\sin t-\sin3t\) and \(y=3\cos t-\cos3t\). Find \(\dfrac{dy}{dx}\) and prove that \(\dfrac{d^2y}{dx^2}=-\dfrac{\operatorname{cosec}^32t\,\operatorname{cosec}t}{3}\).',
  scheme=[(r'\(\dfrac{dx}{dt}=3(\cos t-\cos3t)=6\sin2t\sin t\), \(\dfrac{dy}{dt}=3(\sin3t-\sin t)=6\cos2t\sin t\)', 2), (r'\(\dfrac{dy}{dx}=\cot2t\)', 1), (r'\(\dfrac{d^2y}{dx^2}=\dfrac{-2\operatorname{cosec}^22t}{6\sin2t\sin t}=-\dfrac{\operatorname{cosec}^32t\operatorname{cosec}t}3\)', 2)],
  model=r'Sum-to-product: \(\cos t-\cos3t=2\sin2t\sin t\) and \(\sin3t-\sin t=2\cos2t\sin t\), so \(\dfrac{dy}{dx}=\cot2t\). Then \(\dfrac{d^2y}{dx^2}=\dfrac{d}{dt}(\cot2t)\div\dfrac{dx}{dt}=\dfrac{-2\operatorname{cosec}^22t}{6\sin2t\sin t}\).')
q(33, 311, 'line', 5, r'Show that the line through \(A(0,-1,-1)\) and \(B(4,5,1)\) meets the line through \(C(3,9,4)\) and \(D(-4,4,4)\). Then find the line through their point of intersection and the origin.',
  scheme=[(r'\(AB\): \((2\lambda,\,-1+3\lambda,\,-1+\lambda)\); \(CD\): \((3-7\mu,\,9-5\mu,\,4)\)', 2), (r'\(z\): \(\lambda=5\); then \(x\): \(\mu=-1\), and \(y\) checks (14 = 14)', 1), (r'Point of intersection \((10,14,4)\)', 1), (r'Line through the origin: \(\vec r=\mu(5\hat i+7\hat j+2\hat k)\), i.e. \(\dfrac x5=\dfrac y7=\dfrac z2\)', 1)],
  model=r'\(\vec{AB}=(4,6,2)\parallel(2,3,1)\) and \(\vec{CD}=(-7,-5,0)\). Equating \(z\): \(-1+\lambda=4\), \(\lambda=5\), point \((10,14,4)\). From \(x\): \(3-7\mu=10\), \(\mu=-1\), giving \(y=14\), consistent. So the lines meet at \((10,14,4)\); the required line is \(\dfrac x5=\dfrac y7=\dfrac z2\).')
same('MA07-Y2026-Q08', 'Q1')
same('MA07-Y2026-Q09', 'Q2')
same('MA08-Y2026-Q10', 'Q3')
same('MA09-Y2026-Q11', 'Q4')
same('MA10-Y2026-Q13', 'Q6')
same('MA10-Y2026-Q14', 'Q7')
same('MA10-Y2026-Q15', 'Q8')
same('MA12-Y2026-Q17', 'Q10')
same('MA12-Y2026-Q18', 'Q11')
same('MA03-Y2026-Q03', 'Q14')
same('MA04-Y2026-Q04', 'Q15')
same('MA04-Y2026-Q05', 'Q16')
same('MA11-Y2026-Q20', 'Q19')
same('MA13-Y2026-Q19', 'Q20')
same('MA10-Y2026-Q24', 'Q22')
same('MA02-Y2026-Q25a', 'Q23 (a)')
same('MA02-Y2026-Q25b', 'Q23 (b) (OR)')
same('MA05-Y2026-Q21a', 'Q24 (a)')
same('MA05-Y2026-Q21b', 'Q24 (b) (OR)')
same('MA07-Y2026-Q28', 'Q26')
same('MA12-Y2026-Q30', 'Q28')
same('MA13-Y2026-Q31a', 'Q29 (a)')
same('MA13-Y2026-Q31b', 'Q29 (b) (OR)')
same('MA07-Y2026-Q27a', 'Q31 (a)')
same('MA07-Y2026-Q27b', 'Q31 (b) (OR)')
same('MA01-Y2026-Q32a', 'Q34 (a)')
same('MA01-Y2026-Q32b', 'Q34 (b) (OR)')
same('MA04-Y2026-Q33a', 'Q35 (a)')
same('MA04-Y2026-Q33b', 'Q35 (b) (OR)')
same('MA13-Y2026-Q37', 'Q36')
same('MA08-Y2026-Q38', 'Q37')
same('MA06-Y2026-Q36', 'Q38')
P.save()
