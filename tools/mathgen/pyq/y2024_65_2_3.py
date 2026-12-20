from lib import Paper
P = Paper(2024, '65/2/3')
q, same = P.q, P.same
# Set 3 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 305, 'inverse-trig-derivative', 1, r'If \(y=\cos^{-1}(e^x)\), then \(\dfrac{dy}{dx}\) is',
  [r'\(\dfrac1{\sqrt{e^{-2x}+1}}\)', r'\(-\dfrac1{\sqrt{e^{-2x}+1}}\)', r'\(\dfrac1{\sqrt{e^{-2x}-1}}\)', r'\(-\dfrac1{\sqrt{e^{-2x}-1}}\)'], 'D',
  model=r'\(\dfrac{dy}{dx}=-\dfrac{e^x}{\sqrt{1-e^{2x}}}\). Divide top and bottom by \(e^x\): \(-\dfrac1{\sqrt{e^{-2x}-1}}\).')
q(2, 309, 'order-degree', 1, r'The degree and order of \((y^{\prime\prime})^2+\log(y^{\prime})=x^5\) are, respectively,',
  ['not defined, 5', 'not defined, 2', '5, not defined', '2, 2'], 'B',
  model=r'The highest derivative is \(y^{\prime\prime}\), so the order is 2. The term \(\log(y^{\prime})\) is not a polynomial in the derivatives, so the degree is not defined.')
same(R('Q15'), 'Q3')
same(R('Q16'), 'Q4')
q(5, 303, 'transpose', 1, r'For \(A=\begin{bmatrix}\tan x&1\\-1&\tan x\end{bmatrix}\), \(A+A^{\prime}=2\sqrt3I\). The value of \(x\in\left[0,\dfrac\pi2\right]\) is',
  [r'\(0\)', r'\(\dfrac\pi4\)', r'\(\dfrac\pi3\)', r'\(\dfrac\pi6\)'], 'C',
  model=r'\(A+A^{\prime}=\begin{bmatrix}2\tan x&0\\0&2\tan x\end{bmatrix}=2\sqrt3I\Rightarrow\tan x=\sqrt3\Rightarrow x=\dfrac\pi3\).')
same(R('Q18'), 'Q6')
same(R('Q1'), 'Q7')
same(R('Q2'), 'Q8')
same(R('Q3'), 'Q9')
same(R('Q4'), 'Q10')
same(R('Q5'), 'Q11')
q(12, 307, 'standard', 1, r'An anti-derivative of \(\sqrt{1+\sin2x}\), \(x\in\left[0,\dfrac\pi4\right]\), is',
  [r'\(\cos x+\sin x\)', r'\(-\cos x+\sin x\)', r'\(\cos x-\sin x\)', r'\(-\cos x-\sin x\)'], 'B',
  model=r'\(1+\sin2x=(\sin x+\cos x)^2\), and \(\sin x+\cos x>0\) here, so integrate \(\sin x+\cos x\) to get \(\sin x-\cos x\).')
same(R('Q7'), 'Q13')
same(R('Q8'), 'Q14')
same(R('Q9'), 'Q15')
same(R('Q10'), 'Q16')
same(R('Q11'), 'Q17')
same(R('Q12'), 'Q18')
same(R('Q19'), 'Q19')
q(20, 310, 'dot', 1, r'Assertion (A): \((\vec b\cdot\vec c)\,\vec a\) is a scalar quantity.<br>Reason (R): The dot product of two vectors is a scalar quantity.',
  ans='D', ar=True,
  model=r'\(\vec b\cdot\vec c\) is a scalar, but a scalar times the vector \(\vec a\) is a vector, so A is false. R is true.')

q(21, 306, 'increasing', 2, r'Is \(f(x)=x^2-6x+3\) increasing or decreasing on \([4,6]\)?',
  scheme=[(r'\(f^{\prime}(x)=2x-6\)', 1), (r'For \(x\in[4,6]\), \(f^{\prime}(x)\ge2>0\): \(f\) is (strictly) increasing on \([4,6]\)', 1)],
  model=r'The derivative is positive throughout the interval.')
q('22a', 302, 'principal-value', 2, r'Find \(\sin^{-1}\left(-\dfrac12\right)+\cos^{-1}\left(-\dfrac{\sqrt3}2\right)+\cot^{-1}\left(\tan\dfrac{4\pi}3\right)\).',
  scheme=[(r'\(\sin^{-1}\left(-\dfrac12\right)=-\dfrac\pi6\), \(\cos^{-1}\left(-\dfrac{\sqrt3}2\right)=\dfrac{5\pi}6\)', 1), (r'\(\tan\dfrac{4\pi}3=\sqrt3\), \(\cot^{-1}\sqrt3=\dfrac\pi6\); total \(=\dfrac{5\pi}6\)', 1)],
  model=r'Use the principal branches: \(-\dfrac\pi6+\dfrac{5\pi}6+\dfrac\pi6=\dfrac{5\pi}6\).')
q('22b', 302, 'domain-range', 2, r'Find the domain of \(f(x)=\cos^{-1}(1-x^2)\). Also find its range.',
  scheme=[(r'\(-1\le1-x^2\le1\Rightarrow0\le x^2\le2\Rightarrow x\in[-\sqrt2,\sqrt2]\)', 1), (r'\(1-x^2\) takes every value in \([-1,1]\), so the range is \([0,\pi]\)', 1)],
  model=r'The argument of \(\cos^{-1}\) must lie in \([-1,1]\); it covers that whole interval, so the range is the full principal range.')
