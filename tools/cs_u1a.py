"""Unit 1, part A: Python revision (101), Functions (102), Exception handling (103)."""
from cslib import out, mcq, fill, typed, order, review

# ---------------- Chapter 101: Python Revision Tour ----------------
C = 101
out('CS01-slice', C, 'String slicing', 'slicing', 2, 's = "$w"\nprint(s[$a:$b])',
    [dict(w='COMPUTER', a=1, b=5), dict(w='PYTHON', a=2, b=5), dict(w='NETWORK', a=1, b=4), dict(w='DATABASE', a=3, b=7), dict(w='KEYBOARD', a=2, b=6)],
    traps=[('Slice end index is included', '[$a:$b]', '[$a:$b+1]'), ('Index counted from 1', '[$a:$b]', '[$a-1:$b-1]')],
    hints=['Index starts at 0. The slice runs from index $a up to, but not including, index $b.'],
    sol='Indexing starts at 0 and the end index is left out, so <code>s[$a:$b]</code> gives <b>$out</b>.')

out('CS01-slice-step', C, 'String slicing', 'slicing', 3, 's = "$w"\nprint(s[$sl])',
    [dict(w='PROGRAM', sl='::-1'), dict(w='SCIENCE', sl='::2'), dict(w='PYTHON', sl='-3:'), dict(w='BOARDEXAM', sl='1::3'), dict(w='STACK', sl=':-2'), dict(w='NETWORK', sl='5:1:-1')],
    wrong=[('$w', 'Slice step or negative index ignored')],
    hints=['A slice is [start:stop:step]. A negative index counts from the right end, and a negative step walks backwards.'],
    sol='Read the slice as start, stop, step. <code>s[$sl]</code> on "$w" gives <b>$out</b>.', novel=True)

out('CS01-split', C, 'String methods', 'str-methods', 2, 's = "$s"\nw = s.split()\nprint(len(w), w[-1].upper())\nprint("-".join(w[:2]))',
    [dict(s='data is the new oil'), dict(s='practice makes a coder perfect'), dict(s='save water save life'), dict(s='think before you code')],
    traps=[('Negative index counts from the end', 'w[-1]', 'w[1]'), ('Slice end index is included', 'w[:2]', 'w[:3]')],
    hints=['split() with no argument cuts the string at spaces and returns a list of words.', 'w[-1] is the last word. join puts the separator between the items.'],
    sol='split() gives the list of words, w[-1] is the last word, and "-".join(w[:2]) joins the first two words with a hyphen. Output:<pre class="code">$out</pre>')

out('CS01-str-loop', C, 'String traversal', 'str-loop', 3,
    's = "$w"\nr = ""\nfor ch in s:\n    if ch.isupper():\n        r += ch.lower()\n    elif ch.isdigit():\n        r += "*"\n    else:\n        r += ch.upper()\nprint(r)',
    [dict(w='Cbse2027'), dict(w='PyThon3'), dict(w='Exam@12'), dict(w='sQL8x'), dict(w='Ab1cD2')],
    traps=[('Upper and lower branches swapped', 'ch.isupper()', 'ch.islower()'), ('Digit branch skipped', 'r += "*"', 'r += ch'), ('Special characters dropped', 'r += ch.upper()', 'r += ch.upper() if ch.isalpha() else ""')],
    hints=['Take one character at a time and ask which branch it enters: capital, digit, or everything else.', 'upper() leaves symbols such as @ unchanged.'],
    sol='Capitals become small, digits become *, everything else goes through upper() (symbols stay as they are). Output: <b>$out</b>.')

out('CS01-alias', C, 'Lists: aliasing', 'list-alias', 3, 'a = [$x]\nb = a\nb.append($n)\na[0] = a[0] + $k\nprint(a)\nprint(len(b), b[0])',
    [dict(x='4, 7, 1', n=9, k=10), dict(x='2, 5', n=8, k=3), dict(x='10, 20, 30', n=40, k=5), dict(x='6, 1, 3, 8', n=2, k=4)],
    traps=[('Thinks b = a makes a copy', 'b = a', 'b = a[:]')],
    hints=['b = a does not copy the list. Both names point to the same list.'],
    sol='<code>b = a</code> makes a second name for the same list, so the append through b and the change through a both show in one list. Output:<pre class="code">$out</pre>')

out('CS01-append-extend', C, 'List methods', 'list-methods', 2, 'L = [$x]\nL.append([$p, $q])\nL.extend([$p, $q])\nprint(len(L))\nprint(L[$i])',
    [dict(x='1, 2, 3', p=7, q=8, i=3), dict(x='5, 6', p=1, q=2, i=2), dict(x='9, 4, 2, 0', p=3, q=5, i=4), dict(x='8', p=6, q=7, i=1)],
    traps=[('append and extend confused', 'L.append([$p, $q])', 'L.extend([$p, $q])'), ('extend treated as append', 'L.extend([$p, $q])', 'L.append([$p, $q])')],
    hints=['append adds its argument as ONE item, even if it is a list. extend adds each item separately.'],
    sol='append adds the list [$p, $q] as a single item; extend adds $p and $q as two items. Output:<pre class="code">$out</pre>')

out('CS01-list-loop', C, 'List traversal', 'list-loop', 3,
    'L = [$x]\nfor i in range(len(L)):\n    if L[i] % 2 == 0:\n        L[i] //= 2\n    else:\n        L[i] *= 2\nprint(L)',
    [dict(x='4, 7, 10, 3'), dict(x='9, 12, 5, 8'), dict(x='6, 1, 14'), dict(x='11, 20, 2, 15, 8')],
    traps=[('Odd and even branches swapped', '% 2 == 0', '% 2 == 1'), ('// treated as true division', '//= 2', '/= 2')],
    hints=['Even numbers are halved with floor division, odd numbers are doubled.', '// gives an integer result, so there is no .0 in the output.'],
    sol='Even items are floor-divided by 2 and odd items are doubled, in place. Output: <b>$out</b>.')

