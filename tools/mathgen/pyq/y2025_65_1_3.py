from lib import Paper
P = Paper(2025, '65/1/3')
q, same = P.q, P.same
# Set 3 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

same(R('Q16'), 'Q1')
q(2, 310, 'cross', 1, r'The unit vector perpendicular to both \(\hat i-\hat j\) and \(\hat i+\hat j\) is',
  [r'\(\hat k\)', r'\(-\hat k+\hat j\)', r'\(\dfrac{\hat i-\hat j}{\sqrt2}\)', r'\(\dfrac{\hat i+\hat j}{\sqrt2}\)'], 'A',
  model=r'\((\hat i-\hat j)\times(\hat i+\hat j)=\hat k+\hat k=2\hat k\), whose unit vector is \(\hat k\).')
q(3, 307, 'definite', 1, r'\(\displaystyle\int_0^1\frac{e^x}{1+x}\,dx=\alpha\). Then \(\displaystyle\int_0^1\frac{e^x}{(1+x)^2}\,dx=\)',
  [r'\(\alpha-1+\dfrac e2\)', r'\(\alpha+1-\dfrac e2\)', r'\(\alpha-1-\dfrac e2\)', r'\(\alpha+1+\dfrac e2\)'], 'B',
  model=r'\(\dfrac{d}{dx}\dfrac{e^x}{1+x}=\dfrac{e^x}{1+x}-\dfrac{e^x}{(1+x)^2}\). So the integral is \(\alpha-\left[\dfrac{e^x}{1+x}\right]_0^1=\alpha-\left(\dfrac e2-1\right)=\alpha+1-\dfrac e2\).')
same(R('Q10'), 'Q4')
same(R('Q1'), 'Q5')
q(6, 303, 'equality', 1, r'\(\begin{bmatrix}x+y&3y\\3x&x+3\end{bmatrix}=\begin{bmatrix}9&4x+y\\x+6&y\end{bmatrix}\). Then \(x-y=\)',
  ['−7', '−3', '3', '7'], 'B',
  model=r'\(3y=4x+y\Rightarrow y=2x\); \(x+y=9\Rightarrow x=3,\ y=6\) (and \(3x=x+6\), \(x+3=y\) agree). So \(x-y=-3\).')
q(7, 313, 'conditional', 1, r'\(M\) and \(N\) are events with \(P(M)=0.2\), \(P(N)=0.2\) and \(P(M\cap N)=0.1\). Then \(P(M^{\prime}|N^{\prime})=\)',
  [r'\(\dfrac78\)', r'\(\dfrac25\)', r'\(\dfrac12\)', r'\(\dfrac23\)'], 'A',
  model=r'\(P(M\cup N)=0.2+0.2-0.1=0.3\), so \(P(M^{\prime}\cap N^{\prime})=0.7\) and \(P(M^{\prime}|N^{\prime})=\dfrac{0.7}{0.8}=\dfrac78\). (The board paper printed \(P(M)=0.6\) and \(P(M\cap N)=0.5\), which cannot happen because \(P(M\cap N)\) cannot exceed \(P(N)=0.2\); the data here are corrected and keep the board answer \(\tfrac78\).)')
same(R('Q4'), 'Q8')
same(R('Q11'), 'Q9')
same(R('Q5'), 'Q10')
q(11, 304, 'linear-system', 1, r'A system of equations is written \(AX=B\) (\(A\) the coefficient matrix). Which statement is correct?',
  [r'Consistent if \(|A|\ne0\), with solution \(X=BA^{-1}\)', r'Inconsistent if \(|A|=0\) and \((\operatorname{adj}A)B=O\)', r'Inconsistent if \(|A|\ne0\)', r'May or may not be consistent if \(|A|=0\) and \((\operatorname{adj}A)B=O\)'], 'D',
  model=r'If \(|A|\ne0\) the unique solution is \(X=A^{-1}B\) (not \(BA^{-1}\)). If \(|A|=0\) and \((\operatorname{adj}A)B=O\), the system has either infinitely many solutions or none, so it may or may not be consistent.')
same(R('Q8'), 'Q12')
q(13, 309, 'order-degree', 1, r'The order and degree of \(\left[1+\left(\dfrac{dy}{dx}\right)^2\right]^5=\dfrac{d^2y}{dx^2}\) are',
  ['order 1, degree 1', 'order 1, degree 2', 'order 2, degree 1', 'order 2, degree 2'], 'C',
  model=r'The highest derivative is \(\dfrac{d^2y}{dx^2}\) (order 2) and it appears to the first power (degree 1).')
