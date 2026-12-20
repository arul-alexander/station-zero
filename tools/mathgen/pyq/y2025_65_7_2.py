from lib import Paper
P = Paper(2025, '65/7/2')
q, same = P.q, P.same
# Set 2 of series 7: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/7/1', pq)

q(1, 302, 'domain-range', 1, r'A graph rises steadily from \(\left(-1,-\dfrac\pi2\right)\) through the origin to \(\left(1,\dfrac\pi2\right)\) and exists only for \(-1\le x\le1\). It shows',
  [r'\(y=\tan^{-1}x\)', r'\(y=\cos^{-1}x\)', r'\(y=\sec^{-1}x\)', r'\(y=\sin^{-1}x\)'], 'D',
  model=r'Domain \([-1,1]\), range \(\left[-\dfrac\pi2,\dfrac\pi2\right]\), increasing and through the origin: the principal branch of \(\sin^{-1}x\).')
same(R('Q7'), 'Q2')
same(R('Q6'), 'Q3')
same(R('Q5'), 'Q4')
same(R('Q4'), 'Q5')
same(R('Q3'), 'Q6')
same(R('Q2'), 'Q7')
same(P.ref('65/5/1', 'Q5'), 'Q8')
same(R('Q11'), 'Q9')
q(10, 301, 'relation-types', 1, r'On \(\mathbb R\), \(aRb\) if and only if \(|a-b|>0\). Then \(R\) is',
  ['reflexive', 'symmetric', 'transitive', 'symmetric and transitive'], 'B',
  model=r'\(|a-a|=0\), so not reflexive. \(|a-b|=|b-a|\), so symmetric. \(1R2\) and \(2R1\) but not \(1R1\), so not transitive.')
same(R('Q9'), 'Q11')
same(R('Q13'), 'Q12')
same(R('Q12'), 'Q13')
q(14, 307, 'substitution', 1, r'\(\displaystyle\int\frac{a^x}{\sqrt{1-a^{2x}}}\,dx=\)',
  [r'\(\dfrac{\sin^{-1}(a^x)}{\log_ea}+C\)', r'\(\log_e(1-a^{2x})+C\)', r'\(\dfrac{\cos^{-1}(a^x)}{\log_ea}+C\)', r'\(\dfrac{\sin^{-1}(a^x)}{a^x}+C\)'], 'A',
  model=r'Put \(t=a^x\), \(dt=a^x\log a\,dx\): \(\dfrac1{\log a}\displaystyle\int\frac{dt}{\sqrt{1-t^2}}=\frac{\sin^{-1}(a^x)}{\log a}+C\).')
same(R('Q18'), 'Q15')
same(R('Q15'), 'Q16')
q(17, 313, 'conditional', 1, r'\(P(A)=\dfrac15\), \(P(B)=\dfrac35\) and \(P(A|B)=\dfrac25\). Then \(P(A^{\prime}\cap B^{\prime})=\)',
  [r'\(\dfrac{11}{25}\)', r'\(\dfrac{19}{25}\)', r'\(\dfrac8{25}\)', r'\(\dfrac6{25}\)'], 'A',
  model=r'\(P(A\cap B)=\dfrac25\cdot\dfrac35=\dfrac6{25}\), \(P(A\cup B)=\dfrac5{25}+\dfrac{15}{25}-\dfrac6{25}=\dfrac{14}{25}\), so \(P(A^{\prime}\cap B^{\prime})=\dfrac{11}{25}\).')
