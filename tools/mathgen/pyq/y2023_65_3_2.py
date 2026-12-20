from lib import Paper
P = Paper(2023, '65/3/2')
q, same = P.q, P.same
# Set 2 of series 3: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/3/1', pq)

same(R('Q6'), 'Q1')
q(2, 304, 'properties', 1, r'\(A\) is a skew-symmetric matrix of order 3 and \(|A|=x\). Then \((2023)^x\) is',
  [r'\(2023\)', r'\(\dfrac1{2023}\)', r'\((2023)^2\)', r'\(1\)'], 'D',
  model=r'A skew-symmetric matrix of odd order has determinant 0, so \(x=0\) and \(2023^0=1\).')
q(3, 307, 'definite', 1, r'\(\displaystyle\int_0^2\sqrt{4-x^2}\,dx\) equals',
  [r'\(2\log2\)', r'\(-2\log2\)', r'\(\dfrac\pi2\)', r'\(\pi\)'], 'D',
  model=r'It is the area of a quarter circle of radius 2: \(\dfrac14\pi(2)^2=\pi\).')
same(R('Q8'), 'Q4')
same(R('Q9'), 'Q5')
q(6, 311, 'direction', 1, r'\(A(1,2,-1)\) and \(B(3,4,0)\). The direction cosines of \(\overrightarrow{BA}\) are',
  [r'\(-2,-2,-1\)', r'\(-\dfrac23,-\dfrac23,-\dfrac13\)', r'\(2,2,1\)', r'\(\dfrac23,\dfrac23,\dfrac13\)'], 'B',
  model=r'\(\overrightarrow{BA}=(-2,-2,-1)\), length 3, so the direction cosines are \(-\dfrac23,-\dfrac23,-\dfrac13\).')
same(R('Q11'), 'Q7')
same(R('Q12'), 'Q8')
q(9, 311, 'line', 1, r'The point \(P(a,b,0)\) lies on the line \(\dfrac{x+1}2=\dfrac{y+2}3=\dfrac{z+3}4\). Then \((a,b)\) is',
  [r'\((1,2)\)', r'\(\left(\dfrac12,\dfrac23\right)\)', r'\(\left(\dfrac12,\dfrac14\right)\)', r'\((0,0)\)'], 'C',
  model=r'\(z=0\) gives \(\lambda=\dfrac34\); then \(a=-1+\dfrac32=\dfrac12\), \(b=-2+\dfrac94=\dfrac14\).')
q(10, 313, 'conditional', 1, r'For events \(A\) and \(B\), \(P(\bar A)=\dfrac12\), \(P(\bar B)=\dfrac23\) and \(P(A\cap B)=\dfrac14\). Then \(P(\bar A|\bar B)\) is',
  [r'\(\dfrac38\)', r'\(\dfrac89\)', r'\(\dfrac18\)', r'\(\dfrac58\)'], 'D',
  model=r'\(P(A\cup B)=\dfrac12+\dfrac13-\dfrac14=\dfrac7{12}\), so \(P(\bar A\cap\bar B)=\dfrac5{12}\) and \(P(\bar A|\bar B)=\dfrac{5/12}{2/3}=\dfrac58\). The board paper offered \(\dfrac14\) in place of \(\dfrac58\), had no correct option and gave the mark for any attempt; the option is corrected here.')
same(R('Q15'), 'Q11')
same(R('Q16'), 'Q12')
same(R('Q17'), 'Q13')
same(R('Q18'), 'Q14')
q(15, 303, 'transpose', 1, r'If \(A=\begin{bmatrix}1&0\\0&0\end{bmatrix}\) and \(B=\begin{bmatrix}1&1\\0&0\end{bmatrix}\), then \(B^{\prime}A^{\prime}\) is',
  [r'\(\begin{bmatrix}1&1\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\1&0\end{bmatrix}\)', r'\(\begin{bmatrix}1&1\\1&1\end{bmatrix}\)', r'\(\begin{bmatrix}0&0\\0&0\end{bmatrix}\)'], 'B',
  model=r'\(B^{\prime}A^{\prime}=(AB)^{\prime}\) and \(AB=\begin{bmatrix}1&1\\0&0\end{bmatrix}\), so the answer is \(\begin{bmatrix}1&0\\1&0\end{bmatrix}\).')
