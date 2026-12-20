from lib import Paper
P = Paper(2025, '65/1/2')
q, same = P.q, P.same
# Set 2 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

same(R('Q7'), 'Q1')
q(2, 310, 'basics', 1, r'\(\vec\alpha=\hat i-4\hat j+9\hat k\) and \(\vec\beta=2\hat i-8\hat j+\lambda\hat k\) are parallel. Then \(\lambda=\)',
  ['−18', '18', r'\(-\dfrac{34}9\)', r'\(\dfrac{34}9\)'], 'B',
  model=r'Parallel vectors have proportional components: \(\dfrac21=\dfrac{-8}{-4}=\dfrac\lambda9\), so \(\lambda=18\).')
q(3, 307, 'standard', 1, r'\(\displaystyle\int\frac{1-2\sin x}{\cos^2x}\,dx=\)',
  [r'\(\tan x-2\sec x+C\)', r'\(-\tan x+2\sec x+C\)', r'\(-\tan x-2\sec x+C\)', r'\(\tan x+2\sec x+C\)'], 'A',
  model=r'Split: \(\displaystyle\int(\sec^2x-2\sec x\tan x)\,dx=\tan x-2\sec x+C\).')
same(R('Q11'), 'Q4')
same(R('Q18'), 'Q5')
q(6, 304, 'properties', 1, r'\(A\) is a square matrix of order 3 with \(\det A=9\). Then \(\det(9A^{-1})=\)',
  ['9', r'\(9^2\)', r'\(9^3\)', r'\(9^4\)'], 'B',
  model=r'\(\det(9A^{-1})=9^3\det(A^{-1})=9^3\cdot\dfrac19=9^2\).')
same(R('Q5'), 'Q7')
same(R('Q4'), 'Q8')
q(9, 303, 'operations', 1, r'\(A\) is an \(m\times n\) matrix, and \(B\) is a matrix for which both \(A^TB\) and \(BA^T\) are defined. The order of \(B\) is',
  [r'\(m\times m\)', r'\(n\times n\)', r'\(m\times n\)', r'\(n\times m\)'], 'C',
  model=r'\(A^T\) is \(n\times m\). \(A^TB\) needs \(B\) to have \(m\) rows; \(BA^T\) needs \(B\) to have \(n\) columns. So \(B\) is \(m\times n\).')
same(R('Q16'), 'Q10')
same(R('Q1'), 'Q11')
q(12, 309, 'linear', 1, r'The integrating factor of \(\dfrac{dy}{dx}+y=\dfrac{1+y}x\) is',
  [r'\(xe^x\)', r'\(\dfrac{e^x}x\)', r'\(\dfrac x{e^x}\)', r'\(xe^{1/x}\)'], 'B',
  model=r'Rewrite as \(\dfrac{dy}{dx}+\left(1-\dfrac1x\right)y=\dfrac1x\). IF \(=e^{\int(1-1/x)\,dx}=e^{x-\log x}=\dfrac{e^x}x\).')
q(13, 303, 'operations', 1, r'\(A=[a_{ij}]\) is a square matrix of order 3 with \(a_{ij}=j-2i\). Which is true?',
  [r'\(a_{12}>0\)', r'every \(a_{ij}<0\)', r'\(a_{13}+a_{31}=-6\)', r'\(a_{23}>a_{32}\)'], 'D',
  model=r'\(a_{12}=0\), \(a_{13}=1\), \(a_{31}=-5\) (sum \(-4\)), \(a_{23}=-1\) and \(a_{32}=-4\). Only \(a_{23}>a_{32}\) holds.')
