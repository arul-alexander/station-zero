from lib import Paper
P = Paper(2023, '65/1/2')
q, same = P.q, P.same
# Set 2 of series 1: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/1/1', pq)

q(1, 307, 'standard', 1, r'\(\displaystyle\int\frac{1+\tan x}{1-\tan x}\,dx\) is equal to',
  [r'\(\sec^2\left(\dfrac\pi4+x\right)+C\)', r'\(\sec^2\left(\dfrac\pi4-x\right)+C\)', r'\(\log\left|\sec\left(\dfrac\pi4+x\right)\right|+C\)', r'\(\log\left|\sec\left(\dfrac\pi4-x\right)\right|+C\)'], 'C',
  model=r'\(\dfrac{1+\tan x}{1-\tan x}=\tan\left(\dfrac\pi4+x\right)\), and \(\int\tan u\,du=\log|\sec u|+C\).')
same(R('Q6'), 'Q2')
same(R('Q7'), 'Q3')
same(R('Q8'), 'Q4')
q(5, 311, 'direction', 1, r'If the vector \(\hat i-b\hat j+\hat k\) is equally inclined to the coordinate axes, then \(b\) is',
  [r'\(-1\)', r'\(1\)', r'\(-\sqrt3\)', r'\(-\dfrac1{\sqrt3}\)'], 'A',
  model=r'Equal inclination needs equal components: \(-b=1\), so \(b=-1\).')
same(R('Q10'), 'Q6')
q(7, 311, 'direction', 1, r'The direction cosines of a line perpendicular to both the \(x\)-axis and the \(z\)-axis are',
  [r'\(1,0,1\)', r'\(1,1,1\)', r'\(0,0,1\)', r'\(0,1,0\)'], 'D',
  model=r'A line perpendicular to both the \(x\)- and \(z\)-axes is parallel to the \(y\)-axis: \(0,1,0\).')
same(R('Q12'), 'Q8')
q(9, 305, 'continuity', 1, r'For what value of \(k\) is \(f(x)=k(3x^2-5x)\) for \(x\le0\), \(f(x)=\cos x\) for \(x>0\) continuous?',
  [r'\(0\)', r'\(1\)', r'\(-\dfrac12\)', 'No value'], 'D',
  model=r'At \(0\): left value \(k\cdot0=0\) for every \(k\), right limit \(\cos0=1\). They never agree, so no \(k\) works.')
same(R('Q14'), 'Q10')
same(R('Q15'), 'Q11')
same(R('Q16'), 'Q12')
same(R('Q17'), 'Q13')
same(R('Q18'), 'Q14')
same(R('Q1'), 'Q15')
q(16, 304, 'properties', 1, r'If \(\left|\dfrac{A^{-1}}2\right|=\dfrac1{k|A|}\), where \(A\) is a \(3\times3\) matrix, then \(k\) is',
  [r'\(\dfrac18\)', r'\(8\)', r'\(2\)', r'\(\dfrac12\)'], 'B',
  model=r'\(\left|\frac12A^{-1}\right|=\left(\frac12\right)^3|A^{-1}|=\dfrac1{8|A|}\), so \(k=8\).')
same(R('Q3'), 'Q17')
same(R('Q4'), 'Q18')
same(R('Q20'), 'Q19')
q(20, 301, 'function-types', 1, r'Assertion (A): The number of onto functions from a set \(P\) of 5 elements to a set \(Q\) of 2 elements is 30.<br>Reason (R): The number of onto functions from a set of \(m\) elements to a set of \(n\) elements is \(n^m\).',
  ans='C', ar=True,
  model=r'All functions: \(2^5=32\); remove the 2 constant functions: 30 onto functions, so A is true. \(n^m\) counts all functions, not onto ones, so R is false.')

same(R('Q23 (a)'), 'Q21 (a)')
same(R('Q23 (b) (OR)'), 'Q21 (b) (OR)')
same(R('Q24'), 'Q22')
q(23, 306, 'increasing', 2, r'Find the intervals in which \(f(x)=\log(2+x)-\dfrac x{2+x}\), \(x>-2\), is increasing or decreasing.',
  scheme=[(r'\(f^{\prime}(x)=\dfrac1{2+x}-\dfrac2{(2+x)^2}=\dfrac x{(2+x)^2}\)', 1), (r'Decreasing on \((-2,0)\), increasing on \((0,\infty)\)', 1)],
  model=r'The sign of the derivative is the sign of \(x\).')
