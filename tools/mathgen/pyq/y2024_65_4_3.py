from lib import Paper
P = Paper(2024, '65/4/3')
q, same = P.q, P.same
# Set 3 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

same(R('Q11'), 'Q1')
same(R('Q12'), 'Q2')
same(R('Q13'), 'Q3')
q(4, 303, 'operations', 1, r'If \(A=\begin{bmatrix}3&1\\-1&2\end{bmatrix}\) and \(A^2+7I=kA\), then \(k\) is',
  [r'\(1\)', r'\(2\)', r'\(5\)', r'\(7\)'], 'C',
  model=r'\(A^2=\begin{bmatrix}8&5\\-5&3\end{bmatrix}\), so \(A^2+7I=\begin{bmatrix}15&5\\-5&10\end{bmatrix}=5A\).')
q(5, 304, 'inverse', 1, r'Let \(A=\begin{bmatrix}1&-1&2\\0&2&-3\\3&-2&4\end{bmatrix}\) and \(B=\begin{bmatrix}-2&0&1\\9&2&-3\\6&1&\lambda\end{bmatrix}\). If \(AB=I\), then \(\lambda\) is',
  [r'\(-\dfrac94\)', r'\(-2\)', r'\(-\dfrac32\)', r'\(0\)'], 'B',
  model=r'Entry (1,3) of \(AB\): \(1\cdot1+(-1)(-3)+2\lambda=0\Rightarrow\lambda=-2\); with this value \(AB=I\) exactly. (The board paper printed a factor \(\frac13\) in front of \(B\), which makes \(AB=I\) impossible; the marking scheme accepted both \(-2\) and \(-\frac32\). The factor is dropped here.)')
q(6, 305, 'chain', 1, r'The derivative of \(x^2\) with respect to \(x^3\) is',
  [r'\(\dfrac2{3x}\)', r'\(\dfrac{3x}2\)', r'\(\dfrac{2x}3\)', r'\(6x^5\)'], 'A',
  model=r'\(\dfrac{d(x^2)}{d(x^3)}=\dfrac{2x}{3x^2}=\dfrac2{3x}\).')
q(7, 305, 'continuity', 1, r'The function \(f(x)=|x|+|x-2|\) is',
  [r'continuous, but not differentiable at \(x=0\) and \(x=2\)', r'differentiable but not continuous at \(x=0\) and \(x=2\)', r'continuous but not differentiable at \(x=0\) only', r'neither continuous nor differentiable at \(x=0\) and \(x=2\)'], 'A',
  model=r'Sums of modulus functions are continuous everywhere; each term has a corner, at \(x=0\) and at \(x=2\).')
q(8, 307, 'definite', 1, r'The value of \(\displaystyle\int_0^\pi\tan^2\left(\frac\theta3\right)d\theta\) is',
  [r'\(\pi+\sqrt3\)', r'\(3\sqrt3-\pi\)', r'\(\sqrt3-\pi\)', r'\(\pi-\sqrt3\)'], 'B',
  model=r'\(\tan^2=\sec^2-1\): \(\left[3\tan\dfrac\theta3-\theta\right]_0^\pi=3\sqrt3-\pi\).')
q(9, 309, 'linear', 1, r'The integrating factor of \(\dfrac{dy}{dx}+\dfrac2xy=0\), \(x\ne0\), is',
  [r'\(\dfrac2x\)', r'\(x^2\)', r'\(e^{2/x}\)', r'\(e^{\log(2x)}\)'], 'B',
  model=r'I.F. \(=e^{\int\frac2xdx}=e^{2\log x}=x^2\).')
same(R('Q15'), 'Q10')
same(R('Q16'), 'Q11')
same(R('Q17'), 'Q12')
same(R('Q18'), 'Q13')
q(14, 311, 'line', 1, r'The Cartesian equation of the line through the point with position vector \(\hat i-\hat j\) and parallel to \(\vec r=\hat i+\hat k+\mu(2\hat i-\hat j)\) is',
  [r'\(\dfrac{x-2}1=\dfrac{y+1}0=\dfrac z1\)', r'\(\dfrac{x-1}2=\dfrac{y+1}{-1}=\dfrac z0\)', r'\(\dfrac{x+1}2=\dfrac{y+1}{-1}=\dfrac z0\)', r'\(\dfrac{x-1}2=\dfrac y{-1}=\dfrac{z-1}0\)'], 'B',
  model=r'Point \((1,-1,0)\), direction \((2,-1,0)\).')
