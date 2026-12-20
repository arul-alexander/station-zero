from lib import Paper
P = Paper(2026, '65/3/2')
q, same = P.q, P.same
# Set 2 of series 3: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

q(1, 305, 'inverse-trig-derivative', 1, r'If \(\tan^{-1}x=y\), then \(\dfrac{dy}{dx}=\)',
  [r'\((\sec^{-1}x)^2\)', r'\(\sec^2y\)', r'\(\dfrac1{\sqrt{1+x^2}}\)', r'\(\cos^2y\)'], 'D',
  model=r'\(\dfrac{dy}{dx}=\dfrac1{1+x^2}\), and \(1+x^2=1+\tan^2y=\sec^2y\), so \(\dfrac{dy}{dx}=\cos^2y\).')
same(R('Q9'), 'Q2')
q(3, 307, 'substitution', 1, r'\(\displaystyle\int\frac{dx}{\sqrt{e^{-2x}-1}}=\)',
  [r'\(\sin^{-1}e^{-x}+C\)', r'\(\log\left|e^{-x}+\sqrt{e^{-2x}-1}\right|+C\)', r'\(\sin^{-1}e^x+C\)', r'\(\log\left|e^{-x}-\sqrt{e^{-2x}-1}\right|+C\)'], 'C',
  model=r'\(\sqrt{e^{-2x}-1}=\dfrac{\sqrt{1-e^{2x}}}{e^x}\), so the integrand is \(\dfrac{e^x}{\sqrt{1-e^{2x}}}\). With \(t=e^x\) this is \(\displaystyle\int\frac{dt}{\sqrt{1-t^2}}=\sin^{-1}e^x+C\).')
same(R('Q11'), 'Q4')
same(R('Q12'), 'Q5')
same(R('Q13'), 'Q6')
same(R('Q14'), 'Q7')
same(R('Q15'), 'Q8')
same(R('Q16'), 'Q9')
q(10, 311, 'direction', 1, r'Lines \(l_1\) and \(l_2\) have direction ratios \(\langle1,-2,3\rangle\) and \(\langle-2,p,-6\rangle\). For which \(p\) is \(l_1\parallel l_2\)?',
  ['−4', '4', '−10', '10'], 'B',
  model=r'Parallel means proportional: \(\dfrac{-2}1=\dfrac p{-2}=\dfrac{-6}3=-2\), so \(p=4\).')
same(R('Q18'), 'Q11')
q(12, 302, 'domain-range', 1, r'Find the domain of \(\sin^{-1}(1-2x)\).',
  ['[−1, 1]', '[−1, 3]', '[−2, 2]', '[0, 1]'], 'D',
  model=r'\(-1\le1-2x\le1\iff0\le2x\le2\iff0\le x\le1\).')
same(R('Q2'), 'Q13')
same(R('Q3'), 'Q14')
q(15, 303, 'operations', 1, r'\(B\begin{bmatrix}1&2&3\end{bmatrix}=\begin{bmatrix}1&2&3\\0&1&1\\2&0&1\end{bmatrix}\). What is the order of \(B\)?',
  [r'\(1\times3\)', r'\(3\times1\)', r'\(3\times3\)', r'\(1\times1\)'], 'B',
  model=r'\(B\) is \(m\times n\) and multiplies a \(1\times3\) matrix, so \(n=1\); the product is \(m\times3=3\times3\), so \(m=3\).')
same(R('Q5'), 'Q16')
q(17, 304, 'properties', 1, r'\(A(\operatorname{adj}A)=\begin{bmatrix}2026&0&0\\0&2026&0\\0&0&2026\end{bmatrix}\). Find \(|\operatorname{adj}A|\).',
  ['2026', r'\((2026)^{-1}\)', r'\((2026)^{-2}\)', r'\((2026)^2\)'], 'D',
  model=r'\(A(\operatorname{adj}A)=|A|I\), so \(|A|=2026\). For a \(3\times3\) matrix \(|\operatorname{adj}A|=|A|^2=2026^2\).')