same(R('Q16'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
same(R('Q25 (a)'), 'Q21 (a)')
same(R('Q25 (b) (OR)'), 'Q21 (b) (OR)')
q(22, 304, 'linear-system', 2, r'Find the matrix \(A\) if \(\begin{bmatrix}3&-1\\0&1\\2&-3\end{bmatrix}A=\begin{bmatrix}2\\-5\\-17\end{bmatrix}\).',
  scheme=[(r'\(A\) must be \(2\times1\), say \(\begin{bmatrix}x\\y\end{bmatrix}\): \(3x-y=2\), \(y=-5\), \(2x-3y=-17\)', 1), (r'\(y=-5\Rightarrow x=-1\), but then \(2x-3y=13\ne-17\): no such \(A\) exists', 1)],
  model=r'The first two equations force \(x=-1\), \(y=-5\), which fail the third. The system is inconsistent, so the matrix \(A\) does not exist (this is also the board answer).')
same(R('Q21'), 'Q23')
q(24, 312, 'corner-point', 2, r'For an LPP with objective \(Z=14x-10y\) and constraints \(x+y\le8\), \(3x-2y\ge-6\), \(x,y\ge0\), shade the feasible region and mark its corner points.',
  scheme=[(r'Region below \(x+y=8\) and below \(3x-2y=-6\) in the first quadrant, shaded', 1), (r'Corner points \((0,0)\), \((8,0)\), \((2,6)\), \((0,3)\)', 1)],
  model=r'\(3x-2y=-6\) meets the \(y\)-axis at \((0,3)\) and \(x+y=8\) at \((2,6)\). The bounded region has corners \((0,0)\), \((8,0)\), \((2,6)\), \((0,3)\).')
same(R('Q23 (a)'), 'Q25 (a)')
same(R('Q23 (b) (OR)'), 'Q25 (b) (OR)')
same(R('Q27 (a)'), 'Q26 (a)')
same(R('Q27 (b) (OR)'), 'Q26 (b) (OR)')
same(R('Q26 (a)'), 'Q27 (a)')
same(R('Q26 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 305, 'inverse-trig-derivative', 3, r'Show that the derivative of \(\tan^{-1}(\sec x+\tan x)\), \(-\dfrac\pi2<x<\dfrac\pi2\), with respect to \(x\) is \(\dfrac12\).',
  scheme=[(r'\(\sec x+\tan x=\dfrac{1+\sin x}{\cos x}=\dfrac{\left(\cos\frac x2+\sin\frac x2\right)^2}{\cos^2\frac x2-\sin^2\frac x2}=\dfrac{1+\tan\frac x2}{1-\tan\frac x2}\)', 1.5), (r'\(=\tan\left(\dfrac\pi4+\dfrac x2\right)\), with \(\dfrac\pi4+\dfrac x2\in\left(0,\dfrac\pi2\right)\)', 1), (r'So \(y=\dfrac\pi4+\dfrac x2\) and \(\dfrac{dy}{dx}=\dfrac12\)', 0.5)],
  model=r'Simplify first: \(\tan^{-1}(\sec x+\tan x)=\dfrac\pi4+\dfrac x2\) on this interval, whose derivative is \(\dfrac12\).')
q(29, 306, 'maxima-minima', 3, r'A rectangle has perimeter 12 cm. It is rotated about its shorter side to sweep out a cylinder. Find the dimensions that give the maximum volume.',
  scheme=[(r'Sides \(x\) (axis) and \(y\): \(x+y=6\); \(V=\pi y^2x=\pi y^2(6-y)\)', 1), (r'\(\dfrac{dV}{dy}=\pi(12y-3y^2)=0\Rightarrow y=4\); \(\dfrac{d^2V}{dy^2}=\pi(12-6y)<0\) at \(y=4\)', 1.5), (r'Dimensions \(4\) cm by \(2\) cm (the 2 cm side is the axis)', 0.5)],
  model=r'The swept solid is a cylinder of radius \(y\) and height \(x=6-y\). The volume \(\pi y^2(6-y)\) is greatest at \(y=4\), so the rectangle is 4 cm by 2 cm, rotated about the 2 cm side.')
same(R('Q31 (a)'), 'Q30 (a)')
same(R('Q31 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q30'), 'Q31')
q('32a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{x}{(x-1)(x^2+4)}\,dx\).',
  scheme=[(r'\(\dfrac x{(x-1)(x^2+4)}=\dfrac A{x-1}+\dfrac{Bx+C}{x^2+4}\)', 1), (r'\(A=\dfrac15\), \(B=-\dfrac15\), \(C=\dfrac45\)', 2), (r'\(=\dfrac15\log|x-1|-\dfrac1{10}\log(x^2+4)+\dfrac25\tan^{-1}\dfrac x2+C\)', 2)],
  model=r'Partial fractions, then a log term and an inverse tangent from the quadratic part.')
q('32b', 307, 'properties', 5, r'Evaluate \(\displaystyle\int_0^\pi\frac{x\sin x}{1+\cos^2x}\,dx\).',
  scheme=[(r'With \(x\to\pi-x\): \(I=\displaystyle\int_0^\pi\frac{(\pi-x)\sin x}{1+\cos^2x}\,dx\), so \(2I=\pi\displaystyle\int_0^\pi\frac{\sin x}{1+\cos^2x}\,dx\)', 2), (r'Put \(t=\cos x\): \(2I=\pi\displaystyle\int_{-1}^1\frac{dt}{1+t^2}=\pi\cdot\frac\pi2\)', 2), (r'\(I=\dfrac{\pi^2}4\)', 1)],
  model=r'The \(x\to\pi-x\) property removes the factor \(x\); the rest is a standard \(\tan^{-1}\) integral.')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 309, 'homogeneous', 5, r'Solve \((x^2+y^2)\,dx+xy\,dy=0\), given \(y(1)=1\).',
  scheme=[(r'\(\dfrac{dy}{dx}=-\dfrac{x^2+y^2}{xy}\): homogeneous; put \(y=vx\)', 1), (r'\(x\dfrac{dv}{dx}=-\dfrac{1+2v^2}v\Rightarrow\dfrac{v\,dv}{1+2v^2}=-\dfrac{dx}x\)', 2), (r'\(\dfrac14\log(1+2v^2)=-\log|x|+C\Rightarrow x^4+2x^2y^2=K\)', 1), (r'\(y(1)=1\Rightarrow K=3\): \(x^4+2x^2y^2=3\)', 1)],
  model=r'With \(y=vx\) the equation separates; integrating and returning to \(x,y\) gives \(x^4+2x^2y^2=K\), and the condition gives \(K=3\).')
same(R('Q33'), 'Q35')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
