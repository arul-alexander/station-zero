from lib import Paper
P = Paper(2025, '65/4/3')
q, same = P.q, P.same
# Set 3 of series 4: repeated questions point at the set-1 item; only changed questions are written below.
R = lambda pq: P.ref('65/4/1', pq)

q(1, 302, 'domain-range', 1, r'The domain of \(\sin^{-1}(2x^2-3)\) is',
  [r'\((-1,0)\cup(1,\sqrt2)\)', r'\((-\sqrt2,-1)\cup(0,1)\)', r'\([-\sqrt2,-1]\cup[1,\sqrt2]\)', r'\((-\sqrt2,-1)\cup(1,\sqrt2)\)'], 'C',
  model=r'\(-1\le2x^2-3\le1\Rightarrow1\le x^2\le2\Rightarrow x\in[-\sqrt2,-1]\cup[1,\sqrt2]\).')
same(R('Q10'), 'Q2')
same(R('Q8'), 'Q3')
q(4, 305, 'log-diff', 1, r'If \(y=\log_{2x}\left(\sqrt{2x}\right)\), then \(\dfrac{dy}{dx}=\)',
  ['0', '1', r'\(\dfrac1x\)', r'\(\dfrac1{\sqrt{2x}}\)'], 'A',
  model=r'\(\log_{2x}(2x)^{1/2}=\dfrac12\), a constant, so the derivative is 0.')
same(R('Q9'), 'Q5')
q(6, 311, 'line', 1, r'The foot of the perpendicular from \(A(-2,3,5)\) to the \(y\)-axis is',
  [r'\((0,0,5)\)', r'\((0,3,0)\)', r'\((-2,0,5)\)', r'\((-2,0,0)\)'], 'B',
  model=r'Dropping a perpendicular to the \(y\)-axis keeps only the \(y\)-coordinate: \((0,3,0)\).')
q(7, 304, 'properties', 1, r'\(A\) and \(B\) are invertible \(3\times3\) matrices with \(\det A=4\) and \(\det\left[(AB)^{-1}\right]=\dfrac1{20}\). Then \(\det B=\)',
  [r'\(\dfrac1{20}\)', r'\(\dfrac15\)', '20', '5'], 'D',
  model=r'\(\det(AB)=20=4\det B\Rightarrow\det B=5\).')
same(R('Q3'), 'Q8')
same(R('Q5'), 'Q9')
same(R('Q2'), 'Q10')
same(R('Q17'), 'Q11')
same(R('Q15'), 'Q12')
same(R('Q18'), 'Q13')
q(14, 307, 'standard', 1, r'\(\displaystyle\int e^{-3\log x}\,dx=f(x)+C\). Then \(f(x)=\)',
  [r'\(e^{-3\log x}\)', r'\(e^{\log(1/x^3)}\)', r'\(-\dfrac1{2x^2}\)', r'\(-\dfrac1{4x^4}\)'], 'C',
  model=r'\(e^{-3\log x}=x^{-3}\), and \(\displaystyle\int x^{-3}\,dx=-\dfrac1{2x^2}+C\).')
same(R('Q12'), 'Q15')
q(16, 309, 'separable', 1, r'The solution of \(\dfrac{dy}{dx}=-\dfrac xy\) represents a family of',
  ['parabolas', 'circles', 'ellipses', 'hyperbolas'], 'B',
  model=r'\(y\,dy=-x\,dx\Rightarrow x^2+y^2=C\): circles centred at the origin.')
same(R('Q11'), 'Q17')
same(R('Q13'), 'Q18')
same(R('Q19'), 'Q19')
same(R('Q20'), 'Q20')
q(21, 303, 'operations', 2, r'\(A=\begin{bmatrix}2&-2\\-2&2\end{bmatrix}\) and \(A^2=kA\). Find \(k\).',
  scheme=[(r'\(A^2=\begin{bmatrix}8&-8\\-8&8\end{bmatrix}\)', 1), (r'\(=4A\), so \(k=4\)', 1)],
  model=r'Squaring gives every entry multiplied by 4, so \(k=4\).')
same(R('Q23 (a)'), 'Q22 (a)')
same(R('Q23 (b) (OR)'), 'Q22 (b) (OR)')
same(R('Q24'), 'Q23')
same(R('Q22 (a)'), 'Q24 (a)')
same(R('Q22 (b) (OR)'), 'Q24 (b) (OR)')
q(25, 306, 'rate', 2, r'A cylindrical water container of radius 15 cm leaks at 5 cm³/s. How fast is the water level falling when the water is 2 m deep?',
  scheme=[(r'\(V=\pi r^2h=225\pi h\), \(\dfrac{dV}{dt}=-5\)', 1), (r'\(225\pi\dfrac{dh}{dt}=-5\Rightarrow\dfrac{dh}{dt}=-\dfrac1{45\pi}\) cm/s (the depth does not matter)', 1)],
  model=r'The radius is fixed, so \(\dfrac{dh}{dt}=\dfrac{-5}{225\pi}\): the level falls at \(\dfrac1{45\pi}\) cm/s at every depth, including 2 m.')
q(26, 307, 'substitution', 3, r'Find \(\displaystyle\int\frac{\sqrt x}{1+\sqrt{x^{3/2}}}\,dx\).',
  scheme=[(r'Put \(x^{3/2}=t\), \(\dfrac32\sqrt x\,dx=dt\): \(I=\dfrac23\displaystyle\int\frac{dt}{1+\sqrt t}\)', 1), (r'Put \(\sqrt t=z\): \(I=\dfrac43\displaystyle\int\frac z{1+z}\,dz=\frac43\int\left(1-\frac1{1+z}\right)dz\)', 1), (r'\(=\dfrac43\left[x^{3/4}-\log\left(1+x^{3/4}\right)\right]+C\)', 1)],
  model=r'Two substitutions (\(t=x^{3/2}\), then \(z=\sqrt t=x^{3/4}\)) reduce it to \(\dfrac43\displaystyle\int\frac z{1+z}\,dz\).')
