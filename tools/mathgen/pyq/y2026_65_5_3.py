from lib import Paper
P = Paper(2026, '65/5/3')
q, same = P.q, P.same
# Set 3 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

q(1, 303, 'transpose', 1, r"For a square matrix \(A\) with real entries, \(A+A'\) is symmetric. Which statement is then true?",
  [r"\(A-A'\) can never be skew-symmetric", r"\(A-A'\) is skew-symmetric", r'\(A\) is always symmetric', r'\(A\) is always skew-symmetric'], 'B',
  model=r"\((A-A')'=A'-A=-(A-A')\) for every square matrix, so \(A-A'\) is skew-symmetric. \(A\) itself need not be either.")
q(2, 303, 'operations', 1, r'A square matrix \(B=[b_{ij}]_{m\times m}\) is called a diagonal matrix when',
  [r'\(b_{ij}=0\) for \(i=j\)', r'\(b_{ij}=1\) for \(i=j\)', r'\(b_{ij}=1\) for \(i\ne j\)', r'\(b_{ij}=0\) for \(i\ne j\)'], 'D',
  model=r'Every entry off the main diagonal is zero; the diagonal entries can be anything.')
same(R('Q5'), 'Q3')
same(R('Q6'), 'Q4')
same(R('Q3'), 'Q5')
same(R('Q4'), 'Q6')
same(R('Q17'), 'Q7')
same(P.ref('65/5/2', 'Q17'), 'Q8')
same(R('Q7'), 'Q9')
q(10, 307, 'standard', 1, r'\(\displaystyle\int\sqrt{\frac{1+\cos x}{1-\cos x}}\,dx=\) (where \(\sin\dfrac x2>0\), \(\cos\dfrac x2>0\))',
  [r'\(2\log\left|\sin\dfrac x2\right|+C\)', r'\(\dfrac12\log|\sin2x|+C\)', r'\(\log|1-\cos2x|+C\)', r'\(\log|1+\cos2x|+C\)'], 'A',
  model=r'\(\dfrac{1+\cos x}{1-\cos x}=\dfrac{2\cos^2(x/2)}{2\sin^2(x/2)}=\cot^2\dfrac x2\), so the integral is \(\displaystyle\int\cot\frac x2\,dx=2\log\left|\sin\frac x2\right|+C\).')
q(11, 307, 'definite', 1, r'\(\displaystyle\int_0^1(6x^2-4x+k)\,dx=0\). The value of \(k\) is',
  ['1', '0', '2', '−1'], 'B',
  model=r'\(\left[2x^3-2x^2+kx\right]_0^1=2-2+k=k\), so \(k=0\).')
same(R('Q16'), 'Q12')
q(13, 309, 'order-degree', 1, r'For the differential equation \(y=\left(\dfrac{d^2y}{dx^2}\right)^2-\lambda\dfrac{dy}{dx}\), the order and degree are',
  ['order 2, degree 2', 'order 2, degree 3', 'order 1, degree 2', 'order 2, degree 4'], 'A',
  model=r'The highest derivative is \(\dfrac{d^2y}{dx^2}\) (order 2), and it appears squared in a polynomial equation (degree 2).')
