from lib import Paper
P = Paper(2026, '65/5/2')
q, same = P.q, P.same
# Set 2 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

q(1, 303, 'equality', 1, r"\(A=\begin{bmatrix}\sin\theta&\cos\theta\\-\cos\theta&\sin\theta\end{bmatrix}\) and \(A+A'=I\). Find \(\theta\).",
  ['0', r'\(\dfrac\pi6\)', r'\(\dfrac\pi3\)', r'\(\pi\)'], 'B',
  model=r"\(A+A'=\begin{bmatrix}2\sin\theta&0\\0&2\sin\theta\end{bmatrix}=I\), so \(\sin\theta=\dfrac12\): \(\theta=\dfrac\pi6\).")
q(2, 303, 'transpose', 1, r"\(A\) is symmetric and \(B\) is any matrix of the same order. Then \(BAB'\) is",
  ['skew-symmetric', 'the identity matrix', 'symmetric', 'the zero matrix'], 'C',
  model=r"\((BAB')'=(B')'A'B'=BAB'\), using \(A'=A\).")
same(R('Q4'), 'Q3')
same(R('Q3'), 'Q4')
same(R('Q6'), 'Q5')
same(R('Q5'), 'Q6')
same(R('Q9'), 'Q7')
same(R('Q7'), 'Q8')
same(R('Q8'), 'Q9')
q(10, 307, 'standard', 1, r'\(\displaystyle\int\sqrt{\frac{1-\cos2x}{1+\cos2x}}\,dx=\) (where \(\tan x>0\))',
  [r'\(\log|\sec^2x|+C\)', r'\(\log|\cos x|+C\)', r'\(\log|1+\cos2x|+C\)', r'\(\log|\sec x|+C\)'], 'D',
  model=r'\(\dfrac{1-\cos2x}{1+\cos2x}=\tan^2x\), so the integrand is \(\tan x\) and the integral is \(\log|\sec x|+C\).')
q(11, 307, 'definite', 1, r'\(\displaystyle\int_0^1\frac{dx}{3x-4}=\)',
  [r'\(\dfrac13\log4\)', r'\(-\dfrac13\log4\)', r'\(\log(-4)\)', r'\(\log4\)'], 'B',
  model=r'\(\dfrac13\left[\log|3x-4|\right]_0^1=\dfrac13(\log1-\log4)=-\dfrac13\log4\).')
same(R('Q14'), 'Q12')
q(13, 309, 'order-degree', 1, r'Find the order and degree of \(\dfrac{d^2y}{dx^2}=1-\left(\dfrac{d^3y}{dx^3}\right)^2\).',
  ['order 3, degree 3', 'order 2, degree 2', 'order 3, degree 2', 'order 2, degree 1'], 'C',
  model=r'The highest derivative is the third (order 3), and it appears squared (degree 2).')
same(R('Q12'), 'Q14')
same(R('Q16'), 'Q15')
same(R('Q15'), 'Q16')
q(17, 313, 'conditional', 1, r'\(3P(A)=P(B)=\dfrac35\) and \(P(A|B)=\dfrac23\). Then \(P(A\cup B)=\)',
  [r'\(\dfrac35\)', r'\(\dfrac15\)', r'\(\dfrac2{15}\)', r'\(\dfrac25\)'], 'D',
  model=r'\(P(A)=\dfrac15\), \(P(B)=\dfrac35\), \(P(A\cap B)=P(A|B)P(B)=\dfrac25\). So \(P(A\cup B)=\dfrac15+\dfrac35-\dfrac25=\dfrac25\).')
