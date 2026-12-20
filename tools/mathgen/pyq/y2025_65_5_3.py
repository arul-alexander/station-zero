from lib import Paper
P = Paper(2025, '65/5/3')
q, same = P.q, P.same
# Set 3 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

same(R('Q7'), 'Q1')
same(R('Q6'), 'Q2')
q(3, 304, 'properties', 1, r'\(A=kB\), where \(A\) and \(B\) are square matrices of order \(n\) and \(k\) is a scalar. Then',
  [r'\(|A|=k|B|\)', r'\(|A|=k^n|B|\)', r'\(|A|=k+|B|\)', r'\(|A|=|B|^k\)'], 'B',
  model=r'Each of the \(n\) rows of \(B\) is multiplied by \(k\), so the determinant is multiplied by \(k^n\).')
same(R('Q5'), 'Q4')
same(R('Q4'), 'Q5')
same(R('Q2'), 'Q6')
same(R('Q1'), 'Q7')
q(8, 303, 'transpose', 1, r'\(A\) and \(B\) are matrices of suitable orders. Which statement is <b>not</b> correct?',
  [r"\((A')'=A\)", r"\((kA)'=kA'\) for a scalar \(k\)", r"\((A'+B')'=A+B\)", r"\((AB)'=A'B'\)"], 'D',
  model=r"The transpose of a product reverses the order: \((AB)'=B'A'\).")
same(R('Q13'), 'Q9')
same(R('Q9'), 'Q10')
same(P.ref('65/4/1', 'Q14'), 'Q11')
q(12, 307, 'definite', 1, r'\(\displaystyle\int_0^1\frac{2x}{5x^2+1}\,dx=\)',
  [r'\(\dfrac15\log6\)', r'\(\dfrac15\log5\)', r'\(\dfrac12\log6\)', r'\(\dfrac12\log5\)'], 'A',
  model=r'\(\dfrac15\left[\log(5x^2+1)\right]_0^1=\dfrac15\log6\).')
same(R('Q10'), 'Q13')
q(14, 309, 'linear', 1, r'The integrating factor of \(\dfrac{dx}{dy}=\dfrac{-(1+\sin x)}{x+y\cos x}\) is',
  [r'\(\log\cos x\)', r'\(1+\sin x\)', r'\(e^{1+\sin x}\)', r'\(e^{\log\cos x}\)'], 'B',
  model=r'Invert: \(\dfrac{dy}{dx}+\dfrac{\cos x}{1+\sin x}y=-\dfrac x{1+\sin x}\). IF \(=e^{\log(1+\sin x)}=1+\sin x\).')