same(R('Q30'), 'Q27')
same(R('Q26 (a)'), 'Q28 (a)')
same(R('Q26 (b) (OR)'), 'Q28 (b) (OR)')
q('29a', 313, 'random-variable', 3, r'\(X\) takes the values 0, 1, 2, 3 with probabilities \(p,\dfrac p3,\dfrac p6,\dfrac p{12}\). (i) Find \(p\). (ii) Find \(P(X\ge1)\). (iii) Find \(E(X)\).',
  scheme=[(r'\(p\left(1+\dfrac13+\dfrac16+\dfrac1{12}\right)=\dfrac{19p}{12}=1\Rightarrow p=\dfrac{12}{19}\)', 1), (r'\(P(X\ge1)=1-p=\dfrac7{19}\)', 1), (r'\(E(X)=\dfrac p3+\dfrac{2p}6+\dfrac{3p}{12}=\dfrac{11p}{12}=\dfrac{11}{19}\)', 1)],
  model=r'The probabilities add to 1, giving \(p=\dfrac{12}{19}\); then \(P(X\ge1)=\dfrac7{19}\) and \(E(X)=\dfrac{11}{19}\).')
q('29b', 313, 'conditional', 3, r'In a city survey, 50% of people prefer public transport, 35% prefer a bicycle and 20% use both. For a person chosen at random, find the probability that (i) they use only public transport, (ii) they use a bicycle, given that they use public transport, (iii) they use neither.',
  scheme=[(r'(i) \(P(T)-P(T\cap B)=0.5-0.2=0.3\)', 1), (r'(ii) \(P(B|T)=\dfrac{0.2}{0.5}=0.4\)', 1), (r'(iii) \(1-P(T\cup B)=1-(0.5+0.35-0.2)=0.35\)', 1)],
  model=r'Use \(P(T)=0.5\), \(P(B)=0.35\), \(P(T\cap B)=0.2\): only transport 0.3, \(P(B|T)=0.4\), neither 0.35.')
same(R('Q27 (a)'), 'Q30 (a)')
same(R('Q27 (b) (OR)'), 'Q30 (b) (OR)')
q(31, 312, 'corner-point', 3, r'The shaded feasible region of an LPP has corners \(O(0,0)\), \(A(0,200)\), \(B(50,250)\), \(C(150,150)\) and \(D(200,0)\). Line \(AB\) meets the \(x\)-axis at \(-200\), line \(BC\) at 300, and line \(CD\) at 200. Write all the constraints.',
  scheme=[(r'Line \(AB\): \(y-x\le200\)', 1), (r'Line \(BC\): \(x+y\le300\); line \(CD\): \(3x+y\le600\)', 1.5), (r'\(x\ge0\), \(y\ge0\)', 0.5)],
  model=r'Each boundary comes from two of its points; the origin is in the region, which fixes each inequality sign: \(y-x\le200\), \(x+y\le300\), \(3x+y\le600\), \(x,y\ge0\).')
same(R('Q33'), 'Q32')
same(R('Q35 (a)'), 'Q33 (a)')
same(R('Q35 (b) (OR)'), 'Q33 (b) (OR)')
q('34a', 307, 'definite', 5, r'Evaluate \(\displaystyle\int_0^{3/2}|x\cos\pi x|\,dx\).',
  scheme=[(r'\(x\cos\pi x\ge0\) on \(\left[0,\tfrac12\right]\) and \(\le0\) on \(\left[\tfrac12,\tfrac32\right]\)', 1), (r'\(\displaystyle\int x\cos\pi x\,dx=\frac{x\sin\pi x}\pi+\frac{\cos\pi x}{\pi^2}=F(x)\)', 2), (r'\(I=\left[F\left(\tfrac12\right)-F(0)\right]-\left[F\left(\tfrac32\right)-F\left(\tfrac12\right)\right]=\left(\dfrac1{2\pi}-\dfrac1{\pi^2}\right)+\dfrac2\pi\)', 1), (r'\(=\dfrac5{2\pi}-\dfrac1{\pi^2}\)', 1)],
  model=r'Split at the zero \(x=\tfrac12\) of \(\cos\pi x\) and integrate by parts on each piece.')
q('34b', 307, 'partial-fractions', 5, r'Find \(\displaystyle\int\frac{dx}{\sin x+\sin2x}\).',
  scheme=[(r'\(\dfrac1{\sin x(1+2\cos x)}=\dfrac{\sin x}{(1-\cos^2x)(1+2\cos x)}\); put \(t=\cos x\): \(-\displaystyle\int\frac{dt}{(1-t)(1+t)(1+2t)}\)', 2), (r'\(\dfrac1{(1-t)(1+t)(1+2t)}=\dfrac{1/6}{1-t}-\dfrac{1/2}{1+t}+\dfrac{4/3}{1+2t}\)', 1.5), (r'\(=\dfrac16\log|1-\cos x|+\dfrac12\log|1+\cos x|-\dfrac23\log|1+2\cos x|+C\)', 1.5)],
  model=r'Multiplying top and bottom by \(\sin x\) turns it into a rational function of \(t=\cos x\), which splits into three partial fractions.')
same(R('Q32'), 'Q35')

same(R('Q36'), 'Q36')
same(R('Q37'), 'Q37')
same(R('Q38'), 'Q38')
P.save()
