from lib import Paper
P = Paper(2025, '65/2/2')
q, same = P.q, P.same
# Set 2 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 310, 'dot', 1, r'For which \(x\) is the angle between \(\vec a=2x^2\hat i+4x\hat j+\hat k\) and \(\vec b=7\hat i-2\hat j+x\hat k\) obtuse?',
  [r'\(0\) or \(\dfrac12\)', r'\(x>\dfrac12\)', r'\(\left(0,\dfrac12\right)\)', r'\(\left[0,\dfrac12\right]\)'], 'C',
  model=r'\(\vec a\cdot\vec b=14x^2-8x+x=7x(2x-1)<0\) exactly when \(0<x<\dfrac12\). (The board paper printed option C as \(\left[0,\tfrac12\right)\); at \(x=0\) the angle is a right angle, so the open interval is the correct answer, as the marking scheme shows.)')
same(R('Q6'), 'Q2')
q(3, 307, 'standard', 1, r'\(\displaystyle\int\frac{dx}{\sin^2x\cos^2x}=\)',
  [r'\(\tan x+\cot x+C\)', r'\((\tan x+\cot x)^2+C\)', r'\(\tan x-\cot x+C\)', r'\((\tan x-\cot x)^2+C\)'], 'C',
  model=r'\(\dfrac1{\sin^2x\cos^2x}=\dfrac{\sin^2x+\cos^2x}{\sin^2x\cos^2x}=\sec^2x+\operatorname{cosec}^2x\), which integrates to \(\tan x-\cot x+C\).')
q(4, 304, 'properties', 1, r'\(P\) is a skew-symmetric matrix of order 3 and \(\det P=\alpha\). Then \((2025)^\alpha=\)',
  ['0', '1', '2025', r'\((2025)^3\)'], 'B',
  model=r'A skew-symmetric matrix of odd order has determinant 0, so \(\alpha=0\) and \(2025^0=1\).')
q(5, 302, 'principal-value', 1, r'The principal value of \(\sin^{-1}\left(\cos\dfrac{43\pi}5\right)\) is',
  [r'\(-\dfrac{7\pi}5\)', r'\(-\dfrac\pi{10}\)', r'\(\dfrac\pi{10}\)', r'\(\dfrac{3\pi}5\)'], 'B',
  model=r'\(\cos\dfrac{43\pi}5=\cos\dfrac{3\pi}5=\sin\left(\dfrac\pi2-\dfrac{3\pi}5\right)=\sin\left(-\dfrac\pi{10}\right)\), and \(-\dfrac\pi{10}\) lies in \(\left[-\dfrac\pi2,\dfrac\pi2\right]\).')
same(R('Q14'), 'Q6')
same(R('Q15'), 'Q7')
same(R('Q10'), 'Q8')
same(R('Q18'), 'Q9')
same(R('Q2'), 'Q10')
q(11, 313, 'random-variable', 1, r'A random variable takes values 0, 1, 2, 3 with probabilities \(p\), \(p\), 0.3 and \(2p\). Then \(p=\)',
  [r'\(\dfrac7{40}\)', r'\(\dfrac1{10}\)', r'\(\dfrac9{35}\)', r'\(\dfrac14\)'], 'A',
  model=r'\(p+p+0.3+2p=1\Rightarrow4p=0.7\Rightarrow p=\dfrac7{40}\).')
q(12, 310, 'cross', 1, r'\(\overrightarrow{PQ}\times\overrightarrow{PR}=4\hat i+8\hat j-8\hat k\). The area of \(\triangle PQR\) is',
  ['2 sq units', '4 sq units', '6 sq units', '12 sq units'], 'C',
  model=r'Area \(=\dfrac12\left|\overrightarrow{PQ}\times\overrightarrow{PR}\right|=\dfrac12\sqrt{16+64+64}=\dfrac12\cdot12=6\).')