out('CS01-list-pop', C, 'List methods', 'list-methods', 3, 'L = [$x]\nL.insert($i, $v)\nx = L.pop()\ny = L.pop(0)\nL.sort(reverse=True)\nprint(L, x + y)',
    [dict(x='5, 2, 9, 4', i=1, v=7), dict(x='3, 8, 1', i=0, v=6), dict(x='10, 40, 20, 30', i=2, v=25), dict(x='7, 7, 1, 2', i=3, v=5)],
    traps=[('pop() without an index removes the first item', 'x = L.pop()', 'x = L.pop(0)'), ('insert replaces the item at that index', 'L.insert($i, $v)', 'L[$i] = $v'), ('sort order reversed', 'reverse=True', 'reverse=False')],
    hints=['insert(i, v) pushes the existing items to the right. pop() removes the last item, pop(0) the first.'],
    sol='insert shifts items right, pop() takes the last item, pop(0) the first, then the rest is sorted in descending order. Output: <b>$out</b>.', skill='output', novel=True)

mcq('CS01-tuple', C, 'Tuples and mutability', 'mutability', 2, [
    dict(text='Which statement raises an error?', code='t = (10, 20, [30, 40])',
         right='<code>t[0] = 15</code>', wrong=[('<code>t[2].append(50)</code>', 'Thinks a list inside a tuple cannot change'), ('<code>print(t[1:])</code>', 'Thinks tuples cannot be sliced'), ('<code>t = t + (60,)</code>', 'Thinks joining tuples changes a tuple in place')],
         bad_py=('t = (10, 20, [30, 40])\nt[0] = 15', 'TypeError'), ok_py='t = (10, 20, [30, 40])\nt[2].append(50)\nprint(t[1:])\nt = t + (60,)',
         sol='A tuple is immutable, so an item cannot be assigned. The list inside it is still a list and can change, and <code>t + (60,)</code> builds a new tuple.'),
    dict(text='Which statement raises an error?', code='s = "board"\nL = list(s)',
         right='<code>s[0] = "B"</code>', wrong=[('<code>L[0] = "B"</code>', 'Thinks lists are immutable'), ('<code>s = "B" + s[1:]</code>', 'Thinks building a new string changes the old one'), ('<code>print(s.upper())</code>', 'Thinks upper() changes the string in place')],
         bad_py=('s = "board"\ns[0] = "B"', 'TypeError'), ok_py='s = "board"\nL = list(s)\nL[0] = "B"\ns = "B" + s[1:]\nprint(s.upper())',
         sol='Strings are immutable: an item of a string cannot be assigned. Lists are mutable, and building a new string is always allowed.'),
    dict(text='Which of these data types is mutable?', right='dictionary', wrong=[('string', 'Mutable and immutable types confused'), ('tuple', 'Mutable and immutable types confused'), ('integer', 'Mutable and immutable types confused')],
         sol='Lists and dictionaries are mutable. Strings, tuples and numbers are immutable.')],
    hints=['Immutable types: int, float, str, tuple. Mutable types: list, dict.'])

out('CS01-dict-count', C, 'Dictionaries', 'dict', 3, 's = "$w"\nd = {}\nfor ch in s:\n    d[ch] = d.get(ch, 0) + 1\nprint(len(d), max(d.values()))\nprint(d["$c"])',
    [dict(w='banana', c='a'), dict(w='mississippi', c='s'), dict(w='letter', c='t'), dict(w='google', c='o'), dict(w='success', c='c')],
    traps=[('get() default misread', 'd.get(ch, 0) + 1', 'd.get(ch, 1) + 1'), ('len of a dictionary counts every letter', 'len(d)', 'len(s)')],
    hints=['d.get(ch, 0) gives the count so far, or 0 the first time a letter is seen.', 'len(d) is the number of different letters.'],
    sol='The loop builds a letter-count dictionary. len(d) is the number of different letters and max(d.values()) is the highest count. Output:<pre class="code">$out</pre>')

out('CS01-dict-update', C, 'Dictionaries', 'dict', 2, 'd = {"pen": $p, "ink": $q}\nd["cap"] = d["pen"] + d["ink"]\nd["pen"] = $r\ndel d["ink"]\nprint(d)',
    [dict(p=5, q=3, r=9), dict(p=10, q=20, r=1), dict(p=7, q=7, r=0), dict(p=2, q=6, r=4)],
    traps=[('Assigning to an existing key adds a second item', 'd["pen"] = $r', 'd["pen2"] = $r'), ('cap recalculated after pen changed', 'd["cap"] = d["pen"] + d["ink"]\nd["pen"] = $r', 'd["pen"] = $r\nd["cap"] = d["pen"] + d["ink"]')],
    hints=['Assigning to a key that exists replaces its value. Assigning to a new key adds an item at the end.'],
    sol='cap is computed from the old values, then pen is replaced and ink is deleted. Output: <b>$out</b>.')

out('CS01-operators', C, 'Operators', 'operators', 2, 'a, b = $a, $b\nprint(a // b, a % b, a ** 2)\nprint(a / b)',
    [dict(a=17, b=5), dict(a=9, b=2), dict(a=20, b=8), dict(a=7, b=4), dict(a=15, b=6)],
    traps=[('// treated as true division', 'a // b', 'a / b'), ('% treated as division', 'a % b', 'a // b'), ('/ treated as floor division', 'print(a / b)', 'print(a // b)')],
    hints=['// is floor division, % is the remainder, ** is power, / always gives a float.'],
    sol='// gives the whole-number quotient, % the remainder, ** the power, and / a float. Output:<pre class="code">$out</pre>')

out('CS01-neg-floor', C, 'Operators', 'operators', 4, 'print(-$a // $b, -$a % $b)\nprint(int(-$a / $b))',
    [dict(a=7, b=2), dict(a=11, b=4), dict(a=9, b=5), dict(a=13, b=3)],
    traps=[('Floor division rounds towards zero', '-$a // $b', 'int(-$a / $b)'), ('Remainder takes the sign of the first number', '-$a % $b', '-($a % $b)')],
    hints=['Floor division rounds DOWN, towards minus infinity, so -3.5 becomes -4.', 'The remainder satisfies a = b × (a // b) + (a % b).'],
    sol='Floor division rounds towards minus infinity, and the remainder takes the sign of the divisor. int() just drops the decimal part. Output:<pre class="code">$out</pre>', novel=True)