same(R('Q15'), 'Q14')
same(R('Q12'), 'Q15')
same(R('Q14'), 'Q16')
same(R('Q8'), 'Q17')
same(R('Q9'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
q(21, 302, 'principal-value', 2, r'Evaluate \(\tan\left[\cos^{-1}\left(\tan\dfrac{3\pi}4\right)\right]\).',
  scheme=[(r'\(\tan\dfrac{3\pi}4=-1\), and \(\cos^{-1}(-1)=\pi\)', 1), (r'\(\tan\pi=0\)', 1)],
  model=r'Work from the inside out: \(\tan\dfrac{3\pi}4=-1\), the principal value of \(\cos^{-1}(-1)\) is \(\pi\), and \(\tan\pi=0\).')
same(R('Q25'), 'Q22')
same(P.ref('65/4/3', 'Q23'), 'Q23')
same(R('Q22 (a)'), 'Q24 (a)')
same(R('Q22 (b) (OR)'), 'Q24 (b) (OR)')
same(R('Q24 (a)'), 'Q25 (a)')
same(R('Q24 (b) (OR)'), 'Q25 (b) (OR)')
q(26, 306, 'rate', 3, r'A cube-shaped wooden block swells in damp weather so that its volume increases at a constant rate. Show that the rate of change of its surface area varies inversely as the length of its edge.',
  scheme=[(r'\(V=a^3\), \(\dfrac{dV}{dt}=3a^2\dfrac{da}{dt}=k\) (constant)', 1), (r'\(\dfrac{da}{dt}=\dfrac k{3a^2}\)', 1), (r'\(S=6a^2\Rightarrow\dfrac{dS}{dt}=12a\dfrac{da}{dt}=\dfrac{4k}a\propto\dfrac1a\)', 1)],
  model=r'From the constant volume rate, \(\dfrac{da}{dt}=\dfrac k{3a^2}\). Then \(\dfrac{dS}{dt}=\dfrac{4k}a\), which is inversely proportional to the edge \(a\).')
same(R('Q31 (a)'), 'Q27 (a)')
same(R('Q31 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 309, 'linear', 3, r'Solve \((x-\sin y)\,dy+\tan y\,dx=0\).',
  scheme=[(r'\(\dfrac{dx}{dy}+x\cot y=\cos y\): linear in \(x\)', 1), (r'IF \(=e^{\int\cot y\,dy}=\sin y\)', 1), (r'\(x\sin y=\displaystyle\int\sin y\cos y\,dy=\frac{\sin^2y}2+C\)', 1)],
  model=r'Treat \(x\) as the dependent variable: \(\dfrac{dx}{dy}=\dfrac{\sin y-x}{\tan y}=\cos y-x\cot y\). With integrating factor \(\sin y\): \(x\sin y=\dfrac{\sin^2y}2+C\).')
same(R('Q30 (a)'), 'Q29 (a)')
same(R('Q30 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q27 (a)'), 'Q30 (a)')
same(R('Q27 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q29'), 'Q31')
q(32, 304, 'linear-system', 5, r'Three students \(A\), \(B\), \(C\) buy art books, story books and puzzle books. \(A\) buys one of each for ₹21. \(B\) buys 4 art, 3 story and 2 puzzle books for ₹60. \(C\) buys 6 art, 2 story and 3 puzzle books and pays ₹10 more than \(B\). Use the matrix method to find the price of each type of book.',
  scheme=[(r'\(x+y+z=21\), \(4x+3y+2z=60\), \(6x+2y+3z=70\) (\(x,y,z\) = price of art, story, puzzle book)', 1), (r'\(|M|=-5\ne0\); \(\operatorname{adj}M=\begin{bmatrix}5&-1&-1\\0&-3&2\\-10&4&-1\end{bmatrix}\)', 2), (r'\(X=M^{-1}B\): \(x=5\), \(y=8\), \(z=8\)', 2)],
  model=r'With \(M=\begin{bmatrix}1&1&1\\4&3&2\\6&2&3\end{bmatrix}\), \(|M|=-5\) and \(X=-\dfrac15(\operatorname{adj}M)\begin{bmatrix}21\\60\\70\end{bmatrix}\). Art book ₹5, story book ₹8, puzzle book ₹8.')
same(R('Q33 (a)'), 'Q33 (a)')
same(R('Q33 (b) (OR)'), 'Q33 (b) (OR)')
q(34, 308, 'area-curve', 5, r'Sketch the curve \(\left\{(x,y):\dfrac{x^2}{25}+\dfrac{y^2}{25}=1\right\}\) and, using integration, find the area of the minor segment cut off by the line \(x=\dfrac52\).',
  scheme=[(r'Circle \(x^2+y^2=25\) and the line \(x=\dfrac52\) sketched', 1), (r'Area \(=2\displaystyle\int_{5/2}^5\sqrt{25-x^2}\,dx\)', 1.5), (r'\(=2\left[\dfrac x2\sqrt{25-x^2}+\dfrac{25}2\sin^{-1}\dfrac x5\right]_{5/2}^5\)', 1.5), (r'\(=25\left(\dfrac\pi3-\dfrac{\sqrt3}4\right)\) square units', 1)],
  model=r'Twice the area above the axis: \(2\left[\dfrac{25\pi}4-\left(\dfrac{25\sqrt3}8+\dfrac{25\pi}{12}\right)\right]=\dfrac{25\pi}3-\dfrac{25\sqrt3}4\).')
same(R('Q35 (a)'), 'Q35 (a)')
same(R('Q35 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q37'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