same(R('Q21 (a)'), 'Q24 (a)')
same(R('Q21 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 310, 'dot', 2, r'For non-zero vectors \(\vec a\) and \(\vec b\), if \(|\vec a-\vec b|=|\vec a+\vec b|\), find the angle between \(\vec a\) and \(\vec b\).',
  scheme=[(r'Square both sides: \(|\vec a|^2-2\vec a\cdot\vec b+|\vec b|^2=|\vec a|^2+2\vec a\cdot\vec b+|\vec b|^2\)', 1), (r'\(\vec a\cdot\vec b=0\Rightarrow\theta=\dfrac\pi2\)', 1)],
  model=r'Equal diagonals of the parallelogram on \(\vec a,\vec b\) mean it is a rectangle.')
q('26a', 309, 'homogeneous', 3, r'Find the general solution of \(\dfrac{dx}{dy}=\dfrac{e^{x/y}\left(\frac xy-1\right)}{1+e^{x/y}}\).',
  scheme=[(r'Homogeneous in \(\frac xy\): put \(x=vy\), \(\dfrac{dx}{dy}=v+y\dfrac{dv}{dy}\)', 1), (r'\(y\dfrac{dv}{dy}=-\dfrac{v+e^v}{1+e^v}\Rightarrow\displaystyle\int\frac{1+e^v}{v+e^v}dv=-\int\frac{dy}y\)', 1), (r'\(\log|v+e^v|=-\log|y|+c\Rightarrow x+ye^{x/y}=C\)', 1)],
  model=r'Treat \(x\) as the dependent variable with \(x=vy\); the numerator \(1+e^v\) is the derivative of \(v+e^v\).')
q('26b', 309, 'linear', 3, r'Find the particular solution of \(\dfrac{dy}{dx}+y\cot x=\cos^2x\), given \(y=0\) when \(x=\dfrac\pi2\).',
  scheme=[(r'I.F. \(=e^{\int\cot x\,dx}=\sin x\)', 1), (r'\(y\sin x=\displaystyle\int\cos^2x\sin x\,dx=-\frac{\cos^3x}3+C\)', 1), (r'\(x=\dfrac\pi2\), \(y=0\Rightarrow C=0\): \(y\sin x=-\dfrac{\cos^3x}3\)', 1)],
  model=r'Linear equation with integrating factor \(\sin x\); the condition gives \(C=0\).')
q(27, 312, 'corner-point', 3, r'Solve graphically: maximise \(P=100x+5y\) subject to \(x+y\le300\), \(3x+y\le600\), \(y\le x+200\), \(x,y\ge0\).',
  scheme=[(r'Feasible region drawn; corners \((0,0)\), \((200,0)\), \((150,150)\), \((50,250)\), \((0,200)\)', 1.5), (r'\(P=0,\ 20000,\ 15750,\ 6250,\ 1000\)', 1), (r'Maximum \(P=20000\) at \((200,0)\)', 0.5)],
  model=r'Find the five corners from the pairwise intersections; the largest value is at \((200,0)\).')
same(R('Q30 (a)'), 'Q28 (a)')
same(R('Q30 (b) (OR)'), 'Q28 (b) (OR)')
same(R('Q31 (a)'), 'Q29 (a)')
same(R('Q31 (b) (OR)'), 'Q29 (b) (OR)')
q(30, 307, 'definite', 3, r'Evaluate \(\displaystyle\int_0^{\pi/2}|\sin x-\cos x|\,dx\).',
  scheme=[(r'\(\sin x-\cos x<0\) on \(\left[0,\dfrac\pi4\right)\), \(>0\) on \(\left(\dfrac\pi4,\dfrac\pi2\right]\)', 1), (r'\(\displaystyle\int_0^{\pi/4}(\cos x-\sin x)dx+\int_{\pi/4}^{\pi/2}(\sin x-\cos x)dx=(\sqrt2-1)+(\sqrt2-1)\)', 1.5), (r'\(=2\sqrt2-2\)', 0.5)],
  model=r'Split at \(x=\frac\pi4\), where \(\sin x=\cos x\).')
same(R('Q27'), 'Q31')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 308, 'area-curve', 5, r'Using integration, find the area of the region \(\{(x,y):x^2+y^2\le1\le x+y\}\).',
  scheme=[(r'Region between the line \(x+y=1\) and the arc of \(x^2+y^2=1\) in the first quadrant; sketch', 1), (r'Area \(=\displaystyle\int_0^1\sqrt{1-x^2}\,dx-\int_0^1(1-x)\,dx\)', 2), (r'\(=\dfrac\pi4-\dfrac12\) sq units', 2)],
  model=r'The quarter circle minus the right triangle under the line.')
same(R('Q32'), 'Q34')
same(R('Q33 (a)'), 'Q35 (a)')
same(R('Q33 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q37'), 'Q36')
same(R('Q36'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