out('CS01-range', C, 'Loops and range', 'loops', 2, 'for i in range($a, $b, $s):\n    print(i, end="$e")',
    [dict(a=1, b=10, s=3, e=' '), dict(a=2, b=11, s=4, e='#'), dict(a=10, b=2, s=-3, e=' '), dict(a=0, b=9, s=2, e=','), dict(a=5, b=20, s=5, e='-')],
    traps=[('range end is included', 'range($a, $b,', 'range($a, $b + ($s // abs($s)),')],
    wrong=[('$a$e', 'Loop runs once only')],
    hints=['range(start, stop, step) stops BEFORE it reaches stop.', 'end="..." replaces the newline after every print, including the last one.'],
    sol='range($a, $b, $s) starts at $a, moves by $s and stops before $b. The end string is printed after every value. Output: <b>$out</b>')

out('CS01-loop-else', C, 'Loops and range', 'loops', 3, 'for i in range($a, $b):\n    if i % $k == 0:\n        print("Found", i)\n        break\nelse:\n    print("None")\nprint("Done")',
    [dict(a=5, b=9, k=4), dict(a=7, b=10, k=6), dict(a=10, b=14, k=7), dict(a=1, b=4, k=5), dict(a=3, b=8, k=3)],
    traps=[('Loop else runs even after break', '        break\n', ''), ('break ignored', 'break', 'pass')],
    wrong=[('None\nDone', 'Loop else runs when break happens'), ('Done', 'Loop else never runs')],
    hints=['The else of a loop runs only when the loop finishes WITHOUT hitting break.'],
    sol='The else block of a for loop runs only if the loop ends without break. Output:<pre class="code">$out</pre>')

mcq('CS01-random', C, 'random module', 'random', 3, [
    dict(text='Which output is NOT possible?', code='import random\nL = [10, 20, 30, 40, 50]\ni = random.randint(1, 3)\nprint(L[i], L[i + 1])',
         right='<code>10 20</code>', wrong=[('<code>20 30</code>', 'randint range misread'), ('<code>40 50</code>', 'randint excludes its upper limit'), ('<code>30 40</code>', 'randint range misread')],
         sol='randint(1, 3) gives 1, 2 or 3, both ends included. So L[i] can be 20, 30 or 40, never 10.'),
    dict(text='What are the smallest and largest values this can print?', code='import random\nx = random.randrange(2, 10, 2)\nprint(x * 5)',
         right='10 and 40', wrong=[('10 and 50', 'randrange includes its stop value'), ('2 and 10', 'Forgot the multiplication'), ('5 and 45', 'randrange step ignored')],
         sol='randrange(2, 10, 2) picks from 2, 4, 6, 8. The stop value 10 is excluded. Multiplied by 5: 10 to 40.'),
    dict(text='Which statement is true?', code='import random\na = random.random()\nb = random.randint(1, 6)',
         right='<code>a</code> is a float with 0 ≤ a &lt; 1 and <code>b</code> is an integer from 1 to 6', wrong=[('<code>a</code> is an integer 0 or 1', 'random() thought to return an integer'), ('<code>b</code> can be 1 to 5 only', 'randint excludes its upper limit'), ('<code>a</code> can be exactly 1.0', 'random() range misread')],
         sol='random() gives a float in [0, 1). randint(a, b) includes both a and b.')],
    hints=['randint(a, b) includes both ends. randrange(a, b) and range stop before b.'])

review(C, 'slicing', 'String slicing', 'A slice s[start:stop:step] starts at index start and stops just before stop. Index starts at 0; negative indexes count from the right.',
       ['s[1:4]   -> characters at 1, 2, 3', 's[::-1]  -> reversed string', 's[-3:]   -> last three characters'], 'Including the character at the stop index, or counting the first character as index 1.', 'Stop means stop BEFORE. Like a class from 1 to 4 pm: at 4 you are already out.')
review(C, 'str-methods', 'String methods', 'String methods return a NEW string or list; the original string never changes.',
       ['s.split()        -> list of words', '"-".join(list)   -> one string', 's.upper(), s.lower(), s.title()', 's.find(x) -> index or -1, s.count(x)'], 'Expecting s.upper() to change s itself, or forgetting that find() returns -1 when nothing is found.', 'split breaks, join glues. The glue goes in front: glue.join(pieces).')
review(C, 'str-loop', 'Traversing a string', 'A for loop visits one character at a time. Build the answer in a new string, because strings are immutable.',
       ['for ch in s:', 'ch.isupper(), ch.islower(), ch.isdigit(), ch.isalpha()', 'r += ch.upper()'], 'Forgetting that symbols and digits fall into the else branch, where upper() leaves them unchanged.', 'Walk the string with your finger: one character, one branch, one write.')
review(C, 'list-alias', 'Aliasing and copying a list', 'b = a gives the same list a second name. A change through either name shows in both.',
       ['b = a        -> same list', 'b = a[:]     -> a copy', 'b = list(a)  -> a copy'], 'Treating b = a as a copy and tracing two separate lists.', 'One house, two door plates. Repaint through either door and the house is repainted.')
review(C, 'list-methods', 'List methods', 'append adds one item, extend adds many, insert places an item at an index, pop removes and returns an item.',
       ['L.append(x)     -> x as ONE item', 'L.extend([a,b]) -> a and b as two items', 'L.insert(i, x)  -> shifts items right', 'L.pop() last, L.pop(0) first', 'L.sort(reverse=True)'], 'Using append with a list and expecting its items to be added one by one.', 'append = one parcel. extend = open the parcel and add what is inside.')
review(C, 'list-loop', 'Changing a list in a loop', 'To change items in place, loop over the indexes with range(len(L)) and assign to L[i].',
       ['for i in range(len(L)):', '    L[i] = L[i] * 2', 'L[i] //= 2   (floor division, stays int)'], 'Writing a decimal like 2.0 when the code uses //, or swapping the odd and even branches.', 'Index loop to change, item loop to read.')
review(C, 'mutability', 'Mutable and immutable types', 'Lists and dictionaries can be changed in place. Strings, tuples and numbers cannot: any change builds a new object.',
       ['mutable:   list, dict', 'immutable: int, float, str, tuple', 't[0] = 5  -> TypeError for a tuple or string'], 'Thinking a list stored inside a tuple is frozen too. The tuple is fixed, the list inside it is not.', 'Tuple = sealed tiffin box. You cannot swap the boxes, but the curry inside a box can still be stirred.')
