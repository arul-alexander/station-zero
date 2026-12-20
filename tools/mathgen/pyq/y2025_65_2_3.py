from lib import Paper
P = Paper(2025, '65/2/3')
q, same = P.q, P.same
# Set 3 of series 2: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/2/1', pq)

q(1, 310, 'dot', 1, r'\(\vec p\) and \(\vec q\) are unit vectors. Which value of \(\vec p\cdot\vec q\) is <b>not</b> possible?',
  [r'\(-\dfrac12\)', r'\(\dfrac1{\sqrt2}\)', r'\(\dfrac{\sqrt3}2\)', r'\(\sqrt3\)'], 'D',
  model=r'\(\vec p\cdot\vec q=\cos\theta\in[-1,1]\) for unit vectors, and \(\sqrt3>1\).')
same(R('Q8'), 'Q2')
q(3, 307, 'definite', 1, r'If \(\displaystyle\int_0^ax\,dx\le\frac a2+6\), then',
  [r'\(-4\le a\le3\)', r'\(a\ge4\) or \(a\le-3\)', r'\(-3\le a\le4\)', r'\(-3\le a\le0\)'], 'C',
  model=r'\(\dfrac{a^2}2\le\dfrac a2+6\Rightarrow a^2-a-12\le0\Rightarrow(a-4)(a+3)\le0\Rightarrow-3\le a\le4\).')
q(4, 303, 'transpose', 1, r'\(A\) and \(B\) are square matrices of the same order. Then \(AB^T-BA^T\) is',
  ['a symmetric matrix', 'a skew-symmetric matrix', 'the null matrix', 'the unit matrix'], 'B',
  model=r'\((AB^T-BA^T)^T=BA^T-AB^T=-(AB^T-BA^T)\).')
q(5, 302, 'principal-value', 1, r'\(\cos\left(\dfrac\pi6+\cot^{-1}(-\sqrt3)\right)=\)',
  ['−1', r'\(-\dfrac{\sqrt3}2\)', '0', '1'], 'A',
  model=r'\(\cot^{-1}(-\sqrt3)=\pi-\dfrac\pi6=\dfrac{5\pi}6\), so the value is \(\cos\pi=-1\).')
same(R('Q18'), 'Q6')
same(R('Q2'), 'Q7')
same(R('Q13'), 'Q8')
same(R('Q15'), 'Q9')
same(R('Q7'), 'Q10')
q(11, 313, 'random-variable', 1, r'\(X\) takes the values \(-4,-3,-2,-1,0\) with probabilities \(0.1,0.2,0.3,0.2,0.2\). Then \(E(X)=\)',
  ['−1.8', '−1', '1', '1.8'], 'A',
  model=r'\(E(X)=-0.4-0.6-0.6-0.2+0=-1.8\).')
q(12, 310, 'dot', 1, r'The projection of \(\vec a=\alpha\hat i+\hat j+4\hat k\) on \(\vec b=2\hat i+6\hat j+3\hat k\) is 4 units. Then \(\alpha=\)',
  ['−13', '−5', '13', '5'], 'D',
  model=r'\(\dfrac{\vec a\cdot\vec b}{|\vec b|}=\dfrac{2\alpha+6+12}7=4\Rightarrow2\alpha=10\Rightarrow\alpha=5\).')
same(R('Q9'), 'Q13')
same(R('Q6'), 'Q14')
same(R('Q16'), 'Q15')
same(R('Q14'), 'Q16')
same(R('Q10'), 'Q17')
same(R('Q17'), 'Q18')
same(R('Q20'), 'Q19')
same(R('Q19'), 'Q20')
same(R('Q23'), 'Q21')
q(22, 307, 'parts', 2, r'Find \(\displaystyle\int2x^3e^{x^2}\,dx\).',
  scheme=[(r'Put \(t=x^2\), \(dt=2x\,dx\): \(\displaystyle\int te^t\,dt\)', 1), (r'\(=(t-1)e^t+C=(x^2-1)e^{x^2}+C\)', 1)],
  model=r'After \(t=x^2\) the integral is \(\displaystyle\int te^t\,dt\); by parts this is \((t-1)e^t\), giving \((x^2-1)e^{x^2}+C\).')
same(R('Q25 (a)'), 'Q23 (a)')
same(R('Q25 (b) (OR)'), 'Q23 (b) (OR)')
q(24, 310, 'dot', 2, r'\(|\vec a|=2\), \(|\vec b|=3\) and \(\vec a\cdot\vec b=4\). Evaluate \(|\vec a+2\vec b|\).',
  scheme=[(r'\(|\vec a+2\vec b|^2=|\vec a|^2+4\vec a\cdot\vec b+4|\vec b|^2=4+16+36\)', 1), (r'\(=56\), so \(|\vec a+2\vec b|=2\sqrt{14}\)', 1)],
  model=r'Expand the square of the magnitude using the dot product: \(56\), so the answer is \(\sqrt{56}=2\sqrt{14}\).')