same(R('Q8'), 'Q14')
same(R('Q10'), 'Q15')
same(R('Q15'), 'Q16')
same(R('Q14'), 'Q17')
same(R('Q17'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
same(R('Q25 (a)'), 'Q21 (a)')
same(R('Q25 (b) (OR)'), 'Q21 (b) (OR)')
q(22, 306, 'increasing', 2, r'Find the values of \(a\) for which \(f(x)=x^2-2ax+b\) is increasing for \(x>0\).',
  scheme=[(r"\(f^{\prime}(x)=2x-2a\)", 1), (r"\(f^{\prime}(x)>0\) for every \(x>0\) needs \(x>a\) for all \(x>0\), so \(a\le0\), i.e. \(a\in(-\infty,0]\)", 1)],
  model=r"\(f^{\prime}(x)=2(x-a)\). This is positive for every \(x>0\) exactly when \(a\le0\).")
same(R('Q21 (a)'), 'Q23 (a)')
same(R('Q21 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 302, 'principal-value', 2, r'Evaluate \(\sin^{-1}\left(\sin\dfrac{3\pi}5\right)\).',
  scheme=[(r'\(\dfrac{3\pi}5\notin\left[-\dfrac\pi2,\dfrac\pi2\right]\); write \(\sin\dfrac{3\pi}5=\sin\left(\pi-\dfrac{3\pi}5\right)=\sin\dfrac{2\pi}5\)', 1), (r'\(\sin^{-1}\left(\sin\dfrac{2\pi}5\right)=\dfrac{2\pi}5\)', 1)],
  model=r'The principal branch of \(\sin^{-1}\) is \(\left[-\dfrac\pi2,\dfrac\pi2\right]\). Since \(\sin\dfrac{3\pi}5=\sin\dfrac{2\pi}5\), the value is \(\dfrac{2\pi}5\).')
same(R('Q23'), 'Q25')
same(R('Q29 (a)'), 'Q26 (a)')
same(R('Q29 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 312, 'corner-point', 3, r'Solve graphically: maximise \(Z=20x+30y\) subject to \(x+y\le80\), \(2x+3y\ge100\), \(x\ge14\), \(y\ge14\).',
  scheme=[(r'Feasible region drawn; corner points \((14,24)\), \((29,14)\), \((66,14)\), \((14,66)\)', 1.5), (r'\(Z\): 1000, 1000, 1740, 2260', 1), (r'Maximum \(Z=2260\) at \((14,66)\)', 0.5)],
  model=r'The region is bounded. Evaluating \(Z\) at the four corners gives the largest value 2260 at \(x=14\), \(y=66\).')
q(28, 306, 'rate', 3, r'The area of a growing rectangle increases at 48 cm²/s, and its length always equals the square of its breadth. How fast is the length increasing when the breadth is 4.5 cm?',
  scheme=[(r'Breadth \(b\), length \(l=b^2\), area \(A=b^3\); equivalently \(A=l^{3/2}\)', 1), (r'\(\dfrac{dA}{dt}=\dfrac32l^{1/2}\dfrac{dl}{dt}=\dfrac32b\dfrac{dl}{dt}\)', 1), (r'\(48=\dfrac32(4.5)\dfrac{dl}{dt}\Rightarrow\dfrac{dl}{dt}=\dfrac{64}9\) cm/s', 1)],
  model=r'With \(A=l^{3/2}\) and \(\sqrt l=b=4.5\): \(48=\dfrac32\times4.5\times\dfrac{dl}{dt}\), so the length grows at \(\dfrac{64}9\approx7.11\) cm/s.')
same(R('Q30 (a)'), 'Q29 (a)')
same(R('Q30 (b) (OR)'), 'Q29 (b) (OR)')
q('30a', 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{\cos2x}{(\sin x+\cos x)^2}\,dx\).',
  scheme=[(r'\(\cos2x=(\cos x-\sin x)(\cos x+\sin x)\)', 1), (r'Integrand \(=\dfrac{\cos x-\sin x}{\sin x+\cos x}\); put \(t=\sin x+\cos x\)', 1), (r'\(=\log|\sin x+\cos x|+C\)', 1)],
  model=r'After cancelling one factor of \(\sin x+\cos x\), the numerator is the derivative of the denominator, so the answer is \(\log|\sin x+\cos x|+C\).')
q('30b', 307, 'properties', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}\frac{5\sin x+3\cos x}{\sin x+\cos x}\,dx\).',
  scheme=[(r'\(5\sin x+3\cos x=4(\sin x+\cos x)+(\sin x-\cos x)\)', 1), (r'\(I=\displaystyle\int_0^{\pi/2}4\,dx+\int_0^{\pi/2}\frac{\sin x-\cos x}{\sin x+\cos x}\,dx=2\pi-\left[\log|\sin x+\cos x|\right]_0^{\pi/2}\)', 1), (r'\(=2\pi-(\log1-\log1)=2\pi\)', 1)],
  model=r'Split the numerator into a multiple of the denominator plus its derivative (up to sign). The log term is 0 at both limits, so \(I=2\pi\). (Or use \(x\to\dfrac\pi2-x\) and add: \(2I=8\cdot\dfrac\pi2\).)')
same(R('Q31'), 'Q31')
q('32a', 305, 'inverse-trig-derivative', 5, r'Differentiate \(\tan^{-1}\dfrac{\sqrt{1-x^2}}x\) with respect to \(\cos^{-1}\left(2x\sqrt{1-x^2}\right)\), \(x\in\left(\dfrac1{\sqrt2},1\right)\).',
  scheme=[(r'Put \(x=\cos\theta\), \(\theta\in\left(0,\dfrac\pi4\right)\)', 1), (r'\(u=\tan^{-1}(\tan\theta)=\theta\)', 1), (r'\(v=\cos^{-1}(\sin2\theta)=\cos^{-1}\left(\cos\left(\dfrac\pi2-2\theta\right)\right)=\dfrac\pi2-2\theta\)', 1.5), (r'\(\dfrac{du}{dv}=\dfrac{d\theta}{-2\,d\theta}=-\dfrac12\)', 1.5)],
  model=r'With \(x=\cos\theta\): \(u=\theta\) and \(v=\dfrac\pi2-2\theta\) (valid because \(\dfrac\pi2-2\theta\in\left(0,\dfrac\pi2\right)\)). So \(\dfrac{du}{dv}=-\dfrac12\).')
q('32b', 305, 'log-diff', 5, r'Find \(\dfrac{dy}{dx}\) if \(y=x^{\tan x}+\dfrac{\sqrt{x^2+1}}2\).',
  scheme=[(r'Let \(u=x^{\tan x}\): \(\log u=\tan x\log x\)', 1), (r'\(\dfrac1u\dfrac{du}{dx}=\sec^2x\log x+\dfrac{\tan x}x\)', 2), (r'\(\dfrac{d}{dx}\dfrac{\sqrt{x^2+1}}2=\dfrac x{2\sqrt{x^2+1}}\)', 1), (r'\(\dfrac{dy}{dx}=x^{\tan x}\left(\sec^2x\log x+\dfrac{\tan x}x\right)+\dfrac x{2\sqrt{x^2+1}}\)', 1)],
  model=r'Differentiate the power term by taking logs, and the root term by the chain rule, then add.')
same(R('Q33'), 'Q33')
same(R('Q35'), 'Q34')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