review(C, 'dict', 'Dictionaries', 'A dictionary stores key: value pairs. Assigning to an existing key replaces the value; a new key adds a pair.',
       ['d[key] = value', 'd.get(key, default)', 'for k in d:  -> loops over keys', 'len(d) -> number of keys', 'del d[key]'], 'Reading d.get(ch, 0) + 1 as "start at 1 and add 1", or counting len(d) as the number of letters.', 'get(key, 0) + 1 is the tally mark trick: no tally yet means zero, then add one.')
review(C, 'operators', 'Arithmetic operators', '/ always gives a float. // gives the floor (rounds down). % gives the remainder. ** is power.',
       ['17 // 5 -> 3      17 % 5 -> 2', '17 / 5  -> 3.4    2 ** 3 -> 8', '-7 // 2 -> -4     -7 % 2 -> 1'], 'Rounding a negative floor division towards zero: -7 // 2 is -4, not -3.', 'Floor means the floor BELOW you. Below -3.5 is -4.')
review(C, 'loops', 'Loops, range, break and else', 'range(start, stop, step) stops before stop. break leaves the loop at once. The else of a loop runs only if no break happened.',
       ['range(1, 10, 3) -> 1, 4, 7', 'for ...:\n    if cond: break\nelse:\n    runs only without break', 'print(x, end=" ")'], 'Running the loop else after a break, or including the stop value of range.', 'Loop else = "search finished, nothing found".')
review(C, 'random', 'The random module', 'randint includes both ends. randrange and random leave out the upper limit.',
       ['random.randint(1, 6)      -> 1..6', 'random.randrange(2, 10, 2) -> 2, 4, 6, 8', 'random.random()          -> 0 <= x < 1'], 'Leaving out the upper limit of randint, or including the stop of randrange.', 'randINT is INclusive.')

# ---------------- Chapter 102: Functions ----------------
C = 102
out('CS02-default', C, 'Default arguments', 'default-args', 2, 'def f(a, b=$d):\n    return a * b\nprint(f($x), f($x, $y))',
    [dict(d=2, x=5, y=3), dict(d=10, x=4, y=1), dict(d=3, x=3, y=3), dict(d=5, x=2, y=7)],
    traps=[('Default value used even when an argument is passed', 'f($x, $y)', 'f($x)'), ('Default parameter ignored', 'f($x),', 'f($x, 1),')],
    hints=['A default value is used only when the call does not supply that argument.'],
    sol='f($x) uses the default b = $d. f($x, $y) overrides it with $y. Output: <b>$out</b>.')

out('CS02-keyword', C, 'Positional and keyword arguments', 'keyword-args', 3, 'def f(a, b, c=10):\n    print(a - b + c)\nf(b=$p, a=$q)\nf($q, $p, 1)',
    [dict(p=3, q=8), dict(p=5, q=2), dict(p=10, q=4), dict(p=1, q=9)],
    traps=[('Keyword arguments matched by position', 'f(b=$p, a=$q)', 'f($p, $q)'), ('Default parameter ignored', 'print(a - b + c)', 'print(a - b)')],
    hints=['With keyword arguments the NAMES decide which parameter gets which value, not the order.'],
    sol='In f(b=$p, a=$q) the names decide: a = $q, b = $p, c = 10. The second call passes all three by position. Output:<pre class="code">$out</pre>')

mcq('CS02-call-rules', C, 'Positional and keyword arguments', 'keyword-args', 3, [
    dict(text='Which call is NOT valid for this function?', code='def bill(item, qty, rate=10):\n    return qty * rate',
         right='<code>bill(item="pen", 5)</code>', wrong=[('<code>bill("pen", 5)</code>', 'Thinks default parameters must be passed'), ('<code>bill("pen", qty=5, rate=2)</code>', 'Thinks positional and keyword cannot be mixed'), ('<code>bill(qty=5, item="pen")</code>', 'Thinks keyword order must match')],
         bad_py=('def bill(item, qty, rate=10):\n    return qty * rate\nbill(item="pen", 5)', 'SyntaxError'), ok_py='def bill(item, qty, rate=10):\n    return qty * rate\nbill("pen", 5)\nbill("pen", qty=5, rate=2)\nbill(qty=5, item="pen")',
         sol='A positional argument cannot come after a keyword argument. Keyword arguments may be in any order, and a default parameter may be left out.'),
    dict(text='Which function header is NOT valid?',
         right='<code>def f(a=1, b):</code>', wrong=[('<code>def f(a, b=1):</code>', 'Default parameter order rule reversed'), ('<code>def f(a=1, b=2):</code>', 'Thinks only one default is allowed'), ('<code>def f(a, b):</code>', 'Thinks a default is compulsory')],
         bad_py=('def f(a=1, b):\n    pass', 'SyntaxError'), ok_py='def f(a, b=1):\n    pass\ndef g(a=1, b=2):\n    pass',
         sol='Parameters with default values must come after the parameters without defaults.')],
    hints=['Order rule: positional first, keyword after. In a header: non-default first, default after.'])

out('CS02-local', C, 'Scope of variables', 'scope', 2, 'x = $a\ndef f():\n    x = $b\n    print(x)\nf()\nprint(x)',
    [dict(a=10, b=5), dict(a=3, b=30), dict(a=7, b=70), dict(a=100, b=1)],
    traps=[('Local assignment changes the global variable', '    x = $b', '    global x\n    x = $b')],
    hints=['An assignment inside a function creates a LOCAL variable unless the name is declared global.'],
    sol='x = $b inside f creates a local x. The global x is untouched. Output:<pre class="code">$out</pre>')

out('CS02-global', C, 'Scope of variables', 'scope', 3, 'c = $a\ndef add(n):\n    global c\n    c = c + n\n    return c * 2\nr = add($n)\nprint(c, r)',
    [dict(a=10, n=5, w='10 30'), dict(a=1, n=9, w='1 20'), dict(a=20, n=20, w='20 80'), dict(a=7, n=3, w='7 20')],
    wrong=[('$w', 'global keyword ignored')],
    traps=[('Return value mixed up with the global', 'return c * 2', 'return c')],
    hints=['global c means the function works on the variable c defined outside it.'],
    sol='Because of <code>global c</code>, the assignment changes the outer c. The function returns twice the new value. Output: <b>$out</b>.')

