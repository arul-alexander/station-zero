from lib import Paper
P = Paper(2026, '65/3/3')
q, same = P.q, P.same
# Set 3 of series 3: repeated questions point at the earlier item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

same(R('Q15'), 'Q1')
same(R('Q16'), 'Q2')
q(3, 311, 'direction', 1, r'Lines \(l_1\) and \(l_2\) have direction ratios \(\langle1,0,0\rangle\) and \(\langle0,-1,0\rangle\). Direction ratios of a line perpendicular to both are',
  [r'\(\langle1,1,0\rangle\)', r'\(\langle0,0,-1\rangle\)', r'\(\langle1,1,1\rangle\)', r'\(\langle1,0,-1\rangle\)'], 'B',
  model=r'\(\hat i\times(-\hat j)=-\hat k\), so \(\langle0,0,-1\rangle\). (The lines are along the \(x\)- and \(y\)-axes, so the answer is along the \(z\)-axis.)')
same(R('Q18'), 'Q4')
q(5, 302, 'domain-range', 1, r'Find the domain of \(\cos^{-1}(4x+1)\).',
  ['[−1, 1]', '[−3, 5]', '[−4, 4]', r'\(\left[-\dfrac12,0\right]\)'], 'D',
  model=r'\(-1\le4x+1\le1\iff-2\le4x\le0\iff-\dfrac12\le x\le0\).')
same(R('Q2'), 'Q6')
same(R('Q3'), 'Q7')
q(8, 303, 'operations', 1, r'\(\begin{bmatrix}2&1\end{bmatrix}X=\begin{bmatrix}3&4&5\end{bmatrix}\). What is the order of \(X\)?',
  [r'\(3\times1\)', r'\(2\times3\)', r'\(1\times2\)', r'\(1\times3\)'], 'B',
  model=r'A \(1\times2\) matrix times \(X\) gives \(1\times3\), so \(X\) has 2 rows and 3 columns.')
same(R('Q5'), 'Q9')
q(10, 304, 'properties', 1, r'\(A\) is \(3\times3\) and \(A(\operatorname{adj}A)=\begin{bmatrix}3&0&0\\0&3&0\\0&0&3\end{bmatrix}\). Find \(|2A|\).',
  ['6', '54', '12', '24'], 'D',
  model=r'\(A(\operatorname{adj}A)=|A|I\), so \(|A|=3\). For order 3, \(|2A|=2^3|A|=24\).')
same(R('Q7'), 'Q11')
q(12, 305, 'inverse-trig-derivative', 1, r'If \(2\cos^{-1}x=y\), then \(\dfrac{dy}{dx}=\)',
  [r'\(-2\sin^{-1}x\)', r'\(-\dfrac12\sin\dfrac y2\)', r'\(\dfrac{-1}{\sqrt{1-2x^2}}\)', r'\(-2\operatorname{cosec}\dfrac y2\)'], 'D',
  model=r'\(\dfrac{dy}{dx}=-\dfrac2{\sqrt{1-x^2}}\). Here \(x=\cos\dfrac y2\) with \(\dfrac y2\in[0,\pi]\), so \(\sqrt{1-x^2}=\sin\dfrac y2\) and \(\dfrac{dy}{dx}=-2\operatorname{cosec}\dfrac y2\).')
same(R('Q9'), 'Q13')
q(14, 307, 'substitution', 1, r'\(\displaystyle\int\frac{\cos x}{\sqrt{\sin^2x+1}}\,dx=\)',
  [r'\(\tan^{-1}(\sin x)+C\)', r'\(\sin^{-1}(\sin x)+C\)', r'\(\log\left|\sin x+\sqrt{1+\sin^2x}\right|+C\)', r'\(\log\left|\sin x-\sqrt{\sin^2x+1}\right|+C\)'], 'C',
  model=r'Put \(t=\sin x\): \(\displaystyle\int\frac{dt}{\sqrt{t^2+1}}=\log\left|t+\sqrt{t^2+1}\right|+C\).')