same(R('Q2'), 'Q16')
same(R('Q3'), 'Q17')
same(R('Q4'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

q(21, 306, 'increasing', 2, r'True or false: there is at least one \(b\in\mathbb R\), \(b\ne0\), for which \(f(x)=\dfrac bx\) is strictly increasing on \(\mathbb R-\{0\}\). Justify.',
  scheme=[(r'\(f^{\prime}(x)=-\dfrac b{x^2}\)', 1), (r'For any \(b<0\), \(f^{\prime}(x)>0\) for all \(x\ne0\): true', 1)],
  model=r'The sign of \(f^{\prime}\) depends only on the sign of \(b\).')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q21'), 'Q24')
q(25, 311, 'line', 2, r'Find \(p\) so that the lines \(\dfrac{x-1}{-2}=\dfrac{y-4}{3p}=\dfrac{z-3}4\) and \(\dfrac{x-2}{4p}=\dfrac{y-5}2=\dfrac{1-z}7\) are perpendicular.',
  scheme=[(r'Direction ratios \(-2,3p,4\) and \(4p,2,-7\)', 1), (r'\(-8p+6p-28=0\Rightarrow p=-14\)', 1)],
  model=r'Write \(\dfrac{1-z}7\) as \(\dfrac{z-1}{-7}\) before reading the direction ratios.')

q(26, 307, 'standard', 3, r'Find \(\displaystyle\int\frac{e^x}{\sqrt{e^{2x}-4e^x-5}}\,dx\).',
  scheme=[(r'Put \(e^x=t\): \(\displaystyle\int\frac{dt}{\sqrt{t^2-4t-5}}\)', 1), (r'\(\displaystyle=\int\frac{dt}{\sqrt{(t-2)^2-3^2}}\)', 1), (r'\(=\log\left|e^x-2+\sqrt{e^{2x}-4e^x-5}\right|+C\)', 1)],
  model=r'Substitute \(t=e^x\) and complete the square.')
same(R('Q29 (a)'), 'Q27 (a)')
same(R('Q29 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=3x+9y\) subject to \(x+y\ge10\), \(x+3y\le60\), \(x\le y\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,10)\), \((5,5)\), \((15,15)\), \((0,20)\)', 1.5), (r'\(z=90,\ 60,\ 180,\ 180\)', 1), (r'Maximum 180 at every point of the segment joining \((15,15)\) and \((0,20)\)', 0.5)],
  model=r'The objective is parallel to \(x+3y=60\), so the maximum is reached along that whole edge.')
same(R('Q31 (a)'), 'Q29 (a)')
same(R('Q31 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 307, 'properties', 3, r'Evaluate \(\displaystyle\int_{-\pi/2}^{\pi/2}\frac{\sin^{100}x}{\sin^{100}x+\cos^{100}x}\,dx\).',
  scheme=[(r'Integrand is even: \(I=2\displaystyle\int_0^{\pi/2}\frac{\sin^{100}x}{\sin^{100}x+\cos^{100}x}dx\)', 1), (r'With \(x\to\frac\pi2-x\), \(\displaystyle\int_0^{\pi/2}=\frac12\cdot\frac\pi2=\frac\pi4\)', 1.5), (r'\(I=\dfrac\pi2\)', 0.5)],
  model=r'Use the even-function property, then \(\int_0^af(x)dx=\int_0^af(a-x)dx\).')

same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 301, 'function-types', 5, r'Prove that \(f:[0,\infty)\to[-5,\infty)\), \(f(x)=4x^2+4x-5\), is both one-one and onto.',
  scheme=[(r'\(f(x_1)=f(x_2)\Rightarrow4(x_1-x_2)(x_1+x_2+1)=0\); \(x_1+x_2+1>0\) so \(x_1=x_2\): one-one', 2.5), (r'For \(y\ge-5\): \(x=\dfrac{-1+\sqrt{y+6}}2\ge0\) and \(f(x)=y\): onto', 2.5)],
  model=r'Write \(f(x)=(2x+1)^2-6\) to solve \(f(x)=y\) quickly.')
same(R('Q33'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