out('CS02-mutable-arg', C, 'Passing lists to functions', 'mutable-args', 3, 'def change(L, n):\n    L.append(n)\n    n = n + 10\na = [$x]\nk = $k\nchange(a, k)\nprint(a, k)',
    [dict(x='1, 2', k=5, k10=15), dict(x='7', k=3, k10=13), dict(x='4, 4, 4', k=0, k10=10), dict(x='9, 8', k=20, k10=30)],
    traps=[('Thinks a list argument is copied', 'change(a, k)', 'change(a[:], k)')],
    wrong=[('[$x, $k] $k10', 'Thinks an integer argument changes outside the function')],
    hints=['A list passed to a function is the same list, so append changes the caller\'s list.', 'n = n + 10 only rebinds the local name n.'],
    sol='The list is shared, so the append is visible outside. The integer k is not changed by the assignment to the local n. Output: <b>$out</b>.')

out('CS02-none', C, 'return and None', 'return', 2, 'def f(x):\n    print(x * 2)\ny = f($a)\nprint(y)',
    [dict(a=4, t=8), dict(a=7, t=14), dict(a=10, t=20), dict(a=1, t=2)],
    wrong=[('$t\n$t', 'Printed value mistaken for the return value'), ('$t', 'Forgot that the second print shows None')],
    hints=['A function with no return statement returns None.'],
    sol='f prints $t but has no return statement, so y is None. Output:<pre class="code">$out</pre>')

out('CS02-multi-return', C, 'return and None', 'return', 3, 'def mm(L):\n    return min(L), max(L)\nr = mm([$x])\nprint(r)\nlo, hi = r\nprint(hi - lo, len(r))',
    [dict(x='4, 9, 2, 7'), dict(x='10, 3, 8'), dict(x='5, 5, 6'), dict(x='1, 12, 6, 3')],
    traps=[('Several returned values come back as a list', 'return min(L), max(L)', 'return [min(L), max(L)]'), ('min and max swapped', 'lo, hi = r', 'hi, lo = r')],
    hints=['Values separated by commas in a return statement are packed into a tuple.'],
    sol='return a, b sends back one tuple (a, b). It can be unpacked into two names. Output:<pre class="code">$out</pre>')

out('CS02-convert', C, 'Functions on strings', 'str-func', 3, 'def convert(s):\n    r = ""\n    for i in range(len(s)):\n        if i % 2 == 0:\n            r += s[i].upper()\n        else:\n            r += s[i].lower()\n    return r\nprint(convert("$w"))',
    [dict(w='python'), dict(w='BOARD'), dict(w='ExAm27'), dict(w='chennai'), dict(w='sql db')],
    traps=[('Index counted from 1', 'i % 2 == 0', 'i % 2 == 1')],
    wrong=[('$w', 'Function result ignored')],
    hints=['The first character has index 0, which is even.'],
    sol='Characters at even indexes (0, 2, 4, ...) become capital and the rest small. Output: <b>$out</b>.')

out('CS02-nested', C, 'Function calls', 'calls', 2, 'def sq(x):\n    return x * x\ndef add(a, b):\n    return sq(a) + b\nprint(add($a, sq($b)))',
    [dict(a=2, b=3), dict(a=3, b=4), dict(a=5, b=1), dict(a=1, b=6)],
    traps=[('Missed a nested call', 'return sq(a) + b', 'return a + b'), ('Argument not evaluated before the call', 'add($a, sq($b))', 'add($a, $b)')],
    hints=['Arguments are worked out first. So sq($b) is computed before add starts.'],
    sol='sq($b) is evaluated first and passed as b. Inside add, sq(a) is added to it. Output: <b>$out</b>.')

out('CS02-continue', C, 'Function calls', 'calls', 4, 'def f(n, s=0):\n    for i in range(1, n + 1):\n        if i % $k == 0:\n            continue\n        s += i\n    return s\nprint(f($n), f($n, $m))',
    [dict(k=3, n=6, m=10), dict(k=2, n=7, m=5), dict(k=4, n=9, m=1), dict(k=5, n=10, m=100)],
    traps=[('continue treated as break', 'continue', 'break'), ('Default value used even when an argument is passed', 'f($n, $m)', 'f($n)'), ('range end left out', 'range(1, n + 1)', 'range(1, n)')],
    hints=['continue skips the rest of this round only. The loop goes on with the next i.', 'The second call starts the total at $m, not 0.'],
    sol='Multiples of $k are skipped; all other numbers from 1 to $n are added. The second call starts from s = $m. Output: <b>$out</b>.', novel=True)

order('CS02-arrange', C, 'Defining and calling', 'define', 2, [
    dict(text='Put the lines in order to make a working program.', steps=['def area(l, b):', '    return l * b', 'a = area(4, 5)', 'print("Area:", a)'], sol='The function must be defined before it is called, its body is indented under the header, and the result is stored before it is printed.'),
    dict(text='Put the lines in order to make a working program.', steps=['def greet(name):', '    msg = "Hello " + name', '    return msg', 'print(greet("Augustus"))'], sol='Header first, then the indented body in the order it must run, then the call.'),
    dict(text='Put the lines in order to make a working program.', steps=['def total(L):', '    s = 0', '    for x in L:', '        s += x', '    return s', 'print(total([2, 4, 6]))'], sol='s must be set to 0 before the loop, the return comes after the loop at function level, and the call comes last.')],
    hints=['A function must be defined before the line that calls it.'])

fill('CS02-fill-return', C, 'Defining and calling', 'define', 2, [
    dict(text='Type the missing line so that the function gives the cube of n.', code='def cube(n):\n    ____\nprint(cube(3))', answer='return n ** 3', alts=['return n**3', 'return n*n*n', 'return n * n * n', 'return pow(n, 3)', 'return pow(n,3)'],
         traps=[('print(n ** 3)', 'print used where return is needed'), ('return n * 3', 'Cube confused with multiplying by 3')], sol='The function must send the value back with <code>return n ** 3</code>. print inside the function would make the outer print show None.'),
    dict(text='Type the missing line so that the function gives the larger of a and b.', code='def bigger(a, b):\n    if a > b:\n        return a\n    ____\nprint(bigger(4, 9))', answer='return b', alts=['else: return b'],
         traps=[('print(b)', 'print used where return is needed')], sol='When a is not larger, the function must <code>return b</code>.'),
    dict(text='Type the missing function header. The function is called with one list.', code='____\n    return len(L) * 2\nprint(twice([1, 2, 3]))', answer='def twice(L):', alts=[],
         traps=[('def twice(L)', 'Colon missing after the header'), ('twice(L):', 'def keyword missing')], sol='A header is <code>def name(parameters):</code> with the colon at the end.')],
    hints=['A function gives a value back with return.'])

