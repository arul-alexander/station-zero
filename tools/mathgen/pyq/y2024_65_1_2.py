from lib import Paper
P = Paper(2024, '65/1/2')
q, same = P.q, P.same
# Set 2 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

same(R('Q7'), 'Q1')
q(2, 309, 'linear', 1, r'The integrating factor of \(x\dfrac{dy}{dx}-y=x^4-3x\) is',
  [r'\(x\)', r'\(-x\)', r'\(x^{-1}\)', r'\(\log(x^{-1})\)'], 'C',
  model=r'Standard form \(\dfrac{dy}{dx}-\dfrac yx=x^3-3\), so \(P=-\dfrac1x\) and I.F. \(=e^{-\log x}=x^{-1}\).')
same(R('Q9'), 'Q3')
same(R('Q10'), 'Q4')
same(R('Q11'), 'Q5')
q(6, 304, 'value', 1, r'For the matrix \(\begin{bmatrix}2&-3&5\\6&0&4\\1&5&-7\end{bmatrix}\), \(a_{ij}\) is an element and \(A_{ij}\) its cofactor. The value of \(a_{11}A_{21}+a_{12}A_{22}+a_{13}A_{23}\) is',
  [r'\(0\)', r'\(-28\)', r'\(114\)', r'\(-114\)'], 'A',
  model=r'Elements of row 1 multiplied by the cofactors of a different row (row 2) always sum to \(0\).')
same(R('Q13'), 'Q7')
same(R('Q14'), 'Q8')
same(R('Q15'), 'Q9')
same(R('Q16'), 'Q10')
same(R('Q17'), 'Q11')
same(R('Q18'), 'Q12')
q(13, 301, 'equivalence', 1, r'On \(A=\{x\in\mathbb Z:0\le x\le10\}\), the relation \(R=\{(x,y):x=y\}\) is an equivalence relation. How many equivalence classes does it have?',
  [r'\(1\)', r'\(2\)', r'\(10\)', r'\(11\)'], 'D',
  model=r'Each element is related only to itself, so every class is a single element: \(11\) classes for the 11 elements \(0,1,\dots,10\).')
same(R('Q2'), 'Q14')
q(15, 305, 'continuity', 1, r'At how many points in \(0<x<3\) is \(f(x)=[x]\) (greatest integer function) not differentiable?',
  [r'\(1\)', r'\(2\)', r'\(3\)', r'\(4\)'], 'B',
  model=r'\([x]\) jumps at every integer. Inside \((0,3)\) these are \(x=1\) and \(x=2\): two points.')
same(R('Q4'), 'Q16')
same(R('Q5'), 'Q17')
q(18, 307, 'definite', 1, r'If \(\displaystyle\int_0^a\frac{dx}{4+x^2}=\frac\pi6\), then \(a\) is',
  [r'\(\dfrac{\sqrt3}2\)', r'\(2\sqrt3\)', r'\(\sqrt3\)', r'\(\dfrac1{\sqrt3}\)'], 'B',
  model=r'\(\dfrac12\tan^{-1}\dfrac a2=\dfrac\pi6\Rightarrow\dfrac a2=\tan\dfrac\pi3=\sqrt3\Rightarrow a=2\sqrt3\).')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')

same(R('Q23 (a)'), 'Q21 (a)')
same(R('Q23 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24'), 'Q22')
same(R('Q25'), 'Q23')
q('24a', 305, 'implicit', 2, r'If \(y=\sqrt{\cos x+y}\), prove that \(\dfrac{dy}{dx}=\dfrac{\sin x}{1-2y}\).',
  scheme=[(r'Square: \(y^2=\cos x+y\); differentiate: \(2y\dfrac{dy}{dx}=-\sin x+\dfrac{dy}{dx}\)', 1), (r'\((2y-1)\dfrac{dy}{dx}=-\sin x\Rightarrow\dfrac{dy}{dx}=\dfrac{\sin x}{1-2y}\)', 1)],
  model=r'Square both sides first, then differentiate implicitly and collect the \(\dfrac{dy}{dx}\) terms.')
q('24b', 305, 'continuity', 2, r'Show that \(f(x)=|x|^3\) is differentiable at every point of its domain.',
  scheme=[(r'\(f(x)=x^3\) for \(x\ge0\), \(-x^3\) for \(x<0\): polynomials, so differentiable for \(x\ne0\)', 0.5), (r'At \(0\): \(\displaystyle\lim_{h\to0^+}\frac{h^3}h=0\), \(\displaystyle\lim_{h\to0^-}\frac{-h^3}h=0\)', 1), (r'Equal, so \(f\) is differentiable at \(0\) too (\(f^{\prime}(x)=3x|x|\))', 0.5)],
  model=r'Away from 0 each piece is a polynomial; at 0 both one-sided derivatives are 0.')
q(25, 306, 'absolute-extrema', 2, r'Find the absolute maximum and minimum values of \(f(x)=12x^{4/3}-6x^{1/3}\), \(x\in[0,1]\).',
  scheme=[(r'\(f^{\prime}(x)=16x^{1/3}-2x^{-2/3}=\dfrac{2(8x-1)}{x^{2/3}}=0\Rightarrow x=\dfrac18\)', 1), (r'\(f(0)=0\), \(f\left(\dfrac18\right)=-\dfrac94\), \(f(1)=6\): max \(6\) at \(x=1\), min \(-\dfrac94\) at \(x=\dfrac18\)', 1)],
  model=r'Check the critical point \(x=\tfrac18\) and the end points \(0\) and \(1\).')
