from lib import Paper
P = Paper(2025, '65/5/2')
q, same = P.q, P.same
# Set 2 of series 5: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/5/1', pq)

same(R('Q5'), 'Q1')
same(R('Q7'), 'Q2')
q(3, 303, 'operations', 1, r'\(A\) and \(B\) are square matrices of the same order. Then \((A+B)(A-B)=\)',
  [r'\(A^2-AB+BA-B^2\)', r'\(A^2+AB-BA-B^2\)', r'\(A^2-AB-BA-B^2\)', r'\(A^2-B^2+AB+BA\)'], 'A',
  model=r'Expand keeping the order of each product: \(A\cdot A-A\cdot B+B\cdot A-B\cdot B\). Matrix products need not commute, so \(-AB+BA\) does not cancel.')
same(R('Q6'), 'Q4')
same(R('Q1'), 'Q5')
same(R('Q4'), 'Q6')
same(R('Q2'), 'Q7')
q(8, 303, 'transpose', 1, r'A matrix \(A\) is both symmetric and skew-symmetric. Then \(A\) is a',
  ['diagonal matrix', 'zero matrix', 'non-singular matrix', 'scalar matrix'], 'B',
  model=r'\(A^{T}=A\) and \(A^{T}=-A\) give \(A=-A\), so \(A=O\).')
same(R('Q10'), 'Q9')
same(R('Q13'), 'Q10')
q(11, 307, 'standard', 1, r'\(\displaystyle\int\frac{\cos2x}{\sin^2x\cos^2x}\,dx=\)',
  [r'\(\cot x+\tan x+C\)', r'\(-(\cot x+\tan x)+C\)', r'\(-\cot x+\tan x+C\)', r'\(\cot x-\tan x+C\)'], 'B',
  model=r'\(\dfrac{\cos^2x-\sin^2x}{\sin^2x\cos^2x}=\operatorname{cosec}^2x-\sec^2x\), which integrates to \(-\cot x-\tan x+C\).')
q(12, 307, 'definite', 1, r'If \(\displaystyle\int_0^a\frac{dx}{1+4x^2}=\frac\pi8\), then \(a=\)',
  [r'\(\dfrac14\)', r'\(\dfrac12\)', r'\(\dfrac18\)', '4'], 'B',
  model=r'\(\dfrac12\tan^{-1}(2a)=\dfrac\pi8\Rightarrow\tan^{-1}2a=\dfrac\pi4\Rightarrow a=\dfrac12\).')
same(R('Q9'), 'Q13')
q(14, 309, 'linear', 1, r'The integrating factor of \(\dfrac{dx}{dy}=\dfrac{x\log x}{\frac2x\log x-y}\) is',
  [r'\(\dfrac1{8x}\)', r'\(e\)', r'\(e^{\log x}\)', r'\(\log x\)'], 'D',
  model=r'Invert: \(\dfrac{dy}{dx}+\dfrac y{x\log x}=\dfrac2{x^2}\). IF \(=e^{\int\frac{dx}{x\log x}}=e^{\log(\log x)}=\log x\).')