mcq('CS02-find-error', C, 'Errors in functions', 'func-errors', 3, [
    dict(text='This program has one error. Where is it?', code='def total(a, b)\n    return a + b\nprint(total(2, 3))',
         right='Line 1: the colon after the function header is missing', wrong=[('Line 2: return cannot add two values', 'Syntax of return'), ('Line 3: a function cannot be called inside print', 'Function call inside print'), ('Line 1: parameters must have default values', 'Thinks a default is compulsory')],
         bad_py=('def total(a, b)\n    return a + b\nprint(total(2, 3))', 'SyntaxError'), sol='A function header ends with a colon: <code>def total(a, b):</code>'),
    dict(text='This program has one error. Where is it?', code='def show(n):\n    print(n * 2)\nshow()\nshow(5)',
         right='Line 3: the call does not pass the required argument', wrong=[('Line 2: a function must have a return statement', 'Thinks return is compulsory'), ('Line 4: a function cannot be called twice', 'Thinks a function runs only once'), ('Line 1: n needs a data type', 'Thinks parameters need a declared type')],
         bad_py=('def show(n):\n    print(n * 2)\nshow()\nshow(5)', 'TypeError'), sol='show needs one argument. show() passes none, which raises a TypeError.'),
    dict(text='This program has one error. Where is it?', code='print(square(4))\ndef square(n):\n    return n * n',
         right='Line 1: the function is called before it is defined', wrong=[('Line 3: n * n should be n ** 2', 'Thinks * cannot square a number'), ('Line 2: the name square is a keyword', 'Keywords and identifiers confused'), ('Line 1: print cannot show a returned value', 'Function call inside print')],
         bad_py=('print(square(4))\ndef square(n):\n    return n * n', 'NameError'), sol='Python runs top to bottom. At line 1 the name square does not exist yet, so a NameError is raised.'),
    dict(text='This program has one error. Where is it?', code='def count():\n    n = n + 1\n    return n\nn = 5\nprint(count())',
         right='Line 2: n is treated as local, so it is used before it has a value', wrong=[('Line 4: n must be defined before the function', 'Thinks a global must come before the def'), ('Line 3: a function cannot return a variable', 'Syntax of return'), ('Line 5: count needs an argument', 'Arguments and globals confused')],
         bad_py=('def count():\n    n = n + 1\n    return n\nn = 5\nprint(count())', 'UnboundLocalError'), sol='Assigning to n inside the function makes n local. Reading it on the right side before it has a local value raises UnboundLocalError. The fix is <code>global n</code>.')],
    skill='debug', hints=['Check the header, the call, and the order in which Python meets the lines.'])

mcq('CS02-types', C, 'Types of functions', 'func-types', 1, [
    dict(text='Which of these is a function defined in a module, so it needs an import before use?', right='<code>sqrt()</code>', wrong=[('<code>len()</code>', 'Built-in and module functions confused'), ('<code>print()</code>', 'Built-in and module functions confused'), ('<code>input()</code>', 'Built-in and module functions confused')],
         sol='sqrt() lives in the math module: <code>import math</code> then <code>math.sqrt(x)</code>. len, print and input are built-in.'),
    dict(text='In the code below, what are <code>a</code> and <code>b</code> called?', code='def add(a, b):\n    return a + b\nprint(add(3, 4))', right='Parameters (formal parameters)', wrong=[('Arguments (actual parameters)', 'Parameters and arguments confused'), ('Global variables', 'Scope of parameters'), ('Keywords', 'Keywords and identifiers confused')],
         sol='Names in the function header are parameters. The values 3 and 4 in the call are arguments.'),
    dict(text='Which statement about functions is true?', right='A function can return several values, which arrive as a tuple', wrong=[('A function must always have a return statement', 'Thinks return is compulsory'), ('A function can be called only once', 'Thinks a function runs only once'), ('Variables made inside a function are global by default', 'Local and global scope confused')],
         sol='return a, b packs the values into one tuple. A function without return gives None, can be called any number of times, and its variables are local by default.')],
    hints=['Built-in: always available. Module: needs import. User-defined: written with def.'])

review(C, 'default-args', 'Default arguments', 'A parameter with a default value may be left out of the call. If the call supplies a value, the default is ignored.',
       ['def f(a, b=2):', 'f(5)     -> b is 2', 'f(5, 3)  -> b is 3'], 'Using the default even though the call passed a value.', 'A default is the standby player: it plays only when nobody else turns up.')
review(C, 'keyword-args', 'Positional and keyword arguments', 'Positional arguments are matched by order, keyword arguments by name. Positional ones must come first.',
       ['f(1, 2)         positional', 'f(b=2, a=1)     keyword, any order', 'f(1, b=2)       mixed: positional first', 'def f(a, b=1):  non-default first'], 'Writing a positional argument after a keyword argument, or a non-default parameter after a default one.', 'Names beat positions, but positions always queue first.')
review(C, 'scope', 'Local and global scope', 'A variable assigned inside a function is local. To change an outside variable, declare it with global.',
       ['x = 10\ndef f():\n    x = 5        # local, outer x stays 10', 'def g():\n    global x\n    x = 5        # outer x becomes 5'], 'Thinking an assignment inside a function changes the global variable of the same name.', 'What happens in the function stays in the function, unless you say global.')
review(C, 'mutable-args', 'Passing lists and numbers', 'A list argument is the same list inside the function, so append or item assignment changes it for the caller. Rebinding a name (n = n + 1) changes nothing outside.',
       ['def f(L, n):\n    L.append(n)   # caller sees this\n    n = n + 10    # caller does not'], 'Expecting the integer to change outside, or the list not to.', 'Lend your notebook and friends can write in it. Tell them a number and they cannot change the number in your head.')