same(R('Q28 (a)'), 'Q26 (a)')
same(R('Q28 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 309, 'homogeneous', 3, r'Find the general solution of \(\dfrac{dy}{dx}=\dfrac{x^2+y^2}{2xy}\).',
  scheme=[(r'Homogeneous: put \(y=vx\): \(v+x\dfrac{dv}{dx}=\dfrac{1+v^2}{2v}\Rightarrow x\dfrac{dv}{dx}=\dfrac{1-v^2}{2v}\)', 1), (r'\(\displaystyle\int\frac{2v\,dv}{1-v^2}=\int\frac{dx}x\Rightarrow-\log|1-v^2|=\log|x|+c\)', 1), (r'\(x(1-v^2)=C\Rightarrow x^2-y^2=Cx\)', 1)],
  model=r'Substitute \(y=vx\), separate, integrate and return to \(x,y\): \(x^2-y^2=Cx\).')
q(28, 312, 'corner-point', 3, r'Solve graphically: maximise \(z=5x+4y\) subject to \(x+2y\ge4\), \(3x+y\le6\), \(x+y\le4\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,2)\), \(\left(\dfrac85,\dfrac65\right)\), \((1,3)\), \((0,4)\)', 1.5), (r'\(z=8,\ \dfrac{64}5,\ 17,\ 16\)', 1), (r'Maximum \(z=17\) at \((1,3)\)', 0.5)],
  model=r'The region is bounded; evaluate \(z\) at its four corners. \(3x+y=6\) meets \(x+y=4\) at \((1,3)\), which gives the maximum 17.')
same(R('Q31'), 'Q29')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q27 (a)'), 'Q31 (a)')
same(R('Q27 (b) (OR)'), 'Q31 (b) (OR)')
q('32a', 307, 'definite', 5, r'Evaluate \(\displaystyle\int_0^{\pi/2}e^x\left(\frac{1+\sin x}{1+\cos x}\right)dx\).',
  scheme=[(r'\(\dfrac{1+\sin x}{1+\cos x}=\dfrac{1+2\sin\frac x2\cos\frac x2}{2\cos^2\frac x2}=\tan\dfrac x2+\dfrac12\sec^2\dfrac x2\)', 2), (r'Form \(e^x(f+f^{\prime})\) with \(f=\tan\dfrac x2\): integral \(=e^x\tan\dfrac x2\)', 2), (r'\(\left[e^x\tan\dfrac x2\right]_0^{\pi/2}=e^{\pi/2}\)', 1)],
  model=r'Rewrite the bracket as \(f+f^{\prime}\) with \(f=\tan\frac x2\); then \(\int e^x(f+f^{\prime})dx=e^xf\).')
q('32b', 307, 'definite', 5, r'Find \(\displaystyle\int_{\pi/6}^{\pi/3}\frac{\sin x+\cos x}{\sqrt{\sin2x}}\,dx\).',
  scheme=[(r'Put \(t=\sin x-\cos x\): \(dt=(\cos x+\sin x)dx\), \(\sin2x=1-t^2\)', 2), (r'Limits \(t=\dfrac{1-\sqrt3}2\) to \(\dfrac{\sqrt3-1}2\); \(\displaystyle\int\frac{dt}{\sqrt{1-t^2}}=\sin^{-1}t\)', 2), (r'\(=2\sin^{-1}\left(\dfrac{\sqrt3-1}2\right)\)', 1)],
  model=r'The numerator is the derivative of \(\sin x-\cos x\), and \(\sin2x=1-(\sin x-\cos x)^2\).')
same(R('Q34'), 'Q33')
q(34, 311, 'line', 5, r'The sides of parallelogram \(ABCD\) lie on the lines<br>\(AB:\ \dfrac{x+1}1=\dfrac{y-2}{-2}=\dfrac{z-1}2\), \(BC:\ \dfrac{x-1}3=\dfrac{y+2}{-5}=\dfrac{z-5}3\),<br>\(CD:\ \dfrac{x-4}1=\dfrac{y+7}{-2}=\dfrac{z-8}2\), \(DA:\ \dfrac{x-2}3=\dfrac{y+3}{-5}=\dfrac{z-4}3\).<br>Find the equation of the diagonal \(BD\).',
  scheme=[(r'\(B=AB\cap BC\): \((-1+s,\,2-2s,\,1+2s)=(1+3t,\,-2-5t,\,5+3t)\Rightarrow s=2,\ t=0\), \(B(1,-2,5)\)', 2), (r'\(D=CD\cap DA\): \((4+s,\,-7-2s,\,8+2s)=(2+3t,\,-3-5t,\,4+3t)\Rightarrow s=-2,\ t=0\), \(D(2,-3,4)\)', 2), (r'\(BD:\ \dfrac{x-1}1=\dfrac{y+2}{-1}=\dfrac{z-5}{-1}\)', 1)],
  model=r'Find vertices \(B\) and \(D\) as intersections of adjacent sides, then write the line through them.')
same(R('Q32 (a)'), 'Q35 (a)')
same(R('Q32 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