same(R('Q1'), 'Q15')
same(R('Q2'), 'Q16')
same(R('Q3'), 'Q17')
same(R('Q10'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

same(R('Q22 (a)'), 'Q21 (a)')
same(R('Q22 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24'), 'Q22')
q(23, 306, 'increasing', 2, r'Show that \(f(x)=\sin x+\cos x\) is strictly decreasing on \(\left(\dfrac\pi4,\dfrac{5\pi}4\right)\).',
  scheme=[(r'\(f^{\prime}(x)=\cos x-\sin x=\sqrt2\cos\left(x+\dfrac\pi4\right)\)', 1), (r'For \(x\in\left(\dfrac\pi4,\dfrac{5\pi}4\right)\), \(x+\dfrac\pi4\in\left(\dfrac\pi2,\dfrac{3\pi}2\right)\), so \(f^{\prime}(x)<0\): strictly decreasing', 1)],
  model=r'Write the derivative as one cosine; its argument stays in the second and third quadrants.')
same(R('Q21 (a)'), 'Q24 (a)')
same(R('Q21 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 307, 'partial-fractions', 2, r'Find \(\displaystyle\int\frac{2x}{(x^2+1)(x^2-4)}\,dx\).',
  scheme=[(r'Put \(x^2=t\): \(\displaystyle\int\frac{dt}{(t+1)(t-4)}=\frac15\int\left(\frac1{t-4}-\frac1{t+1}\right)dt\)', 1), (r'\(=\dfrac15\log\left|\dfrac{x^2-4}{x^2+1}\right|+C\)', 1)],
  model=r'The numerator \(2x\) is the derivative of \(x^2\), so substitute \(t=x^2\) and use partial fractions.')
q(26, 305, 'log-diff', 3, r'Find \(\dfrac{dy}{dx}\) if \(y=(\cos x)^x+\cos^{-1}\sqrt x\).',
  scheme=[(r'\(u=(\cos x)^x\): \(\log u=x\log\cos x\Rightarrow\dfrac{du}{dx}=(\cos x)^x(\log\cos x-x\tan x)\)', 1.5), (r'\(\dfrac d{dx}\cos^{-1}\sqrt x=-\dfrac1{\sqrt{1-x}}\cdot\dfrac1{2\sqrt x}\)', 1), (r'\(\dfrac{dy}{dx}=(\cos x)^x(\log\cos x-x\tan x)-\dfrac1{2\sqrt{x(1-x)}}\)', 0.5)],
  model=r'Logarithmic differentiation for the power; chain rule for the inverse cosine.')
same(R('Q29 (a)'), 'Q27 (a)')
same(R('Q29 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 307, 'parts', 3, r'Find \(\displaystyle\int\sec^3\theta\,d\theta\).',
  scheme=[(r'By parts with \(\sec\theta\cdot\sec^2\theta\): \(I=\sec\theta\tan\theta-\displaystyle\int\sec\theta\tan^2\theta\,d\theta\)', 1), (r'\(\tan^2\theta=\sec^2\theta-1\Rightarrow I=\sec\theta\tan\theta-I+\displaystyle\int\sec\theta\,d\theta\)', 1), (r'\(I=\dfrac12\left(\sec\theta\tan\theta+\log|\sec\theta+\tan\theta|\right)+C\)', 1)],
  model=r'Integrate by parts once; the original integral reappears, so solve for it.')
same(R('Q31 (a)'), 'Q29 (a)')
same(R('Q31 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 312, 'corner-point', 3, r'The feasible region of an LPP has corner points \(O(0,0)\), \(A(0,8)\), \(B(4,10)\), \(C(6,8)\), \(D(6,5)\) and \(E(4,0)\).<br>(i) If \(Z=3x-4y\), find the maximum value of \(Z\).<br>(ii) If \(Z=px+qy\) with \(p,q>0\), find the condition on \(p\) and \(q\) so that the maximum of \(Z\) occurs at both \(B(4,10)\) and \(C(6,8)\).',
  scheme=[(r'(i) \(Z\) at \(O,A,B,C,D,E\): \(0,\ -32,\ -28,\ -14,\ -2,\ 12\)', 1), (r'Maximum \(Z=12\) at \(E(4,0)\)', 0.5), (r'(ii) \(4p+10q=6p+8q\Rightarrow p=q\)', 1.5)],
  model=r'Evaluate \(Z\) at every corner. For a tie at \(B\) and \(C\), set the two values equal.')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
same(R('Q33 (a)'), 'Q32 (a)')
same(R('Q33 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 304, 'linear-system', 5, r'Find \(A^{-1}\) if \(A=\begin{bmatrix}1&2&1\\2&3&-1\\1&0&1\end{bmatrix}\). Hence solve \(x+2y+z=5\), \(2x+3y=1\), \(x-y+z=8\).',
  scheme=[(r'\(|A|=-6\); \(\operatorname{adj}A=\begin{bmatrix}3&-2&-5\\-3&0&3\\-3&2&-1\end{bmatrix}\), \(A^{-1}=-\dfrac16\operatorname{adj}A\)', 2.5), (r'The system has coefficient matrix \(A^{\prime}\): \(A^{\prime}X=B\Rightarrow X=(A^{-1})^{\prime}B\)', 1), (r'\(X=-\dfrac16\begin{bmatrix}3&-3&-3\\-2&0&2\\-5&3&-1\end{bmatrix}\begin{bmatrix}5\\1\\8\end{bmatrix}\): \(x=2,\ y=-1,\ z=5\)', 1.5)],
  model=r'The coefficient matrix of the system is the transpose of \(A\), and \((A^{\prime})^{-1}=(A^{-1})^{\prime}\).')
same(R('Q32 (a)'), 'Q35 (a)')
same(R('Q32 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