review(C, 'return', 'return and None', 'return sends a value back and ends the function. No return means the function gives None. Several values come back as a tuple.',
       ['return a, b   -> the tuple (a, b)', 'x = f()       -> None if f has no return', 'lo, hi = f()  -> unpacking'], 'Confusing a value printed inside the function with the value returned.', 'print shows, return gives.')
review(C, 'str-func', 'Functions that build strings', 'Loop over indexes with range(len(s)), choose by index or by character test, and add to a result string.',
       ['for i in range(len(s)):', '    if i % 2 == 0:  # index 0 is even', '        r += s[i].upper()'], 'Counting the first character as position 1, which flips every branch.', 'Index zero is the hero: it is even.')
review(C, 'calls', 'Tracing function calls', 'Arguments are evaluated first, then the function body runs. continue skips to the next round; break leaves the loop.',
       ['add(2, sq(3))  -> sq(3) runs first', 'continue -> next round', 'break    -> loop over'], 'Treating continue as break, or passing an unevaluated call.', 'Inside brackets first, just like maths.')
review(C, 'define', 'Defining and calling a function', 'def name(parameters): starts a function. The body is indented. The definition must come before the call.',
       ['def area(l, b):\n    return l * b\nprint(area(4, 5))'], 'Leaving out the colon, or using print where return is needed.', 'def, name, brackets, colon. Then indent.')
review(C, 'func-errors', 'Common errors in functions', 'Missing colon gives SyntaxError. A missing argument gives TypeError. Calling before defining gives NameError. Assigning to a global without the global keyword gives UnboundLocalError.',
       ['def f(a, b)      -> SyntaxError (no colon)', 'f()              -> TypeError (argument missing)', 'n = n + 1        -> UnboundLocalError inside a function'], 'Blaming the return line when the header or the call is wrong.', 'Check in this order: header, indentation, call.')
review(C, 'func-types', 'Types of functions', 'Built-in functions are always available. Module functions need import. User-defined functions are written with def. Header names are parameters; values in the call are arguments.',
       ['built-in: len(), print(), input(), int()', 'module:   math.sqrt(), random.randint()', 'user:     def myfunc():'], 'Calling parameters arguments and the other way round.', 'Parameter = Placeholder. Argument = Actual value.')

# ---------------- Chapter 103: Exception Handling ----------------
C = 103
out('CS03-flow', C, 'try, except, else, finally', 'try-flow', 3, 'try:\n    x = $a\n    y = $b\n    print(x // y)\n    print("A")\nexcept ZeroDivisionError:\n    print("B")\nelse:\n    print("C")\nfinally:\n    print("D")\nprint("E")',
    [dict(a=10, b=0), dict(a=12, b=4), dict(a=7, b=0), dict(a=9, b=2), dict(a=0, b=5)],
    traps=[('finally skipped', '    print("D")', '    pass'), ('else block skipped', '    print("C")', '    pass')],
    wrong=[('A\nB\nD\nE', 'Lines after the error in try still run'), ('B\nC\nD\nE', 'else runs after an exception too'), ('B\nD', 'Program stops after a handled exception')],
    hints=['If a line in try raises an exception, the REST of the try block is skipped.', 'else runs only when try had no exception. finally always runs.'],
    sol='When an exception happens, the rest of try is skipped and the matching except runs. else runs only without an exception; finally runs always; then the program continues. Output:<pre class="code">$out</pre>')

out('CS03-which', C, 'Choosing the except block', 'except-match', 3, 'L = [$x]\ntry:\n    print(L[$i] + int("$s"))\nexcept IndexError:\n    print("index")\nexcept ValueError:\n    print("value")\nexcept Exception:\n    print("other")\nprint("end")',
    [dict(x='4, 5, 6', i=5, s='7'), dict(x='4, 5, 6', i=1, s='ten'), dict(x='4, 5, 6', i=2, s='3'), dict(x='"a", "b"', i=0, s='2'), dict(x='1, 2', i=3, s='x')],
    wrong=[('index\nend', 'Wrong exception matched'), ('value\nend', 'Wrong exception matched'), ('other\nend', 'Wrong exception matched'), ('index\nvalue\nend', 'More than one except block runs')],
    hints=['Python evaluates L[$i] first, then int("$s"), then the +.', 'Only the FIRST matching except block runs.'],
    sol='Evaluate left to right: the index, then int(), then the addition. The first exception raised picks its except block, and only that block runs. Output:<pre class="code">$out</pre>', mode='mcq')

_EXC = [('print(int("abc"))', 'ValueError', 'the text cannot be converted to an integer'), ('print(10 / 0)', 'ZeroDivisionError', 'division by zero'), ('L = [1, 2, 3]\nprint(L[5])', 'IndexError', 'the index is outside the list'),
        ('d = {"a": 1}\nprint(d["b"])', 'KeyError', 'the key is not in the dictionary'), ('print("2" + 2)', 'TypeError', 'a string and an integer cannot be added'), ('print(total)', 'NameError', 'the name was never defined'),
        ('f = open("nofile.txt")', 'FileNotFoundError', 'the file does not exist'), ('import maths', 'ModuleNotFoundError', 'there is no module of that name')]
_NAMES = [e[1] for e in _EXC]
mcq('CS03-name', C, 'Built-in exceptions', 'exc-names', 2, [
    dict(text='Which exception does this code raise?', code=c, right='<code>%s</code>' % n, wrong=[('<code>%s</code>' % w, 'Exception names confused') for w in [x for x in _NAMES if x != n][k % 5:k % 5 + 3]], bad_py=(c, n),
         sol='<code>%s</code>: %s.' % (n, why)) for k, (c, n, why) in enumerate(_EXC)],
    hints=['ValueError: right type, wrong value. TypeError: wrong type. IndexError: list position. KeyError: dictionary key. NameError: unknown name.'])

typed('CS03-name-type', C, 'Built-in exceptions', 'exc-names', 3, [
    dict(text='Type the name of the exception this code raises.', code=c, answer=n, sol='<code>%s</code>: %s.' % (n, why), note='Type the exception name, for example NameError.',
         traps=[(w, 'Exception names confused') for w in _NAMES if w != n], err='Exception names confused') for c, n, why in _EXC[:6]], skill='recall',
    hints=['Ask what went wrong: the type, the value, the position, the key or the name.'])

