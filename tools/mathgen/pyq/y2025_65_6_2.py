from lib import Paper
P = Paper(2025, '65/6/2')
q, same = P.q, P.same
# Set 2 of series 6: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/6/1', pq)

same(R('Q4'), 'Q1')
q(2, 303, 'transpose', 1, r'\(A=\begin{bmatrix}0&-3&8\\3&0&5\\-8&-5&0\end{bmatrix}\). Then \(A\) is a',
  ['null matrix', 'symmetric matrix', 'skew-symmetric matrix', 'diagonal matrix'], 'C',
  model=r'The diagonal is zero and each \(a_{ji}=-a_{ij}\) (\(-3,3\); \(8,-8\); \(5,-5\)), so \(A^T=-A\).')
q(3, 302, 'domain-range', 1, r'A graph shows several decreasing branches: one between the horizontal asymptotes \(y=0\) and \(y=\pi\) passing through \(\left(0,\dfrac\pi2\right)\), one between \(y=\pi\) and \(y=2\pi\) through \(\left(0,\dfrac{3\pi}2\right)\), and one between \(y=-\pi\) and \(y=0\) through \(\left(0,-\dfrac\pi2\right)\). It depicts',
  [r'\(y=\cot x\)', r'\(y=\cot^{-1}x\)', r'\(y=\tan x\)', r'\(y=\tan^{-1}x\)'], 'B',
  model=r'Each branch is defined for all real \(x\), decreasing, and squeezed between two horizontal lines \(k\pi\) and \((k+1)\pi\): these are the branches of \(\cot^{-1}x\) (the principal one is \((0,\pi)\)).')
same(R('Q1'), 'Q4')
same(R('Q6'), 'Q5')
same(R('Q8'), 'Q6')
same(R('Q5'), 'Q7')
same(R('Q7'), 'Q8')
q(9, 306, 'maxima-minima', 1, r'For \(f(x)=x^2\), \(x\in\mathbb R\), which statement is <b>incorrect</b>?',
  [r'The minimum value of \(f\) does not exist.', r'There is no point of maximum value of \(f\) in \(\mathbb R\).', r'\(f\) is continuous at \(x=0\).', r'\(f\) is differentiable at \(x=0\).'], 'A',
  model=r'\(f(x)=x^2\ge0=f(0)\), so the minimum value 0 exists (at \(x=0\)). The other three statements are true.')
same(R('Q11'), 'Q10')
same(R('Q10'), 'Q11')
same(R('Q12'), 'Q12')
same(R('Q14'), 'Q13')
same(R('Q17'), 'Q14')
same(R('Q16'), 'Q15')
same(R('Q13'), 'Q16')
same(R('Q15'), 'Q17')
q(18, 313, 'independent', 1, r'The chances that \(A\), \(B\) and \(C\) go to the market are 30%, 60% and 50%, independently. The probability that at least one of them goes is',
  [r'\(\dfrac{14}{10}\)', r'\(\dfrac{43}{50}\)', r'\(\dfrac9{100}\)', r'\(\dfrac7{50}\)'], 'B',
  model=r'\(P(\text{none})=0.7\times0.4\times0.5=0.14\), so \(P(\text{at least one})=0.86=\dfrac{43}{50}\).')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
same(R('Q22 (a)'), 'Q21 (a)')
same(R('Q22 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24 (a)'), 'Q22 (a)')
same(R('Q24 (b) (OR)'), 'Q22 (b) (OR)')
q(23, 306, 'increasing', 2, r'Find the values of \(x\) for which \(f(x)=\dfrac2x-5\), \(x\ne0\), is increasing or decreasing.',
  scheme=[(r"\(f^{\prime}(x)=-\dfrac2{x^2}<0\) for every \(x\ne0\)", 1), (r"\(f\) is decreasing on \((-\infty,0)\) and on \((0,\infty)\); it is never increasing", 1)],
  model=r"The derivative is negative wherever it exists, so \(f\) decreases on each of the two intervals of its domain.")