same(R('Q22 (a)'), 'Q23 (a)')
same(R('Q22 (b) (OR)'), 'Q23 (b) (OR)')
same(R('Q23'), 'Q24')
same(R('Q24'), 'Q25')
same(R('Q30'), 'Q26')
q(27, 307, 'parts', 3, r'Find \(\displaystyle\int x^2\log(x^2-1)\,dx\).',
  scheme=[(r'By parts: \(\dfrac{x^3}3\log(x^2-1)-\dfrac23\displaystyle\int\frac{x^4}{x^2-1}dx\)', 1), (r'\(\dfrac{x^4}{x^2-1}=x^2+1+\dfrac1{x^2-1}\)', 1), (r'\(=\dfrac{x^3}3\log(x^2-1)-\dfrac{2x^3}9-\dfrac{2x}3-\dfrac13\log\left|\dfrac{x-1}{x+1}\right|+C\)', 1)],
  model=r'Take \(\log(x^2-1)\) as the first function; the leftover rational integral splits by long division.')
q('28a', 305, 'second-derivative', 3, r'If \(y=(\log x)^2\), prove that \(x^2y^{\prime\prime}+xy^{\prime}=2\).',
  scheme=[(r'\(y^{\prime}=\dfrac{2\log x}x\Rightarrow xy^{\prime}=2\log x\)', 1), (r'Differentiate again: \(y^{\prime}+xy^{\prime\prime}=\dfrac2x\)', 1.5), (r'Multiply by \(x\): \(x^2y^{\prime\prime}+xy^{\prime}=2\)', 0.5)],
  model=r'Clear the denominator first (\(xy^{\prime}=2\log x\)), then differentiate once more.')
q('28b', 305, 'chain', 3, r'If \(y=\sin(\tan^{-1}e^x)\), find \(\dfrac{dy}{dx}\) at \(x=0\).',
  scheme=[(r'\(\dfrac{dy}{dx}=\cos(\tan^{-1}e^x)\cdot\dfrac{e^x}{1+e^{2x}}\)', 2), (r'At \(x=0\): \(\cos\dfrac\pi4\cdot\dfrac12=\dfrac1{2\sqrt2}\)', 1)],
  model=r'Chain rule twice; at \(x=0\), \(\tan^{-1}1=\dfrac\pi4\).')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q28 (a)'), 'Q30 (a)')
same(R('Q28 (b) (OR)'), 'Q30 (b) (OR)')
same(R('Q29'), 'Q31')
same(R('Q35'), 'Q32')
q('33a', 301, 'function-types', 5, r'Show that \(f:\mathbb R\to\mathbb R\), \(f(x)=x^2+x+1\), is neither one-one nor onto. Also find all \(x\) with \(f(x)=3\).',
  scheme=[(r'\(f(0)=f(-1)=1\) with \(0\ne-1\): not one-one', 2), (r'\(f(x)=\left(x+\dfrac12\right)^2+\dfrac34\ge\dfrac34\): e.g. \(0\) has no pre-image, so not onto', 2), (r'\(x^2+x-2=0\Rightarrow x=1\) or \(x=-2\)', 1)],
  model=r'Find two inputs with the same output, then complete the square to see the range is only \(\left[\frac34,\infty\right)\).')
q('33b', 301, 'equivalence', 5, r'On \(\mathbb N\times\mathbb N\) define \((a,b)\,R\,(c,d)\iff\dfrac ac=\dfrac bd\). Show that \(R\) is an equivalence relation.',
  scheme=[(r'Reflexive: \(\dfrac aa=\dfrac bb\), so \((a,b)R(a,b)\)', 1), (r'Symmetric: \(\dfrac ac=\dfrac bd\Rightarrow\dfrac ca=\dfrac db\)', 1.5), (r'Transitive: \(ad=bc\) and \(cf=de\Rightarrow\dfrac ab=\dfrac cd=\dfrac ef\Rightarrow af=be\), i.e. \(\dfrac ae=\dfrac bf\)', 2.5)],
  model=r'Rewrite the condition as \(ad=bc\), i.e. \(\dfrac ab=\dfrac cd\); then all three properties follow from equality of ratios.')
q(34, 311, 'line', 5, r'The vertices of \(\triangle ABC\) are \(A(1,1,0)\), \(B(1,2,1)\) and \(C(-2,2,-1)\). Find the equations of the medians through \(A\) and \(B\), and use them to find the centroid.',
  scheme=[(r'Mid-point of \(BC\): \(D\left(-\dfrac12,2,0\right)\); median \(AD\): \(\dfrac{x-1}{-3}=\dfrac{y-1}2=\dfrac z0\)', 2), (r'Mid-point of \(AC\): \(E\left(-\dfrac12,\dfrac32,-\dfrac12\right)\); median \(BE\): \(\dfrac{x-1}3=\dfrac{y-2}1=\dfrac{z-1}3\)', 1.5), (r'Solve \((1-3s,1+2s,0)=(1+3t,2+t,1+3t)\): \(t=-\dfrac13\), \(s=\dfrac13\); centroid \(\left(0,\dfrac53,0\right)\)', 1.5)],
  model=r'Each median joins a vertex to the mid-point of the opposite side; the two medians meet at the centroid.')
same(R('Q34 (a)'), 'Q35 (a)')
same(R('Q34 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