same(R('Q16'), 'Q15')
same(R('Q15'), 'Q16')
same(R('Q18'), 'Q17')
same(R('Q17'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
q(21, 302, 'domain-range', 2, r'Find the domain of \(\sin^{-1}(x^2-3)\).',
  scheme=[(r'\(-1\le x^2-3\le1\Rightarrow2\le x^2\le4\)', 1), (r'\(x\in[-2,-\sqrt2]\cup[\sqrt2,2]\)', 1)],
  model=r'The argument of \(\sin^{-1}\) must lie in \([-1,1]\), so \(\sqrt2\le|x|\le2\).')
q(22, 306, 'rate', 2, r'A hollow metal sphere keeps a constant volume. Its inner radius increases at 2 cm/s. Find the rate of increase of the outer radius when the inner and outer radii are 2 cm and 4 cm.',
  scheme=[(r'\(V=\dfrac43\pi(R^3-r^3)\) constant \(\Rightarrow R^2\dfrac{dR}{dt}=r^2\dfrac{dr}{dt}\)', 1), (r'\(16\dfrac{dR}{dt}=4\cdot2\Rightarrow\dfrac{dR}{dt}=\dfrac12\) cm/s', 1)],
  model=r'Differentiating the constant volume gives \(R^2\dfrac{dR}{dt}=r^2\dfrac{dr}{dt}\); with \(r=2\), \(R=4\) the outer radius grows at 0.5 cm/s.')
same(R('Q25'), 'Q23')
same(R('Q23 (a)'), 'Q24 (a)')
same(R('Q23 (b) (OR)'), 'Q24 (b) (OR)')
same(R('Q24 (a)'), 'Q25 (a)')
same(R('Q24 (b) (OR)'), 'Q25 (b) (OR)')
q(26, 306, 'increasing', 3, r'Find the interval(s) in which \(f(x)=\sin3x-\cos3x\), \(0<x<\dfrac\pi2\), is strictly increasing.',
  scheme=[(r"\(f^{\prime}(x)=3\cos3x+3\sin3x=3\sqrt2\sin\left(3x+\dfrac\pi4\right)\)", 1), (r"For \(0<x<\dfrac\pi2\): \(3x+\dfrac\pi4\in\left(\dfrac\pi4,\dfrac{7\pi}4\right)\); \(f^{\prime}>0\iff3x+\dfrac\pi4<\pi\iff x<\dfrac\pi4\)", 1.5), (r"Strictly increasing on \(\left(0,\dfrac\pi4\right)\)", 0.5)],
  model=r"Write \(f^{\prime}\) as one sine: it is positive exactly while \(3x+\dfrac\pi4<\pi\), i.e. on \(\left(0,\dfrac\pi4\right)\); \(f\) decreases on \(\left(\dfrac\pi4,\dfrac\pi2\right)\).")
same(R('Q30 (a)'), 'Q27 (a)')
same(R('Q30 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 309, 'homogeneous', 3, r'Solve \(x\cos\left(\dfrac yx\right)\dfrac{dy}{dx}=y\cos\left(\dfrac yx\right)+x\).',
  scheme=[(r'Put \(y=vx\): \(x\cos v\left(v+x\dfrac{dv}{dx}\right)=vx\cos v+x\)', 1), (r'\(\cos v\,dv=\dfrac{dx}x\)', 1), (r'\(\sin v=\log|x|+C\), i.e. \(\sin\left(\dfrac yx\right)=\log|x|+C\)', 1)],
  model=r'The equation is homogeneous. With \(y=vx\) the \(v\cos v\) terms cancel, leaving \(\cos v\,dv=\dfrac{dx}x\).')
same(R('Q31 (a)'), 'Q29 (a)')
same(R('Q31 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q27 (a)'), 'Q30 (a)')
same(R('Q27 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q29'), 'Q31')
q(32, 308, 'area-curve', 5, r'Sketch the region bounded by \(y=1+|x+1|\), \(x=-2\), \(x=2\) and \(y=0\), and find its area using integration.',
  scheme=[(r'Sketch: \(y=-x\) for \(x\le-1\), \(y=x+2\) for \(x\ge-1\)', 1), (r'Area \(=\displaystyle\int_{-2}^{-1}(-x)\,dx+\int_{-1}^{2}(x+2)\,dx\)', 2), (r'\(=\dfrac32+\dfrac{15}2=9\) square units', 2)],
  model=r'Split at the corner \(x=-1\): the two pieces give \(\dfrac32\) and \(\dfrac{15}2\), total 9.')
q(33, 304, 'linear-system', 5, r"Three runners have speeds adding up to 6 km/h. Twice the third runner’s speed plus the first runner’s speed is 7 km/h. Three times the first runner’s speed plus the other two speeds is 12 km/h. Using the matrix method, find each speed.",
  scheme=[(r'\(x+y+z=6\), \(x+2z=7\), \(3x+y+z=12\)', 1), (r'\(|A|\ne0\); \(A^{-1}\) found', 2), (r'\(x=3\), \(y=1\), \(z=2\) km/h', 2)],
  model=r'With \(A=\begin{bmatrix}1&1&1\\1&0&2\\3&1&1\end{bmatrix}\), \(X=A^{-1}\begin{bmatrix}6\\7\\12\end{bmatrix}\) gives speeds 3, 1 and 2 km/h.')
same(R('Q34 (a)'), 'Q34 (a)')
same(R('Q34 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q35 (a)'), 'Q35 (a)')
same(R('Q35 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