mcq('CS03-rules', C, 'try, except, else, finally', 'try-flow', 2, [
    dict(text='When does the <code>finally</code> block run?', right='Always, whether or not an exception happened', wrong=[('Only when an exception happened', 'finally confused with except'), ('Only when no exception happened', 'finally confused with else'), ('Only if there is no except block', 'Role of finally')],
         sol='finally always runs. It is used for clean-up such as closing a file.'),
    dict(text='When does the <code>else</code> block of a try statement run?', right='Only when the try block raised no exception', wrong=[('Whenever the except block has run', 'else runs after an exception too'), ('Always, like finally', 'finally confused with else'), ('Only when the exception was not handled', 'Role of else')],
         sol='else runs only if try finished without any exception.'),
    dict(text='Which statement is true?', right='A try block can have several except blocks, and only the first matching one runs', wrong=[('A try block can have only one except block', 'Thinks only one except is allowed'), ('All matching except blocks run in turn', 'More than one except block runs'), ('except blocks must come after finally', 'Order of try clauses')],
         sol='Several except blocks are allowed. Python uses the first one that matches the exception. The order is try, except, else, finally.'),
    dict(text='What does the keyword <code>raise</code> do?', right='It makes an exception happen on purpose', wrong=[('It handles an exception', 'raise confused with except'), ('It ignores an exception', 'raise confused with pass'), ('It prints an error message and continues', 'raise treated like print')],
         sol='raise triggers an exception, for example <code>raise ValueError("bad age")</code>. It is handled by an except block further out, if there is one.')],
    hints=['try: risky code. except: what to do on error. else: no error. finally: always.'])

fill('CS03-fill', C, 'Choosing the except block', 'except-match', 2, [
    dict(text='Type the missing exception name so that the error is handled.', code='try:\n    print(10 // 0)\nexcept ____:\n    print("cannot divide")', answer='ZeroDivisionError', alts=['Exception', 'ArithmeticError'],
         traps=[('ValueError', 'Exception names confused'), ('ZeroError', 'Exception names confused')], sol='Dividing by zero raises <code>ZeroDivisionError</code>.'),
    dict(text='Type the missing exception name so that the error is handled.', code='try:\n    n = int("ten")\n    print(n)\nexcept ____:\n    print("not a number")', answer='ValueError', alts=['Exception'],
         traps=[('TypeError', 'Exception names confused'), ('NameError', 'Exception names confused')], sol='int() gets a string, which is the right type, but the value cannot be converted: <code>ValueError</code>.'),
    dict(text='Type the missing keyword. The last message must print whether or not an error happens.', code='try:\n    print(5 // 0)\nexcept ZeroDivisionError:\n    print("error")\n____:\n    print("closing")', answer='finally', alts=[],
         traps=[('else', 'finally confused with else')], sol='<code>finally</code> always runs. An else block would be skipped here, because an error happened.')],
    hints=['Name the error exactly: ZeroDivisionError, ValueError, TypeError, IndexError, KeyError, NameError.'])

out('CS03-raise', C, 'Raising exceptions', 'raise', 3, 'def check(age):\n    if age < 0:\n        raise ValueError("bad age")\n    return age\ntry:\n    print(check($a))\n    print(check($b))\n    print("ok")\nexcept ValueError as e:\n    print("Error:", e)',
    [dict(a=15, b=-2), dict(a=-1, b=20), dict(a=17, b=18), dict(a=0, b=-5)],
    traps=[('raise treated like print', 'raise ValueError("bad age")', 'print("bad age")')],
    wrong=[('$a\nError: bad age\nok', 'Lines after the error in try still run')],
    hints=['raise leaves the function at once and jumps to the matching except block.', 'e holds the message given to ValueError.'],
    sol='raise stops the function and the rest of the try block; control jumps to except, where e is the message. Output:<pre class="code">$out</pre>')

order('CS03-arrange', C, 'try, except, else, finally', 'try-flow', 2, [
    dict(text='Put the lines in order to make a working program.', steps=['try:', '    n = int("42")', 'except ValueError:', '    print("not a number")', 'else:', '    print("ok", n)', 'finally:', '    print("done")'], sol='The fixed order is try, except, else, finally, each followed by its indented block.'),
    dict(text='Put the lines in order to make a working program.', steps=['L = [3, 6, 9]', 'try:', '    print(L[5])', 'except IndexError:', '    print("no such item")', 'finally:', '    print("bye")'], sol='The list is made first. The risky line goes inside try, its handler follows, and finally comes last.')],
    hints=['Order of the clauses: try, except, else, finally.'])

review(C, 'try-flow', 'try, except, else, finally', 'Code that may fail goes in try. If a line fails, the rest of try is skipped and the matching except runs. else runs only when nothing failed. finally always runs.',
       ['try:\n    risky code\nexcept SomeError:\n    handle it\nelse:\n    no error happened\nfinally:\n    always runs'], 'Continuing with the remaining lines of try after the error, or running else after an except.', 'Try, Except, Else, Finally: "Try Eating Every Fruit". else = all went well, finally = wash your hands anyway.')
review(C, 'except-match', 'Which except block runs', 'Python checks the except blocks from top to bottom and runs only the first one that matches the exception raised.',
       ['except IndexError:', 'except ValueError:', 'except Exception:   # catches anything left'], 'Running two except blocks, or choosing by the last error instead of the first one raised.', 'First match wins, the rest are ignored. Put the general Exception last.')
review(C, 'exc-names', 'Built-in exceptions', 'Each exception name says what went wrong.',
       ['ValueError          int("abc")', 'TypeError           "2" + 2', 'ZeroDivisionError   10 / 0', 'IndexError          L[99]', 'KeyError            d["missing"]', 'NameError           undefined name', 'FileNotFoundError   open("nofile.txt")'], 'Mixing ValueError (right type, bad value) with TypeError (wrong type).', 'Index for lists, Key for dictionaries, Name for variables.')
review(C, 'raise', 'Raising an exception', 'raise creates an exception on purpose. The function stops at once and control jumps to the nearest matching except.',
       ['raise ValueError("bad age")', 'except ValueError as e:\n    print(e)   # bad age'], 'Thinking the lines after raise, or the rest of the try block, still run.', 'raise is the referee\'s whistle: play stops right there.')