same(R('Q17'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')

q(21, 302, 'principal-value', 2, r'Evaluate \(\sin\left[\cos^{-1}\left(\cos\dfrac{7\pi}6\right)\right]\).',
  scheme=[(r'\(\cos\dfrac{7\pi}6=-\dfrac{\sqrt3}2\), and \(\cos^{-1}\left(-\dfrac{\sqrt3}2\right)=\dfrac{5\pi}6\) (not \(\dfrac{7\pi}6\), which is outside \([0,\pi]\))', 1), (r'\(\sin\dfrac{5\pi}6=\dfrac12\)', 1)],
  model=r'\(\cos^{-1}(\cos\theta)=\theta\) only for \(\theta\in[0,\pi]\). Here \(\cos\dfrac{7\pi}6=\cos\dfrac{5\pi}6\), so the value is \(\sin\dfrac{5\pi}6=\dfrac12\).')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'increasing', 2, r'Find the interval(s) on which \(f(x)=5x^{3/2}-3x^{5/2}\), \(x>0\), is increasing.',
  scheme=[(r'\(f^{\prime}(x)=\dfrac{15}2x^{1/2}-\dfrac{15}2x^{3/2}=\dfrac{15}2\sqrt x(1-x)\)', 1), (r'\(f^{\prime}>0\iff0<x<1\): increasing on \((0,1)\)', 1)],
  model=r'For \(x>0\), \(\sqrt x>0\), so the sign of \(f^{\prime}\) is that of \(1-x\). \(f\) increases on \((0,1)\) and decreases on \((1,\infty)\).')
same(R('Q25'), 'Q24')
same(R('Q22 (a)'), 'Q25 (a)')
same(R('Q22 (b) (OR)'), 'Q25 (b) (OR)')

q(26, 306, 'rate', 3, r'A thin wire ring is heated so that the area it encloses increases at a constant rate. Show that the rate of change of its circumference varies inversely as its radius.',
  scheme=[(r'\(A=\pi r^2\), \(\dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}=k\) (constant)', 1), (r'\(\dfrac{dr}{dt}=\dfrac k{2\pi r}\)', 1), (r'\(C=2\pi r\Rightarrow\dfrac{dC}{dt}=2\pi\dfrac{dr}{dt}=\dfrac kr\propto\dfrac1r\)', 1)],
  model=r'From the constant area rate, \(\dfrac{dr}{dt}=\dfrac k{2\pi r}\). Then \(\dfrac{dC}{dt}=\dfrac kr\), which is inversely proportional to \(r\).')
same(R('Q29'), 'Q27')
q(28, 309, 'linear', 3, r'Solve \(y\,dx+(x-y^3)\,dy=0\).',
  scheme=[(r'\(\dfrac{dx}{dy}+\dfrac xy=y^2\): linear in \(x\)', 1), (r'IF \(=e^{\int\frac{dy}y}=y\)', 1), (r'\(xy=\displaystyle\int y^3\,dy=\frac{y^4}4+C\)', 1)],
  model=r'Treat \(x\) as the dependent variable. With integrating factor \(y\): \(\dfrac{d}{dy}(xy)=y^3\), so \(xy=\dfrac{y^4}4+C\).')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q31 (a)'), 'Q30 (a)')
same(R('Q31 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')

q(32, 304, 'linear-system', 5, r'A farmer buys fertilisers \(A\), \(B\), \(C\). 1 kg each of \(A\) and \(C\) with 2 kg of \(B\) costs ₹400. 1 kg each of \(B\) and \(C\) together cost the same as 1 kg of \(A\). 3 kg of \(B\) plus ₹200 equals the cost of 1 kg each of \(A\) and \(C\). Use matrices to find the cost per kg of each.',
  scheme=[(r'\(x+2y+z=400\), \(-x+y+z=0\), \(x-3y+z=200\) (\(x,y,z\) = cost per kg of \(A,B,C\))', 1), (r'\(|M|=10\ne0\); \(\operatorname{adj}M\) found', 2), (r'\(X=M^{-1}B\): \(x=180\), \(y=40\), \(z=140\)', 2)],
  model=r'With \(M=\begin{bmatrix}1&2&1\\-1&1&1\\1&-3&1\end{bmatrix}\), \(|M|=10\) and \(X=\dfrac1{10}(\operatorname{adj}M)\begin{bmatrix}400\\0\\200\end{bmatrix}\). Costs: \(A\) ₹180, \(B\) ₹40, \(C\) ₹140 per kg.')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 308, 'area-curve', 5, r'Sketch the curve \(\{(x,y):9x^2+16y^2=144\}\) and find the area it encloses, using integration.',
  scheme=[(r'Ellipse \(\dfrac{x^2}{16}+\dfrac{y^2}9=1\) sketched', 1), (r'Area \(=4\displaystyle\int_0^4\frac34\sqrt{16-x^2}\,dx\)', 1.5), (r'\(=3\left[\dfrac x2\sqrt{16-x^2}+8\sin^{-1}\dfrac x4\right]_0^4\)', 1.5), (r'\(=12\pi\) square units', 1)],
  model=r'By symmetry, four times the first-quadrant area: \(3\displaystyle\int_0^4\sqrt{16-x^2}\,dx=3\cdot4\pi=12\pi\) (in general \(\pi ab\) with \(a=4\), \(b=3\)).')
same(R('Q33 (a)'), 'Q35 (a)')
same(R('Q33 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