same(R('Q7'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q23 (a)'), 'Q21 (a)')
same(R('Q23 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24'), 'Q22')
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 305, 'parametric', 2, r'\(x=e^{t+\frac1t}\) and \(y=e^{t-\frac1t}\). Find \(\dfrac{dy}{dx}\) at \(t=-2\).',
  scheme=[(r'\(\dfrac{dx}{dt}=x\left(1-\dfrac1{t^2}\right)\), \(\dfrac{dy}{dt}=y\left(1+\dfrac1{t^2}\right)\), so \(\dfrac{dy}{dx}=\dfrac yx\cdot\dfrac{t^2+1}{t^2-1}\)', 1), (r'At \(t=-2\): \(x=e^{-5/2}\), \(y=e^{-3/2}\), \(\dfrac{dy}{dx}=e\cdot\dfrac53=\dfrac{5e}3\)', 1)],
  model=r'\(\dfrac yx=e^{-2/t}\), which is \(e\) at \(t=-2\), and \(\dfrac{t^2+1}{t^2-1}=\dfrac53\). So \(\dfrac{dy}{dx}=\dfrac{5e}3\).')
q(25, 306, 'increasing', 2, r'Find the sub-interval of \((0,\infty)\) on which \(f(x)=x^2e^{-x}\) is increasing.',
  scheme=[(r'\(f^{\prime}(x)=e^{-x}(2x-x^2)=xe^{-x}(2-x)\)', 1), (r'\(f^{\prime}>0\) for \(0<x<2\): increasing on \((0,2)\)', 1)],
  model=r'On \((0,\infty)\), \(xe^{-x}>0\), so the sign of \(f^{\prime}\) is the sign of \(2-x\). \(f\) increases on \((0,2)\) (and decreases on \((2,\infty)\)).')

same(R('Q28 (a)'), 'Q26 (a)')
same(R('Q28 (b) (OR)'), 'Q26 (b) (OR)')
q('27a', 309, 'homogeneous', 3, r'Find the general solution of \((x^2+y^2)\,dy=xy\,dx\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\dfrac{xy}{x^2+y^2}\); put \(y=vx\)', 1), (r'\(x\dfrac{dv}{dx}=-\dfrac{v^3}{1+v^2}\), so \(\displaystyle\int\frac{1+v^2}{v^3}dv=-\int\frac{dx}x\)', 1), (r'\(-\dfrac1{2v^2}+\log|v|=-\log|x|+C\), i.e. \(\log|y|-\dfrac{x^2}{2y^2}=C\)', 1)],
  model=r'With \(y=vx\): \(v+xv_x=\dfrac v{1+v^2}\), so \(xv_x=-\dfrac{v^3}{1+v^2}\). Integrating \(\left(\dfrac1{v^3}+\dfrac1v\right)dv=-\dfrac{dx}x\) gives \(\log|y|-\dfrac{x^2}{2y^2}=C\).')
q('27b', 309, 'linear', 3, r'Solve \(\dfrac{dy}{dx}-3y\cot x=\sin2x\), given \(y=2\) when \(x=\dfrac\pi2\).',
  scheme=[(r'IF \(=e^{-3\int\cot x\,dx}=\dfrac1{\sin^3x}\)', 1), (r'\(\dfrac y{\sin^3x}=\displaystyle\int\frac{2\cos x}{\sin^2x}dx=-\frac2{\sin x}+C\)', 1), (r'\(y=-2\sin^2x+C\sin^3x\); \(y\left(\tfrac\pi2\right)=2\Rightarrow C=4\): \(y=4\sin^3x-2\sin^2x\)', 1)],
  model=r'Multiplying by \(\operatorname{cosec}^3x\): \(\dfrac{d}{dx}\left(\dfrac y{\sin^3x}\right)=\dfrac{2\cos x}{\sin^2x}\). So \(y=C\sin^3x-2\sin^2x\), and \(2=C-2\) gives \(y=4\sin^3x-2\sin^2x\).')
same(R('Q30'), 'Q28')
same(R('Q31'), 'Q29')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-\pi/2}^{\pi/2}\frac{\cos^2x}{2^x+1}\,dx\).',
  scheme=[(r'Replace \(x\) by \(-x\): \(I=\displaystyle\int_{-\pi/2}^{\pi/2}\frac{2^x\cos^2x}{2^x+1}\,dx\)', 1), (r'Add: \(2I=\displaystyle\int_{-\pi/2}^{\pi/2}\cos^2x\,dx=\frac\pi2\)', 1.5), (r'\(I=\dfrac\pi4\)', 0.5)],
  model=r'\(\dfrac1{2^{-x}+1}=\dfrac{2^x}{1+2^x}\), so the two forms of \(I\) add to \(\displaystyle\int_{-\pi/2}^{\pi/2}\cos^2x\,dx=\frac\pi2\). Hence \(I=\dfrac\pi4\).')

same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 301, 'function-types', 5, r'Show that \(f:\mathbb R_+\to[-5,\infty)\), \(f(x)=4x^2+4x-5\), is one-one and onto, where \(\mathbb R_+=[0,\infty)\). Also find \(p\in\mathbb R_+\) with \(f(p)=3\).',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow(x_1-x_2)(4x_1+4x_2+4)=0\Rightarrow x_1=x_2\) (as \(x_1+x_2+1>0\)): one-one', 2), (r'For \(y\ge-5\): \(x=\dfrac{\sqrt{y+6}-1}2\ge0\) and \(f(x)=y\): onto', 2), (r'\(4p^2+4p-8=0\Rightarrow p=1\) (\(p=-2\notin\mathbb R_+\))', 1)],
  model=r'\(f(x)=(2x+1)^2-6\). On \([0,\infty)\), \(2x+1\ge1\), so \(f\) is one-one, and solving \(y=(2x+1)^2-6\) gives \(x=\dfrac{\sqrt{y+6}-1}2\), which is \(\ge0\) exactly when \(y\ge-5\): onto. \(f(p)=3\) gives \(p^2+p-2=0\), so \(p=1\).')
q(35, 312, 'corner-point', 5, r'Solve graphically: maximise \(Z=12x+18y\) subject to \(x+y\le1200\), \(x-2y\ge0\), \(x+3y\ge600\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn correctly', 2), (r'Corners \((600,0)\), \((1200,0)\), \((800,400)\), \((240,120)\)', 1.5), (r'\(Z\): 7200, 14400, 16800, 5040; maximum 16800 at \((800,400)\)', 1.5)],
  model=r'\(x=2y\) meets \(x+y=1200\) at \((800,400)\) and \(x+3y=600\) at \((240,120)\). The largest corner value is \(Z=12(800)+18(400)=16800\).')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
