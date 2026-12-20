from lib import Paper
P = Paper(2025, '65/7/3')
q, same = P.q, P.same
# Set 3 of series 7: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/7/1', pq)

q(1, 302, 'domain-range', 1, r'A graph has two branches: one starts at \((1,0)\) and rises towards the line \(y=\dfrac\pi2\); the other comes up from just above \(y=\dfrac\pi2\) on the far left and ends at \((-1,\pi)\). Nothing is drawn for \(-1<x<1\). It shows',
  [r'\(y=\sec^{-1}x\)', r'\(y=\cot^{-1}x\)', r'\(y=\tan^{-1}x\)', r'\(y=\operatorname{cosec}^{-1}x\)'], 'A',
  model=r'Domain \(\mathbb R-(-1,1)\), range \([0,\pi]-\left\{\dfrac\pi2\right\}\) with \(y=\dfrac\pi2\) as asymptote: the principal branch of \(\sec^{-1}x\).')
same(R('Q6'), 'Q2')
same(R('Q5'), 'Q3')
same(R('Q3'), 'Q4')
same(R('Q2'), 'Q5')
same(R('Q4'), 'Q6')
same(R('Q9'), 'Q7')
q(8, 305, 'continuity', 1, r'\(f(x)=3ax-b\) for \(x>1\), \(f(1)=11\) and \(f(x)=-5ax-2b\) for \(x<1\). If \(f\) is continuous at \(x=1\), then \(a\) and \(b\) are',
  [r'\(a=3,\ b=5\)', r'\(a=8,\ b=-1\)', r'\(a=1,\ b=-8\)', r'\(a=-3,\ b=5\)'], 'C',
  model=r'Both one-sided limits must equal 11: \(3a-b=11\) and \(-5a-2b=11\). Solving gives \(a=1\), \(b=-8\).')
same(R('Q7'), 'Q9')
q(10, 306, 'rate', 1, r'The edge of a cube grows at 5 cm/s. How fast is its surface area growing when the edge is 2 cm?',
  [r'\(24\) cm\(^2\)/s', r'\(120\) cm\(^2\)/s', r'\(12\) cm\(^2\)/s', r'\(5\) cm\(^2\)/s'], 'B',
  model=r'\(S=6a^2\), so \(\dfrac{dS}{dt}=12a\dfrac{da}{dt}=12\cdot2\cdot5=120\) cm\(^2\)/s.')
same(R('Q12'), 'Q11')
same(R('Q11'), 'Q12')
same(R('Q15'), 'Q13')
q(14, 307, 'substitution', 1, r'\(\displaystyle\int\frac{e^{-x}}{16+9e^{-2x}}\,dx\) equals',
  [r'\(\dfrac{16}9\tan^{-1}(e^{-x})+C\)', r'\(-\dfrac1{12}\tan^{-1}\left(\dfrac{3e^{-x}}4\right)+C\)', r'\(\tan^{-1}\left(\dfrac{e^{-x}}4\right)+C\)', r'\(-\dfrac13\tan^{-1}\left(\dfrac{e^{-x}}4\right)+C\)'], 'B',
  model=r'Put \(t=3e^{-x}\), \(dt=-3e^{-x}dx\): \(-\dfrac13\displaystyle\int\frac{dt}{16+t^2}=-\dfrac1{12}\tan^{-1}\dfrac t4+C\).')
same(R('Q16'), 'Q15')
same(R('Q18'), 'Q16')
q(17, 313, 'conditional', 1, r'If \(P(B)=\dfrac15\), \(P(A|B)=\dfrac23\) and \(P(A\cup B)=\dfrac35\), then \(P(A)\) is',
  [r'\(\dfrac{10}{15}\)', r'\(\dfrac2{15}\)', r'\(\dfrac15\)', r'\(\dfrac8{15}\)'], 'D',
  model=r'\(P(A\cap B)=\dfrac23\cdot\dfrac15=\dfrac2{15}\). Then \(P(A)=P(A\cup B)-P(B)+P(A\cap B)=\dfrac35-\dfrac15+\dfrac2{15}=\dfrac8{15}\).')
