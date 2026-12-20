from lib import Paper
P = Paper(2025, '65/4/2')
q, same = P.q, P.same
# Set 2 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 302, 'principal-value', 1, r'The principal value branch of \(\cos^{-1}x\) is',
  [r'\(\left[\dfrac\pi2,\dfrac{3\pi}2\right]\)', r'\([\pi,2\pi]\)', r'\([0,\pi]\)', r'\([2\pi,3\pi]\)'], 'C',
  model=r'The principal branch of \(\cos^{-1}\) takes values in \([0,\pi]\).')
same(R('Q5'), 'Q2')
same(R('Q2'), 'Q3')
q(4, 305, 'continuity', 1, r'\(f(x)=\dfrac{1-\sin^3x}{3\cos^2x}\) for \(x\ne\dfrac\pi2\) and \(f\left(\dfrac\pi2\right)=k\). If \(f\) is continuous at \(x=\dfrac\pi2\), then \(k=\)',
  [r'\(\dfrac32\)', r'\(\dfrac16\)', r'\(\dfrac12\)', '1'], 'C',
  model=r'With \(t=\sin x\): \(\dfrac{1-t^3}{3(1-t^2)}=\dfrac{1+t+t^2}{3(1+t)}\to\dfrac36=\dfrac12\) as \(t\to1\).')
same(R('Q3'), 'Q5')
q(6, 311, 'direction', 1, r'The direction cosines of a line are \(\lambda,\lambda,\lambda\). Then \(\lambda=\)',
  [r'\(-\dfrac1{\sqrt3}\)', '1', r'\(\dfrac1{\sqrt3}\)', r'\(\pm\dfrac1{\sqrt3}\)'], 'D',
  model=r'\(\lambda^2+\lambda^2+\lambda^2=1\Rightarrow\lambda=\pm\dfrac1{\sqrt3}\).')
q(7, 304, 'value', 1, r'\(\begin{vmatrix}-1&2&4\\1&x&1\\0&3&3x\end{vmatrix}=-57\). The product of the possible values of \(x\) is',
  ['−24', '−16', '16', '24'], 'A',
  model=r'Expanding: \(-(3x^2-3)-2(3x)+4(3)=-3x^2-6x+15=-57\Rightarrow x^2+2x-24=0\), whose roots multiply to \(-24\).')
same(R('Q10'), 'Q8')
same(R('Q8'), 'Q9')
same(R('Q9'), 'Q10')
same(R('Q13'), 'Q11')
same(R('Q11'), 'Q12')
same(R('Q12'), 'Q13')
q(14, 307, 'special', 1, r'\(\displaystyle\int e^x(\cos x-\sin x)\,dx=\)',
  [r'\(e^x\sin x+C\)', r'\(-e^x\sin x+C\)', r'\(-e^x\cos x+C\)', r'\(e^x\cos x+C\)'], 'D',
  model=r'This is \(\displaystyle\int e^x\left(f+f^{\prime}\right)dx=e^xf+C\) with \(f=\cos x\).')
same(R('Q17'), 'Q15')
q(16, 309, 'linear', 1, r'The integrating factor of \(\dfrac{dy}{dx}+y\tan x-\sec x=0\) is',
  [r'\(-\cos x\)', r'\(\sec x\)', r'\(\log\sec x\)', r'\(e^{\sec x}\)'], 'B',
  model=r'IF \(=e^{\int\tan x\,dx}=e^{\log\sec x}=\sec x\).')