same(R('Q21 (a)'), 'Q25 (a)')
same(R('Q21 (b) (OR)'), 'Q25 (b) (OR)')
same(R('Q29 (a)'), 'Q26 (a)')
same(R('Q29 (b) (OR)'), 'Q26 (b) (OR)')
q(27, 301, 'relation-types', 3, r'On \(\mathbb R\), \(R=\{(x,y):x-y+\sqrt3\text{ is irrational}\}\). Check \(R\) for reflexivity, symmetry and transitivity.',
  scheme=[(r'Reflexive: \(x-x+\sqrt3=\sqrt3\) is irrational, so \((x,x)\in R\)', 1), (r'Not symmetric: \((\sqrt3,0)\in R\) (\(2\sqrt3\)) but \((0,\sqrt3)\notin R\) (\(0\))', 1), (r'Not transitive: \((0,\sqrt2)\in R\), \((\sqrt2,\sqrt3)\in R\), but \((0,\sqrt3)\notin R\)', 1)],
  model=r'\(R\) is reflexive only. Counterexamples: \(\sqrt3-0+\sqrt3=2\sqrt3\) is irrational while \(0-\sqrt3+\sqrt3=0\) is not; \(0-\sqrt2+\sqrt3\) and \(\sqrt2-\sqrt3+\sqrt3=\sqrt2\) are irrational, but \(0-\sqrt3+\sqrt3=0\).')
q(28, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=2x+y\) subject to \(3x+y\ge9\), \(x+y\ge7\), \(x+2y\ge8\), \(x,y\ge0\).',
  scheme=[(r'Unbounded feasible region drawn; corner points \((0,9)\), \((1,6)\), \((6,1)\), \((8,0)\)', 1.5), (r'\(Z\): 9, 8, 13, 16', 0.5), (r'Half-plane \(2x+y<8\) has no common point with the region, so minimum \(Z=8\) at \((1,6)\)', 1)],
  model=r'The smallest corner value is 8 at \((1,6)\). Because the region is unbounded, check \(2x+y<8\): it misses the region, so 8 is the minimum.')
same(R('Q30 (a)'), 'Q29 (a)')
same(R('Q30 (b) (OR)'), 'Q29 (b) (OR)')
same(R('Q26 (a)'), 'Q30 (a)')
same(R('Q26 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 307, 'definite', 3, r'If \(\displaystyle\int_a^bx^3\,dx=0\) and \(\displaystyle\int_a^bx^2\,dx=\frac23\), find \(a\) and \(b\).',
  scheme=[(r'\(\dfrac{b^4-a^4}4=0\Rightarrow b^2=a^2\Rightarrow b=-a\) (\(b=a\) would make the second integral 0)', 1), (r'\(\dfrac{b^3-a^3}3=\dfrac23\Rightarrow b^3-a^3=2\)', 1), (r'With \(b=-a\): \(-2a^3=2\Rightarrow a=-1\), \(b=1\)', 1)],
  model=r'The first condition gives \(b=-a\), and the second then gives \(a=-1\), \(b=1\).')
same(R('Q34 (a)'), 'Q32 (a)')
same(R('Q34 (b) (OR)'), 'Q32 (b) (OR)')
q(33, 307, 'special', 5, r'Find \(\displaystyle\int\left(\sqrt{\tan x}+\sqrt{\cot x}\right)dx\).',
  scheme=[(r'\(\sqrt{\tan x}+\sqrt{\cot x}=\dfrac{\sin x+\cos x}{\sqrt{\sin x\cos x}}=\sqrt2\,\dfrac{\sin x+\cos x}{\sqrt{1-(\sin x-\cos x)^2}}\)', 2), (r'Put \(t=\sin x-\cos x\), \(dt=(\cos x+\sin x)\,dx\): \(\sqrt2\displaystyle\int\frac{dt}{\sqrt{1-t^2}}\)', 2), (r'\(=\sqrt2\sin^{-1}(\sin x-\cos x)+C\)', 1)],
  model=r'Since \(2\sin x\cos x=1-(\sin x-\cos x)^2\), the substitution \(t=\sin x-\cos x\) gives \(\sqrt2\sin^{-1}(\sin x-\cos x)+C\) (equivalently \(\sqrt2\tan^{-1}\dfrac{\tan x-1}{\sqrt{2\tan x}}+C\)).')
same(R('Q32'), 'Q34')
same(R('Q35 (a)'), 'Q35 (a)')
same(R('Q35 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q36'), 'Q36')
same(R('Q37'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