same(R('Q21'), 'Q24')
q(25, 311, 'angle', 2, r'Find \(\lambda\) if the lines \(\dfrac{1-x}{-3}=\dfrac{3y-2}{2\lambda}=\dfrac{z-3}3\) and \(\dfrac{x-1}{3\lambda}=\dfrac{1-y}1=\dfrac{2z-5}3\) are perpendicular.',
  scheme=[(r'Standard form: direction ratios \(\left(3,\dfrac{2\lambda}3,3\right)\) and \(\left(3\lambda,-1,\dfrac32\right)\)', 1), (r'\(9\lambda-\dfrac{2\lambda}3+\dfrac92=0\Rightarrow\lambda=-\dfrac{27}{50}\)', 1)],
  model=r'First write each line as \(\dfrac{x-x_1}a=\dfrac{y-y_1}b=\dfrac{z-z_1}c\) (coefficient of \(x\), \(y\), \(z\) equal to 1). Then set the dot product of the direction ratios to 0.')
q(26, 303, 'operations', 3, r'\(A=\begin{bmatrix}1&-1&0\end{bmatrix}\), \(B=\begin{bmatrix}2&0&1\\-1&3&4\\0&5&1\end{bmatrix}\) and \(C=\begin{bmatrix}2\\3\\4\end{bmatrix}\). Find \(ABC\).',
  scheme=[(r'\(AB=\begin{bmatrix}3&-3&-3\end{bmatrix}\)', 1.5), (r'\(ABC=[6-9-12]=[-15]\)', 1.5)],
  model=r'\(A\) is \(1\times3\), \(B\) is \(3\times3\), \(C\) is \(3\times1\), so \(ABC\) is \(1\times1\): \([-15]\).')
same(R('Q29'), 'Q27')
same(R('Q30 (a)'), 'Q28 (a)')
same(R('Q30 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q27 (a)'), 'Q29 (a)')
same(R('Q27 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q28 (a)'), 'Q30 (a)')
same(R('Q28 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 313, 'random-variable', 3, r'A coin is biased so that a head is 3 times as likely as a tail. It is tossed three times. Find the probability distribution of the number of tails, and its mean.',
  scheme=[(r'\(P(T)=\dfrac14\), \(P(H)=\dfrac34\)', 0.5), (r'\(X=0,1,2,3\) with \(P=\dfrac{27}{64},\dfrac{27}{64},\dfrac9{64},\dfrac1{64}\)', 1.5), (r'Mean \(=\dfrac{27+18+3}{64}=\dfrac34\)', 1)],
  model=r'Each toss is a tail with probability \(\dfrac14\). The mean number of tails is \(\dfrac{48}{64}=\dfrac34\).')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Use integration to find the area enclosed by \(y=-x^2\), the lines \(x=-3\), \(x=2\) and \(y=0\). Sketch the region.',
  scheme=[(r'Sketch: the region lies below the \(x\)-axis, between \(x=-3\) and \(x=2\)', 1), (r'Area \(=\displaystyle\int_{-3}^{2}x^2\,dx\)', 2), (r'\(=\left[\dfrac{x^3}3\right]_{-3}^{2}=\dfrac83+9=\dfrac{35}3\) square units', 2)],
  model=r'The curve is below the axis, so take \(|y|=x^2\): \(\dfrac{8+27}3=\dfrac{35}3\).')
same(R('Q32 (a)'), 'Q34 (a)')
same(R('Q32 (b) (OR)'), 'Q34 (b) (OR)')
q(35, 311, 'line', 5, r'Find the foot of the perpendicular from \((2,-1,5)\) to the line \(\dfrac{x-11}{10}=\dfrac{y+2}{-4}=\dfrac{z+8}{-11}\), and the length of the perpendicular.',
  scheme=[(r'General point \(Q(11+10t,\,-2-4t,\,-8-11t)\)', 1), (r'\(\overrightarrow{PQ}=(9+10t,\,-1-4t,\,-13-11t)\perp(10,-4,-11)\Rightarrow237+237t=0\Rightarrow t=-1\)', 2), (r'Foot \((1,2,3)\)', 1), (r'Length \(=\sqrt{1+9+4}=\sqrt{14}\)', 1)],
  model=r'Make \(\overrightarrow{PQ}\) perpendicular to the direction \((10,-4,-11)\): \(t=-1\), so the foot is \((1,2,3)\) and the distance is \(\sqrt{14}\).')

same(R('Q38'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q37'), 'Q38')
P.save()