same(R('Q18'), 'Q17')
same(R('Q15'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
q(21, 304, 'linear-system', 2, r'Using determinants, find the value(s) of \(k\) for which \(5x-ky=2\), \(7x-5y=3\) has a unique solution.',
  scheme=[(r'Unique solution \(\iff\begin{vmatrix}5&-k\\7&-5\end{vmatrix}\ne0\)', 1), (r'\(-25+7k\ne0\Rightarrow k\ne\dfrac{25}7\)', 1)],
  model=r'The coefficient determinant is \(7k-25\); the system has a unique solution for every real \(k\ne\dfrac{25}7\).')
same(R('Q23 (a)'), 'Q22 (a)')
same(R('Q23 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q24'), 'Q23')
same(R('Q22 (a)'), 'Q24 (a)')
same(R('Q22 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 306, 'maxima-minima', 2, r'Find the local maxima and local minima of \(f(x)=\dfrac83x^3-12x^2+18x+5\).',
  scheme=[(r"\(f^{\prime}(x)=8x^2-24x+18=2(2x-3)^2\); critical point \(x=\dfrac32\)", 1), (r"\(f^{\prime}\) does not change sign at \(x=\dfrac32\), so there is no local maximum or minimum (it is a point of inflection)", 1)],
  model=r"\(f^{\prime}(x)=2(2x-3)^2\ge0\) on both sides of \(\dfrac32\), so \(f\) is increasing throughout and has no local extremum.")
same(R('Q29 (a)'), 'Q26 (a)')
same(R('Q29 (b) (OR)'), 'Q26 (b) (OR)')
same(R('Q26 (a)'), 'Q27 (a)')
same(R('Q26 (b) (OR)'), 'Q27 (b) (OR)')
q(28, 307, 'special', 3, r'Find \(\displaystyle\int\frac{\cos x}{1+\cos x+\sin x}\,dx\).',
  scheme=[(r'\(1+\cos x+\sin x=2\cos\dfrac x2\left(\cos\dfrac x2+\sin\dfrac x2\right)\), \(\cos x=\left(\cos\dfrac x2-\sin\dfrac x2\right)\left(\cos\dfrac x2+\sin\dfrac x2\right)\)', 1), (r'Integrand \(=\dfrac{\cos\frac x2-\sin\frac x2}{2\cos\frac x2}=\dfrac12-\dfrac12\tan\dfrac x2\)', 1), (r'\(=\dfrac x2+\log\left|\cos\dfrac x2\right|+C\)', 1)],
  model=r'Half-angle forms reduce the integrand to \(\dfrac12\left(1-\tan\dfrac x2\right)\), which integrates to \(\dfrac x2+\log\left|\cos\dfrac x2\right|+C\).')
q('29a', 313, 'conditional', 3, r'A coin is tossed. If it shows a head it is tossed again; if it shows a tail a die is thrown. Find the probability that the die shows a number greater than 3, given that there is at least one tail.',
  scheme=[(r'Outcomes: \(HH,HT\) (each \(\tfrac14\)) and \(T1,\dots,T6\) (each \(\tfrac1{12}\))', 1), (r'\(B\) (at least one tail): \(P(B)=\dfrac14+\dfrac12=\dfrac34\); \(A\cap B=\{T4,T5,T6\}\): \(\dfrac14\)', 1), (r'\(P(A|B)=\dfrac{1/4}{3/4}=\dfrac13\)', 1)],
  model=r'Weight each outcome by its probability, not by counting: \(P(A|B)=\dfrac{1/4}{3/4}=\dfrac13\).')
q('29b', 313, 'random-variable', 3, r'\(X\) takes the values \(1,2,3,2\lambda,3\lambda,4\lambda\) with probabilities \(\dfrac{11}{30},\dfrac1{15},\dfrac1{10},\dfrac3{10},\dfrac1{15},\dfrac1{10}\). (i) Find \(\lambda\) if \(E(X)=3.2\). [2] (ii) Find \(P(X>1)\). [1]',
  scheme=[(r'\(E(X)=\dfrac{11+4+9}{30}+\lambda\cdot\dfrac{18+6+12}{30}=\dfrac{24+36\lambda}{30}=3.2\)', 1), (r'\(\lambda=2\)', 1), (r'\(P(X>1)=1-\dfrac{11}{30}=\dfrac{19}{30}\)', 1)],
  model=r'The probabilities add to 1. From \(24+36\lambda=96\), \(\lambda=2\), so every value except 1 exceeds 1: \(P(X>1)=\dfrac{19}{30}\).')
same(R('Q30'), 'Q30')
q(31, 312, 'corner-point', 3, r'Solve graphically: minimise \(Z=3x+5y\) subject to \(x+2y\ge10\), \(x+y\ge6\), \(3x+y\ge8\), \(x,y\ge0\).',
  scheme=[(r'Unbounded feasible region drawn; corner points \((0,8)\), \((1,5)\), \((2,4)\), \((10,0)\)', 1.5), (r'\(Z\): 40, 28, 26, 30', 0.5), (r'\(3x+5y<26\) has no common point with the region, so minimum \(Z=26\) at \((2,4)\)', 1)],
  model=r'The least corner value is 26 at \((2,4)\); since the region is unbounded, the half-plane \(3x+5y<26\) is checked and found to miss it.')
same(R('Q33'), 'Q32')
same(R('Q32'), 'Q33')
q('34a', 307, 'definite', 5, r'Evaluate \(\displaystyle\int_0^{\pi/4}\frac{\sin x\cos x}{\cos^4x+\sin^4x}\,dx\).',
  scheme=[(r'Divide by \(\cos^4x\): \(\displaystyle\int_0^{\pi/4}\frac{\tan x\sec^2x}{1+\tan^4x}\,dx\)', 1), (r'Put \(t=\tan^2x\), \(dt=2\tan x\sec^2x\,dx\); limits 0 to 1', 1.5), (r'\(\dfrac12\displaystyle\int_0^1\frac{dt}{1+t^2}=\frac12\left[\tan^{-1}t\right]_0^1\)', 1.5), (r'\(=\dfrac\pi8\)', 1)],
  model=r'After dividing by \(\cos^4x\) the substitution \(t=\tan^2x\) gives \(\dfrac12\tan^{-1}t\) from 0 to 1, that is \(\dfrac\pi8\).')
q('34b', 307, 'substitution', 5, r'Find \(\displaystyle\int\frac{\sqrt{x^2+1}\left[\log(x^2+1)-2\log x\right]}{x^4}\,dx\).',
  scheme=[(r'Integrand \(=\dfrac1{x^3}\sqrt{1+\dfrac1{x^2}}\,\log\left(1+\dfrac1{x^2}\right)\)', 1), (r'Put \(t=1+\dfrac1{x^2}\), \(dt=-\dfrac2{x^3}dx\): \(-\dfrac12\displaystyle\int\sqrt t\log t\,dt\)', 1.5), (r'By parts: \(-\dfrac12\left[\dfrac23t^{3/2}\log t-\dfrac49t^{3/2}\right]\)', 1.5), (r'\(=-\dfrac13\left(1+\dfrac1{x^2}\right)^{3/2}\left[\log\left(1+\dfrac1{x^2}\right)-\dfrac23\right]+C\)', 1)],
  model=r'The bracket is \(\log\left(1+\dfrac1{x^2}\right)\), which suggests \(t=1+\dfrac1{x^2}\). (The board paper printed \(x^2\) in the denominator, which makes the integral impossible in elementary terms; CBSE gave full marks for attempting it. This is the intended \(x^4\) version.)')
same(R('Q35 (a)'), 'Q35 (a)')
same(R('Q35 (b) (OR)'), 'Q35 (b) (OR)')

same(R('Q36'), 'Q36')
same(R('Q37'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