same(R('Q18'), 'Q14')
same(R('Q14'), 'Q15')
same(R('Q9'), 'Q16')
same(R('Q15'), 'Q17')
same(R('Q17'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')
same(R('Q23'), 'Q21')
q(22, 306, 'increasing', 2, r'Find the values of \(a\) for which \(f(x)=\sqrt3\sin x-\cos x-2ax+b\) is decreasing on \(\mathbb{R}\).',
  scheme=[(r"\(f^{\prime}(x)=\sqrt3\cos x+\sin x-2a=2\sin\left(x+\dfrac\pi3\right)-2a\le0\) for all \(x\)", 1), (r"Since \(\sin\left(x+\dfrac\pi3\right)\le1\), this needs \(a\ge1\), i.e. \(a\in[1,\infty)\)", 1)],
  model=r"\(f^{\prime}(x)=2\sin\left(x+\dfrac\pi3\right)-2a\), whose largest value is \(2-2a\). It is never positive exactly when \(a\ge1\).")
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 302, 'properties', 2, r'Solve for \(x\): \(2\tan^{-1}x+\sin^{-1}\left(\dfrac{2x}{1+x^2}\right)=4\sqrt3\).',
  scheme=[(r'For \(|x|\le1\), \(\sin^{-1}\dfrac{2x}{1+x^2}=2\tan^{-1}x\), so \(4\tan^{-1}x=4\sqrt3\), i.e. \(\tan^{-1}x=\sqrt3>\dfrac\pi2\): impossible', 1), (r'In general \(2\tan^{-1}x<\pi\) and \(\sin^{-1}(\cdot)\le\dfrac\pi2\), so the left side is below \(\dfrac{3\pi}2<4\sqrt3\): no solution', 1)],
  model=r'The left side is always less than \(\dfrac{3\pi}2\approx4.71\), while \(4\sqrt3\approx6.93\). The equation has no solution.')
same(R('Q21 (a)'), 'Q25 (a)')
same(R('Q21 (b) (OR)'), 'Q25 (b) (OR)')
q(26, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=8x+9y\) subject to \(2x+3y\le6\), \(3x-2y\le6\), \(y\le1\), \(x\ge0\), \(y\ge0\).',
  scheme=[(r'Feasible region drawn; corner points \((0,0)\), \((2,0)\), \(\left(\dfrac{30}{13},\dfrac6{13}\right)\), \(\left(\dfrac32,1\right)\), \((0,1)\)', 1.5), (r'\(Z\): 0, 16, \(\dfrac{294}{13}\), 21, 9', 1), (r'Maximum \(Z=\dfrac{294}{13}\) at \(\left(\dfrac{30}{13},\dfrac6{13}\right)\)', 0.5)],
  model=r'\(2x+3y=6\) and \(3x-2y=6\) meet at \(\left(\dfrac{30}{13},\dfrac6{13}\right)\), where \(Z=\dfrac{240+54}{13}=\dfrac{294}{13}\approx22.6\), the largest corner value.')
q('27a', 307, 'partial-fractions', 3, r'Find \(\displaystyle\int\frac{2x-1}{(x-1)(x+2)(x-3)}\,dx\).',
  scheme=[(r'\(\dfrac{2x-1}{(x-1)(x+2)(x-3)}=\dfrac A{x-1}+\dfrac B{x+2}+\dfrac C{x-3}\)', 1), (r'\(A=-\dfrac16\), \(B=-\dfrac13\), \(C=\dfrac12\)', 1), (r'\(=-\dfrac16\log|x-1|-\dfrac13\log|x+2|+\dfrac12\log|x-3|+C\)', 1)],
  model=r'Cover-up at \(x=1,-2,3\) gives the three constants; each term integrates to a logarithm.')
q('27b', 307, 'definite', 3, r'Evaluate \(\displaystyle\int_0^5\left(|x-1|+|x-2|+|x-5|\right)dx\).',
  scheme=[(r'\(\displaystyle\int_0^5|x-1|\,dx=\frac12+8=\frac{17}2\)', 1), (r'\(\displaystyle\int_0^5|x-2|\,dx=2+\frac92=\frac{13}2\), \(\displaystyle\int_0^5|x-5|\,dx=\frac{25}2\)', 1), (r'Total \(=\dfrac{55}2\)', 1)],
  model=r'Split each modulus at its zero and integrate the pieces: \(\dfrac{17}2+\dfrac{13}2+\dfrac{25}2=\dfrac{55}2\).')
q(28, 306, 'rate', 3, r'A spherical medicine ball dissolves in water so that its volume decreases at a rate proportional to its surface area. Find the rate at which its radius decreases.',
  scheme=[(r'\(V=\dfrac43\pi r^3\), \(S=4\pi r^2\); \(\dfrac{dV}{dt}=-k\cdot4\pi r^2\)', 1), (r'\(4\pi r^2\dfrac{dr}{dt}=-4k\pi r^2\)', 1), (r'\(\dfrac{dr}{dt}=-k\): the radius decreases at a constant rate', 1)],
  model=r'Differentiating the volume gives \(4\pi r^2\dfrac{dr}{dt}\), which equals \(-k\cdot4\pi r^2\). So \(\dfrac{dr}{dt}=-k\), a constant.')
same(R('Q31'), 'Q29')
same(R('Q29 (a)'), 'Q30 (a)')
same(R('Q29 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q35'), 'Q32')
q(33, 307, 'parts', 5, r'Find \(\displaystyle\int\sin^{-1}\sqrt{\frac x{a+x}}\,dx\).',
  scheme=[(r'Put \(x=a\tan^2\theta\): \(\sqrt{\dfrac x{a+x}}=\sin\theta\), \(dx=2a\tan\theta\sec^2\theta\,d\theta\)', 1), (r'\(I=\displaystyle\int\theta\cdot2a\tan\theta\sec^2\theta\,d\theta\)', 1), (r'By parts: \(I=a\left[\theta\tan^2\theta-\displaystyle\int\tan^2\theta\,d\theta\right]=a\left[\theta\tan^2\theta-\tan\theta+\theta\right]\)', 2), (r'\(=(x+a)\tan^{-1}\sqrt{\dfrac xa}-\sqrt{ax}+C\)', 1)],
  model=r'With \(x=a\tan^2\theta\) the inverse sine becomes \(\theta\). Integrating by parts and returning to \(x\) gives \((x+a)\tan^{-1}\sqrt{x/a}-\sqrt{ax}+C\).')
same(R('Q32 (a)'), 'Q34 (a)')
same(R('Q32 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