same(R('Q17'), 'Q15')
same(R('Q18'), 'Q16')
same(R('Q16'), 'Q17')
same(R('Q15'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
q(21, 302, 'domain-range', 2, r'Find the domain of \(\sec^{-1}(2x+1)\).',
  scheme=[(r'\(\sec^{-1}t\) needs \(|t|\ge1\): \(2x+1\le-1\) or \(2x+1\ge1\)', 1), (r'\(x\le-1\) or \(x\ge0\): domain \((-\infty,-1]\cup[0,\infty)\)', 1)],
  model=r'The domain of \(\sec^{-1}\) is \(\mathbb R-(-1,1)\), so \(2x+1\notin(-1,1)\), i.e. \(x\in(-\infty,-1]\cup[0,\infty)\).')
q(22, 306, 'rate', 2, r'The radius of a cylinder decreases at 2 cm/s while its height increases at 3 cm/s. Find the rate of change of its volume when the radius is 4 cm and the height 6 cm.',
  scheme=[(r'\(V=\pi r^2h\Rightarrow\dfrac{dV}{dt}=\pi\left(2rh\dfrac{dr}{dt}+r^2\dfrac{dh}{dt}\right)\)', 1), (r'\(=\pi\left(2\cdot4\cdot6\cdot(-2)+16\cdot3\right)=-48\pi\) cm³/s (volume decreasing at \(48\pi\) cm³/s)', 1)],
  model=r'Product rule on \(\pi r^2h\) with \(\dfrac{dr}{dt}=-2\), \(\dfrac{dh}{dt}=3\) gives \(-96\pi+48\pi=-48\pi\) cm³/s.')
same(R('Q24 (a)'), 'Q23 (a)')
same(R('Q24 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q25'), 'Q24')
same(R('Q23 (a)'), 'Q25 (a)')
same(R('Q23 (b) (OR)'), 'Q25 (b) (OR)')
q(26, 306, 'increasing', 3, r'Show that \(f(x)=\tan^{-1}(\sin x+\cos x)\) is increasing on \(\left[0,\dfrac\pi4\right]\).',
  scheme=[(r"\(f^{\prime}(x)=\dfrac{\cos x-\sin x}{1+(\sin x+\cos x)^2}\)", 1.5), (r"On \(\left[0,\dfrac\pi4\right]\), \(\cos x\ge\sin x\) and the denominator is positive, so \(f^{\prime}(x)\ge0\) (zero only at \(x=\dfrac\pi4\))", 1), (r"Hence \(f\) is increasing on \(\left[0,\dfrac\pi4\right]\)", 0.5)],
  model=r"The derivative has the sign of \(\cos x-\sin x\), which is positive on \(\left[0,\dfrac\pi4\right)\).")
same(R('Q31 (a)'), 'Q27 (a)')
same(R('Q31 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 309, 'homogeneous', 3, r'Find the particular solution of \(\dfrac{dy}{dx}-\dfrac yx+\operatorname{cosec}\left(\dfrac yx\right)=0\), given \(y=0\) when \(x=1\).',
  scheme=[(r'Put \(y=vx\): \(v+x\dfrac{dv}{dx}-v+\operatorname{cosec}v=0\Rightarrow\sin v\,dv=-\dfrac{dx}x\)', 1), (r'\(-\cos v=-\log|x|+C\), i.e. \(\cos\dfrac yx=\log|x|+C\)', 1), (r'\(x=1,y=0\): \(C=1\); \(\cos\left(\dfrac yx\right)=\log|x|+1\)', 1)],
  model=r'The equation is homogeneous; with \(y=vx\) it separates to \(\sin v\,dv=-\dfrac{dx}x\). The condition gives \(C=1\).')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q29'), 'Q30')
same(R('Q30 (a)'), 'Q31 (a)')
same(R('Q30 (b) (OR)'), 'Q31 (b) (OR)')
q(32, 308, 'area-curve', 5, r'Sketch \(y=\sqrt x\). Using integration, find the area bounded by \(y=\sqrt x\), \(x=4\) and the \(x\)-axis in the first quadrant.',
  scheme=[(r'Sketch of \(y=\sqrt x\) and the line \(x=4\)', 1), (r'Area \(=\displaystyle\int_0^4\sqrt x\,dx\)', 2), (r'\(=\left[\dfrac23x^{3/2}\right]_0^4=\dfrac{16}3\) square units', 2)],
  model=r'The region lies under the half-parabola from \(x=0\) to \(x=4\): \(\dfrac23\cdot8=\dfrac{16}3\).')
q(33, 304, 'linear-system', 5, r'₹10,000 is split among three investments paying 10%, 12% and 15% a year. The total annual income is ₹1,310, and the income from the first two together is ₹190 less than the income from the third. Use the matrix method to find each investment.',
  scheme=[(r'\(x+y+z=10000\), \(0.1x+0.12y+0.15z=1310\), \(0.1x+0.12y-0.15z=-190\)', 1), (r'Matrix form \(AX=B\); \(|A|\ne0\) and \(A^{-1}\) found', 2), (r'\(x=2000\), \(y=3000\), \(z=5000\)', 2)],
  model=r'Subtracting the last two equations gives \(0.3z=1500\), so \(z=5000\); then \(x+y=5000\) and \(0.1x+0.12y=560\) give \(x=₹2000\), \(y=₹3000\). The matrix method gives the same values.')
same(R('Q35 (a)'), 'Q34 (a)')
same(R('Q35 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