same(R('Q7'), 'Q13')
same(R('Q8'), 'Q14')
same(R('Q9'), 'Q15')
same(R('Q17'), 'Q16')
same(R('Q13'), 'Q17')
same(R('Q16'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
same(R('Q23'), 'Q21')
q(22, 307, 'properties', 2, r'Evaluate \(\displaystyle\int_0^\pi\frac{\sin2px}{\sin x}\,dx\), \(p\in\mathbb N\).',
  scheme=[(r'With \(x\to\pi-x\): \(\sin2p(\pi-x)=-\sin2px\) and \(\sin(\pi-x)=\sin x\), so \(I=-I\)', 1.5), (r'\(I=0\)', 0.5)],
  model=r'Replacing \(x\) by \(\pi-x\) flips the sign of the integrand (because \(2p\) is even), so \(I=-I\) and \(I=0\).')
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 310, 'basics', 2, r'\(\vec p=2\hat i-3\hat j-\hat k\), \(\vec q=-3\hat i+4\hat j+\hat k\) and \(\vec r=\hat i+\hat j+2\hat k\). Write \(\vec r=\lambda\vec p+\mu\vec q\) and find \(\lambda\) and \(\mu\).',
  scheme=[(r'\(2\lambda-3\mu=1\), \(-3\lambda+4\mu=1\), \(-\lambda+\mu=2\)', 1), (r'\(\lambda=-7\), \(\mu=-5\) (all three equations hold)', 1)],
  model=r'From \(\mu=\lambda+2\) and \(2\lambda-3\mu=1\): \(\lambda=-7\), \(\mu=-5\). Check: \(-3(-7)+4(-5)=1\). So \(\vec r=-7\vec p-5\vec q\).')
same(R('Q21 (a)'), 'Q25 (a)')
same(R('Q21 (b) (OR)'), 'Q25 (b) (OR)')
same(R('Q29 (a)'), 'Q26 (a)')
same(R('Q29 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 301, 'function-types', 3, r'Prove that \(f:\mathbb N\to\mathbb N\), \(f(x)=ax+b\) (\(a,b\in\mathbb N\)), is one-one but not onto.',
  scheme=[(r'One-one: \(ax_1+b=ax_2+b\Rightarrow x_1=x_2\) (as \(a\ne0\))', 1.5), (r'Not onto: \(f(x)\ge a+b>1\) for every \(x\in\mathbb N\), so \(1\) (indeed every \(y<a+b\)) has no pre-image', 1.5)],
  model=r'Equal outputs force equal inputs, so \(f\) is one-one. The smallest output is \(f(1)=a+b\ge2\), so \(1\in\mathbb N\) is never reached and \(f\) is not onto.')
q(28, 312, 'corner-point', 3, r'The shaded feasible region of an LPP has corner points \(O(0,0)\), \(A(0,30)\), \(B(15,25)\), \(C(30,10)\) and \(D(35,0)\). Line \(AB\) meets the \(x\)-axis at 90, line \(BC\) passes through \((0,40)\) and \((40,0)\), and line \(CD\) passes through \(E(0,70)\). The region lies below all three lines. Write all the constraints.',
  scheme=[(r'Line through \(E(0,70)\), \(C\), \(D\): \(2x+y\le70\)', 1), (r'Line through \(B\), \(C\): \(x+y\le40\); line through \(A\), \(B\): \(x+3y\le90\)', 1.5), (r'\(x\ge0\), \(y\ge0\)', 0.5)],
  model=r'Each boundary line is found from two of its points; the origin lies in the region, so each inequality is "\(\le\)": \(2x+y\le70\), \(x+y\le40\), \(x+3y\le90\), \(x,y\ge0\).')
same(R('Q26 (a)'), 'Q29 (a)')
same(R('Q26 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q30 (a)'), 'Q30 (a)')
same(R('Q30 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 307, 'properties', 3, r'\(f\) and \(g\) are continuous on \([0,a]\), with \(f(a-x)=f(x)\) and \(g(x)+g(a-x)=a\). Show that \(\displaystyle\int_0^af(x)g(x)\,dx=\frac a2\int_0^af(x)\,dx\).',
  scheme=[(r'\(I=\displaystyle\int_0^af(a-x)g(a-x)\,dx\)', 1), (r'\(=\displaystyle\int_0^af(x)\left(a-g(x)\right)dx=a\int_0^af(x)\,dx-I\)', 1.5), (r'\(2I=a\displaystyle\int_0^af(x)\,dx\)', 0.5)],
  model=r'Use \(\displaystyle\int_0^a\phi(x)\,dx=\int_0^a\phi(a-x)\,dx\), then substitute the two given relations and solve for \(I\).')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{5x}{(x+1)(x^2+9)}\,dx\).',
  scheme=[(r'\(\dfrac{5x}{(x+1)(x^2+9)}=\dfrac A{x+1}+\dfrac{Bx+C}{x^2+9}\)', 1), (r'\(A=-\dfrac12\), \(B=\dfrac12\), \(C=\dfrac92\)', 2), (r'\(=-\dfrac12\log|x+1|+\dfrac14\log(x^2+9)+\dfrac32\tan^{-1}\dfrac x3+C\)', 2)],
  model=r'Split into partial fractions; the quadratic part gives a log term and an inverse tangent term.')
same(R('Q35 (a)'), 'Q34 (a)')
same(R('Q35 (b) (OR)'), 'Q34 (b) (OR)')
same(R('Q32'), 'Q35')

same(R('Q37'), 'Q36')
same(R('Q38'), 'Q37')
same(R('Q36'), 'Q38')
P.save()