same(R('Q13'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q23 (a)'), 'Q21 (a)')
same(R('Q23 (b) (OR)'), 'Q21 (b) (OR)')
q(22, 303, 'operations', 2, r'If \(A=\begin{bmatrix}1&0\\-1&5\end{bmatrix}\), find \(K\) such that \(A^2=6A+KI_2\).',
  scheme=[(r'\(A^2=\begin{bmatrix}1&0\\-6&25\end{bmatrix}\), \(6A=\begin{bmatrix}6&0\\-6&30\end{bmatrix}\)', 1), (r'\(A^2-6A=\begin{bmatrix}-5&0\\0&-5\end{bmatrix}=-5I\), so \(K=-5\)', 1)],
  model=r'Compute \(A^2-6A\); it is a multiple of \(I\), namely \(-5I\), so \(K=-5\).')
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 312, 'corner-point', 2, r'The feasible region of an LPP is the triangle bounded by the \(y\)-axis, the line \(x+y=5\) and the line \(x+3y=9\) (it lies above \(x+3y=9\) and below \(x+y=5\)). Find the minimum of \(Z=5x+3y\).',
  scheme=[(r'Corners \(B(0,5)\), \(C(0,3)\) and \(A(3,2)\) (where \(x+y=5\) meets \(x+3y=9\))', 1), (r'\(Z(B)=15\), \(Z(C)=9\), \(Z(A)=21\): minimum \(9\) at \((0,3)\)', 1)],
  model=r'Find the three corners, evaluate \(Z\) at each, and take the smallest: \(Z_{\min}=9\) at \((0,3)\).')
same(R('Q21'), 'Q25')
same(R('Q30'), 'Q26')
same(R('Q31 (a)'), 'Q27 (a)')
same(R('Q31 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 305, 'log-diff', 3, r'Differentiate \(\log\left(x^x+\operatorname{cosec}^2x\right)\) with respect to \(x\).',
  scheme=[(r'If \(u=x^x\), \(\log u=x\log x\Rightarrow\dfrac{du}{dx}=x^x(1+\log x)\)', 1.5), (r'\(\dfrac d{dx}\operatorname{cosec}^2x=-2\operatorname{cosec}^2x\cot x\)', 0.5), (r'\(\dfrac{dy}{dx}=\dfrac{x^x(1+\log x)-2\operatorname{cosec}^2x\cot x}{x^x+\operatorname{cosec}^2x}\)', 1)],
  model=r'Chain rule on the outer log, with logarithmic differentiation for \(x^x\).')
q(29, 306, 'maxima-minima', 3, r'Show that among all rectangles with a fixed perimeter, the square has the greatest area.',
  scheme=[(r'Perimeter \(2(x+y)=P\Rightarrow y=\dfrac P2-x\); \(A=x\left(\dfrac P2-x\right)\)', 1), (r'\(\dfrac{dA}{dx}=\dfrac P2-2x=0\Rightarrow x=\dfrac P4\); \(\dfrac{d^2A}{dx^2}=-2<0\): maximum', 1.5), (r'Then \(y=\dfrac P4=x\): the rectangle is a square', 0.5)],
  model=r'Write the area in one variable, differentiate, and note both sides come out equal to \(P/4\).')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
q('32a', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{3x+1}{(x-2)^2(x+2)}\,dx\).',
  scheme=[(r'\(\dfrac{3x+1}{(x-2)^2(x+2)}=\dfrac A{x-2}+\dfrac B{(x-2)^2}+\dfrac C{x+2}\)', 1), (r'\(A=\dfrac5{16}\), \(B=\dfrac74\), \(C=-\dfrac5{16}\)', 2), (r'\(=\dfrac5{16}\log\left|\dfrac{x-2}{x+2}\right|-\dfrac7{4(x-2)}+C\)', 2)],
  model=r'Repeated linear factor: use \(A/(x-2)+B/(x-2)^2+C/(x+2)\), find the constants, then integrate term by term.')
same(P.ref('65/6/1', 'Q32 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 309, 'linear', 5, r'Solve \((x-\sin y)\,dy+\tan y\,dx=0\), given \(y(0)=0\).',
  scheme=[(r'\(\dfrac{dx}{dy}+x\cot y=\cos y\): linear in \(x\)', 1), (r'I.F. \(=e^{\int\cot y\,dy}=\sin y\)', 1), (r'\(x\sin y=\displaystyle\int\sin y\cos y\,dy=\dfrac{\sin^2y}2+C\)', 2), (r'\(y(0)=0\Rightarrow C=0\): \(x\sin y=\dfrac12\sin^2y\), i.e. \(2x=\sin y\)', 1)],
  model=r'Treat \(x\) as the dependent variable: the equation is linear in \(x\) with integrating factor \(\sin y\).')
same(R('Q33'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