same(R('Q11'), 'Q15')
same(R('Q12'), 'Q16')
same(R('Q13'), 'Q17')
same(R('Q14'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q25 (a)'), 'Q21 (a)')
same(R('Q25 (b) (OR)'), 'Q21 (b) (OR)')
same(P.ref('65/2/3', 'Q23'), 'Q22')
q(23, 306, 'increasing', 2, r'Find the sub-interval of \((0,\infty)\) on which \(f(x)=x\log x\) is increasing.',
  scheme=[(r'\(f^{\prime}(x)=\log x+1\)', 1), (r'\(f^{\prime}>0\iff x>\dfrac1e\): increasing on \(\left(\dfrac1e,\infty\right)\)', 1)],
  model=r'\(\log x+1>0\) exactly when \(x>e^{-1}\). So \(f\) increases on \(\left(\dfrac1e,\infty\right)\) and decreases on \(\left(0,\dfrac1e\right)\).')
same(R('Q23 (a)'), 'Q24 (a)')
same(R('Q23 (b) (OR)'), 'Q24 (b) (OR)')
same(R('Q24'), 'Q25')

same(R('Q31'), 'Q26')
same(R('Q26 (a)'), 'Q27 (a)')
same(R('Q26 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}\frac{\sin^2x}{1+\sin2x}\,dx\).',
  scheme=[(r'Replace \(x\) by \(\dfrac\pi2-x\): \(I=\displaystyle\int_0^{\pi/2}\frac{\cos^2x}{1+\sin2x}\,dx\); add: \(2I=\displaystyle\int_0^{\pi/2}\frac{dx}{1+\sin2x}\)', 1), (r'\(1+\sin2x=(\sin x+\cos x)^2\), so \(2I=\displaystyle\int_0^{\pi/2}\frac{\sec^2x}{(1+\tan x)^2}dx=\left[-\frac1{1+\tan x}\right]_0^{\pi/2}=1\)', 1.5), (r'\(I=\dfrac12\)', 0.5)],
  model=r'\(\sin2x\) is unchanged by \(x\to\dfrac\pi2-x\), so the two forms add to \(\displaystyle\int_0^{\pi/2}\frac{dx}{(\sin x+\cos x)^2}=1\). Hence \(I=\dfrac12\).')
same(R('Q28 (a)'), 'Q29 (a)')
same(R('Q28 (b) (OR)'), 'Q29 (b) (OR)')
# (x^2-y^2)dx+2xy dy=0 is the same equation as 65/1/3 Q30(a), (y^2-x^2)dx=2xy dy
same(P.ref('65/1/3', 'Q30 (a)'), 'Q30 (a)')
q('30b', 309, 'separable', 3, r'Solve \(\sin x\cos y\,dx+\cos x\sin y\,dy=0\), given \(y=\dfrac\pi4\) when \(x=0\).',
  scheme=[(r'Divide by \(\cos x\cos y\): \(\tan x\,dx+\tan y\,dy=0\)', 1), (r'\(\log|\sec x|+\log|\sec y|=\log|c|\), i.e. \(\sec x\sec y=c\)', 1), (r'\(x=0,\ y=\dfrac\pi4\Rightarrow c=\sqrt2\): \(\sec x\sec y=\sqrt2\)', 1)],
  model=r'Separating gives \(\sec x\sec y=c\). At \(x=0\), \(\sec\dfrac\pi4=\sqrt2\), so the solution is \(\sec x\sec y=\sqrt2\) (equivalently \(\cos x\cos y=\dfrac1{\sqrt2}\)).')
same(R('Q30'), 'Q31')

same(R('Q35 (a)'), 'Q32 (a)')
same(R('Q35 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 301, 'function-types', 5, r'\(f:\mathbb R_+\to A\), \(f(x)=4x^2+12x+15\), where \(\mathbb R_+=[0,\infty)\). Show that \(f\) is one-one, find the set \(A\) for which \(f\) is onto, and decide whether some \(a\in\mathbb R_+\) has \(f(a)=7\).',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow(x_1-x_2)(4x_1+4x_2+12)=0\Rightarrow x_1=x_2\): one-one', 2), (r'\(f(x)=(2x+3)^2+6\) with \(2x+3\ge3\): range \([15,\infty)\), so \(A=[15,\infty)\)', 2), (r'\(7<15\): no \(a\in\mathbb R_+\) has \(f(a)=7\)', 1)],
  model=r'Note: the board paper wrote \(A\subset\mathbb N\), which makes \(f\) not a function (e.g. \(f(0.1)\) is not a natural number); CBSE gave full marks for any attempt. Corrected here: \(f\) is increasing on \([0,\infty)\) (\(f^{\prime}=8x+12>0\)), so it is one-one; its values fill \([15,\infty)\), so \(A=[15,\infty)\); and 7 is not a value.')
q(34, 312, 'corner-point', 5, r'Solve graphically: maximise \(Z=8x+8y\) subject to \(x-20\le0\), \(2x+3y\le120\), \(2x+y\le60\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn correctly', 3), (r'Corners \((0,0)\), \((20,0)\), \((20,20)\), \((15,30)\), \((0,40)\) with \(Z\) = 0, 160, 320, 360, 320', 1.5), (r'Maximum 360 at \((15,30)\)', 0.5)],
  model=r'\(2x+3y=120\) and \(2x+y=60\) meet at \((15,30)\); \(x=20\) meets \(2x+y=60\) at \((20,20)\). The largest corner value is \(Z=8(15+30)=360\).')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
