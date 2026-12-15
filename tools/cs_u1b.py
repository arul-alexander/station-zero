"""Unit 1, part B: Text files (104), Binary files (105), CSV files (106), Stack (107)."""
from cslib import out, mcq, fill, typed, order, review

# ---------------- Chapter 104: Text Files ----------------
C = 104
POEM = {'poem.txt': '$l1\n$l2\n$l3\n'}
P3 = [dict(l1='Rain falls', l2='The river runs', l3='Sea waits'), dict(l1='Code runs', l2='Bugs hide well', l3='Tests find them'), dict(l1='Wake early', l2='Read one chapter', l3='Rest'), dict(l1='Type it', l2='Run the file', l3='Read the error')]

out('CS04-read-n', C, 'read()', 'read', 2, 'f = open("poem.txt")\na = f.read($n)\nb = f.read()\nf.close()\nprint(a)\nprint(len(b))',
    [dict(p, n=n) for p, n in zip(P3, [4, 6, 3, 5])], files=POEM,
    traps=[('read(n) reads n lines', 'f.read($n)', '"".join(f.readline() for i in range($n)).strip()'), ('Newline character not counted', 'len(b)', 'len(b.replace("\\n", ""))'), ('Second read starts again from the beginning', 'b = f.read()', 'f.seek(0)\nb = f.read()')],
    hints=['read(n) reads n CHARACTERS. The next read continues from where the last one stopped.', 'Each line in the file ends with a newline character, and it counts as one character.'],
    sol='read($n) takes the first $n characters. The second read() gets everything left, including one newline at the end of each line. Output:<pre class="code">$out</pre>')

out('CS04-readline', C, 'readline() and readlines()', 'readline', 2, 'f = open("poem.txt")\na = f.readline()\nb = f.readlines()\nf.close()\nprint(len(a), len(b))\nprint(b[-1].strip())',
    P3, files=POEM,
    traps=[('readline and readlines confused', 'a = f.readline()\nb = f.readlines()', 'b = f.readlines()\na = f.readline()\nb = b or [""]'), ('Newline character not counted', 'len(a)', 'len(a.strip())'), ('readlines starts again from the first line', 'b = f.readlines()', 'f.seek(0)\nb = f.readlines()')],
    hints=['readline() returns ONE line as a string, with its newline. readlines() returns the REMAINING lines as a list.'],
    sol='readline() gives the first line including its newline, so its length is one more than the visible characters. readlines() then returns the remaining two lines as a list. Output:<pre class="code">$out</pre>')

out('CS04-first-letter', C, 'Reading line by line', 'line-loop', 3, 'f = open("story.txt")\nc = 0\nfor line in f:\n    if line[0] == "$ch":\n        c += 1\nf.close()\nprint(c)',
    [dict(t='The sun rose.\ntime moved on.\nThen it set.\nNight came.\n', ch='T'), dict(t='A cat sat.\nan owl flew.\nA dog ran.\nAll slept.\n', ch='A'), dict(t='We code.\nwe test.\nwe fix.\nWe ship.\n', ch='w'), dict(t='Stack up.\nPop it.\npush again.\nPeek.\n', ch='P')],
    files={'story.txt': '$t'},
    traps=[('Comparison thought to ignore case', 'line[0] == "$ch"', 'line[0].upper() == "$ch".upper()'), ('Counts lines that contain the letter anywhere', 'line[0] == "$ch"', '"$ch" in line')],
    hints=['line[0] is the first character of each line. Capital and small letters are different characters.'],
    sol='The loop reads one line at a time and compares only the first character, case-sensitively. Count: <b>$out</b>.')

out('CS04-word-count', C, 'Working with words', 'words', 3, 'f = open("note.txt")\nc = 0\nfor w in f.read().split():\n    if w == "$w":\n        c += 1\nf.close()\nprint(c)',
    [dict(t='the cat and the other cat\nsaw The mat then left\n', w='the'), dict(t='is this his list\nthis is it\n', w='is'), dict(t='to do or not to do\ntoday we do\n', w='to'), dict(t='an ant and an animal\nran an errand\n', w='an')],
    files={'note.txt': '$t'},
    traps=[('Counts the word inside other words too', 'w == "$w"', '"$w" in w'), ('Comparison thought to ignore case', 'w == "$w"', 'w.lower() == "$w"'), ('split() works on the first line only', 'f.read().split()', 'f.readline().split()')],
    hints=['read().split() gives every word in the whole file. == needs the whole word to match exactly.'],
    sol='split() breaks the whole file into words at spaces and newlines. Only words exactly equal to "$w" are counted: <b>$out</b>.')

out('CS04-vowels', C, 'Working with words', 'words', 3, 'f = open("line.txt")\ns = f.read()\nf.close()\nv = u = 0\nfor ch in s:\n    if ch in "aeiouAEIOU":\n        v += 1\n    if ch.isupper():\n        u += 1\nprint(v, u, len(s.split()))',
    [dict(t='Open The File\n'), dict(t='Read And Write\n'), dict(t='I Am Online\n'), dict(t='Use Each Idea Once\n')], files={'line.txt': '$t'},
    traps=[('Capital vowels not counted', '"aeiouAEIOU"', '"aeiou"'), ('if and elif confused', '    if ch.isupper():', '    elif ch.isupper():')],
    hints=['The two ifs are separate tests, so a capital vowel is counted in both.'],
    sol='Every character is tested twice: is it a vowel, and is it a capital. A capital vowel adds to both counts. Output: <b>$out</b>.')

mcq('CS04-modes', C, 'File modes', 'modes', 2, [
    dict(text='A file <code>data.txt</code> already has 5 lines. What happens after this code runs?', code='f = open("data.txt", "w")\nf.write("new")\nf.close()',
         right='The old 5 lines are erased and the file holds only <code>new</code>', wrong=[('<code>new</code> is added after the 5 lines', 'w mode thought to keep old content'), ('An error occurs because the file exists', 'Thinks w mode fails on an existing file'), ('<code>new</code> is written at the top and the 5 lines stay', 'w mode thought to keep old content')],
         sol='Mode "w" empties an existing file before writing. To keep the old content, use "a".'),
    dict(text='Which mode adds new data at the end of a file without erasing it, and creates the file if it is missing?', right='<code>"a"</code>', wrong=[('<code>"w"</code>', 'w mode thought to keep old content'), ('<code>"r"</code>', 'Read mode thought to allow writing'), ('<code>"r+"</code>', 'r+ thought to create a missing file')],
         sol='"a" is append mode. "w" erases, "r" only reads, and "r+" reads and writes but needs the file to exist.'),
    dict(text='The file <code>marks.txt</code> does not exist. Which statement raises an error?', right='<code>open("marks.txt", "r")</code>', wrong=[('<code>open("marks.txt", "w")</code>', 'Thinks w mode needs an existing file'), ('<code>open("marks.txt", "a")</code>', 'Thinks a mode needs an existing file'), ('<code>open("marks.txt", "w+")</code>', 'Thinks w+ mode needs an existing file')],
         bad_py=('open("marks.txt", "r")', 'FileNotFoundError'), ok_py='open("m1.txt", "w").close()\nopen("m2.txt", "a").close()\nopen("m3.txt", "w+").close()',
         sol='Reading a file that does not exist raises FileNotFoundError. The write and append modes create the file.'),
    dict(text='What is the default mode when a file is opened with <code>open("a.txt")</code>?', right='Read mode, as a text file (<code>"r"</code> or <code>"rt"</code>)', wrong=[('Write mode', 'Default file mode'), ('Append mode', 'Default file mode'), ('Read mode, as a binary file', 'Text and binary modes confused')],
         sol='The default is "r": read, text.')],
    hints=['r reads (file must exist). w writes after erasing. a adds at the end. A + adds the other ability.'])

out('CS04-write-append', C, 'File modes', 'modes', 3, 'f = open("log.txt", "w")\nf.write("$a\\n")\nf.close()\nf = open("log.txt", "$m")\nf.write("$b\\n")\nf.write("$c\\n")\nf.close()\nf = open("log.txt")\nL = f.readlines()\nf.close()\nprint(len(L), L[0].strip())',
    [dict(a='start', b='load', c='save', m='a', o='w'), dict(a='one', b='two', c='three', m='w', o='a'), dict(a='red', b='green', c='blue', m='a', o='w'), dict(a='up', b='down', c='left', m='w', o='a')],
    traps=[('w and a modes confused', 'open("log.txt", "$m")', 'open("log.txt", "$o")')],
    wrong=[('1 $a', 'Thinks a closed file cannot be written again')],
    hints=['Opening in "w" wipes the file. Opening in "a" keeps what is there and writes after it.'],
    sol='The second open uses mode "$m". In "w" the first line is erased; in "a" it is kept. Output: <b>$out</b>.')

out('CS04-seek-tell', C, 'seek() and tell()', 'seek', 3, 'f = open("data.txt")\nf.read($n)\nprint(f.tell())\nf.seek($k)\nprint(f.read($m))\nf.close()',
    [dict(t='PROGRAMMING', n=4, k=3, m=4), dict(t='KEYBOARDS', n=2, k=0, m=3), dict(t='DATABASE', n=5, k=4, m=4), dict(t='NETWORKING', n=3, k=7, m=3)], files={'data.txt': '$t'},
    traps=[('seek counted from the current position', 'f.seek($k)', 'f.seek(f.tell() + $k)'), ('tell counts from 1', 'print(f.tell())', 'print(f.tell() + 1)'), ('seek position counted from 1', 'f.seek($k)', 'f.seek($k - 1 if $k else 0)')],
    hints=['tell() gives the current position, counted from 0. seek(k) jumps to position k from the START of the file.'],
    sol='After reading $n characters the pointer is at $n. seek($k) moves it to position $k from the beginning, and read($m) takes $m characters from there. Output:<pre class="code">$out</pre>')

out('CS04-writelines', C, 'write() and writelines()', 'write', 3, 'L = ["$a", "$b", "$c"]\nwith open("out.txt", "w") as f:\n    f.writelines(L)\nwith open("out.txt") as f:\n    data = f.read()\nprint(data)\nprint(len(data.split()))',
    [dict(a='red', b='green', c='blue'), dict(a='10', b='20', c='30'), dict(a='up ', b='and ', c='down'), dict(a='a\\n', b='b\\n', c='c')],
    traps=[('writelines adds a newline after each item', 'f.writelines(L)', 'f.writelines(x + "\\n" for x in L)'), ('writelines adds a space between items', 'f.writelines(L)', 'f.write(" ".join(L))')],
    hints=['writelines() writes the strings one after another. It adds nothing between them.'],
    sol='writelines() writes each string exactly as it is, with no newline or space added. Output:<pre class="code">$out</pre>')

fill('CS04-fill', C, 'Opening and closing files', 'open', 2, [
    dict(text='Type the missing mode so that the program runs.', code='f = open("a.txt", ____)\nf.write("hi")\nf.close()\nprint(open("a.txt").read())', answer='"w"', alts=["'w'", '"a"', "'a'", '"w+"', "'w+'"],
         traps=[('"r"', 'Read mode thought to allow writing'), ('w', 'Mode written without quotes')], sol='Writing needs a write mode such as <code>"w"</code>. The mode is a string, so it needs quotes.'),
    dict(text='Type the missing method name. It must give all lines of the file as a list.', code='f = open("a.txt")\nL = f.____()\nf.close()\nprint(len(L))', files={'a.txt': 'one\ntwo\nthree\n'}, answer='readlines', alts=[],
         traps=[('readline', 'readline and readlines confused'), ('read', 'read() thought to return a list')], sol='<code>readlines()</code> returns a list with one string per line.'),
    dict(text='Type the missing keyword. The file must close by itself when the block ends.', code='____ open("a.txt") as f:\n    print(f.read())', files={'a.txt': 'hello'}, answer='with', alts=[],
         traps=[('open', 'with statement syntax')], sol='<code>with open(...) as f:</code> closes the file automatically at the end of the block.'),
    dict(text='Type the missing method name so that the data is saved and the file is released.', code='f = open("a.txt", "w")\nf.write("done")\nf.____()\nprint(open("a.txt").read())', answer='close', alts=[],
         traps=[('exit', 'Method name recall'), ('end', 'Method name recall')], show_out=False, sol='<code>close()</code> writes anything still in the buffer and releases the file.')],
    hints=['Modes are strings in quotes. Methods: read(), readline(), readlines(), write(), writelines(), close().'])

order('CS04-arrange', C, 'Opening and closing files', 'open', 2, [
    dict(text='Put the lines in order to count the lines of a file.', files={'story.txt': 'a\nb\nc\n'}, steps=['with open("story.txt") as f:', '    lines = f.readlines()', '    n = len(lines)', 'print("Lines:", n)'], sol='Open with with, read inside the block, count, then print after the block.'),
    dict(text='Put the lines in order to write a file and then read it back.', steps=['f = open("marks.txt", "w")', 'f.write("90")', 'f.close()', 'f = open("marks.txt")', 'print(f.read())'], sol='Open for writing, write, close so the data is saved, open again for reading, then read.')],
    hints=['A file must be opened before use and closed after writing.'])

mcq('CS04-concepts', C, 'Text files: ideas', 'text-ideas', 1, [
    dict(text='What does <code>f.read()</code> return for a text file?', right='One string holding the whole file', wrong=[('A list of lines', 'read() thought to return a list'), ('A list of words', 'read() thought to return a list'), ('The first line only', 'read and readline confused')], sol='read() returns the whole file as a single string. readlines() returns a list of lines.'),
    dict(text='Which statement about text and binary files is true?', right='A text file stores characters and each line ends with an end-of-line character', wrong=[('A text file cannot be opened in Notepad', 'Text and binary files confused'), ('A binary file stores every value as readable characters', 'Text and binary files confused'), ('Text files are always faster to process than binary files', 'Text and binary files confused')], sol='Text files hold readable characters with an EOL character after each line. Binary files hold data in the same form as in memory, with no line translation.'),
    dict(text='Why should a file be closed after writing?', right='So that data still in the buffer is written to disk and the file is released', wrong=[('So that the file is deleted from memory and disk', 'Purpose of close()'), ('Because Python cannot open another file otherwise', 'Purpose of close()'), ('To convert the file to binary', 'Purpose of close()')], sol='close() flushes the buffer to disk and frees the file. A with block does this automatically.'),
    dict(text='Which is an absolute path?', right='<code>C:\\\\school\\\\cs\\\\notes.txt</code>', wrong=[('<code>notes.txt</code>', 'Absolute and relative paths confused'), ('<code>cs\\\\notes.txt</code>', 'Absolute and relative paths confused'), ('<code>..\\\\notes.txt</code>', 'Absolute and relative paths confused')], sol='An absolute path starts from the root (the drive). A relative path starts from the current folder.')],
    hints=['read gives a string, readline a string for one line, readlines a list.'])

review(C, 'read', 'read()', 'read() returns the whole file as one string. read(n) returns the next n characters. Each read continues from where the last one stopped.',
       ['f.read()    -> everything that is left', 'f.read(5)   -> the next 5 characters', '"\\n" counts as one character'], 'Reading n lines instead of n characters, or forgetting that the newline is a character.', 'The file pointer is a bookmark: every read moves it forward.')
review(C, 'readline', 'readline() and readlines()', 'readline() returns the next line as a string, including its newline. readlines() returns all remaining lines as a list of strings.',
       ['f.readline()   -> "first line\\n"', 'f.readlines()  -> ["line2\\n", "line3\\n"]', 'line.strip()   -> removes the newline'], 'Mixing the two, or forgetting the newline when finding the length of a line.', 'readline = one line. readlineS = lineS, a list.')
review(C, 'line-loop', 'Reading line by line', 'for line in f: gives one line per round. line[0] is its first character. Comparisons are case-sensitive.',
       ['for line in f:', '    if line[0] == "T":', '        count += 1'], 'Counting "the" lines when the test is for capital "T".', 'Python sees T and t as two different letters, like two different roll numbers.')
review(C, 'words', 'Counting words and characters', 'read().split() gives every word in the file. Use == for a whole-word match and in for a part match.',
       ['words = f.read().split()', 'if w == "the":      # whole word', 'if ch in "aeiouAEIOU":  # vowel test'], 'Using in when the question asks for the whole word, which also counts "then" and "other".', '== is an exact twin. in is a family resemblance.')
review(C, 'modes', 'File modes', 'r reads and needs the file to exist. w erases the file and writes. a adds at the end. A plus sign adds the other ability; b means binary.',
       ['"r"  read (default)       "r+" read and write', '"w"  write, erases first  "w+" write and read', '"a"  append at the end    "a+" append and read'], 'Expecting "w" to keep the old content.', 'w = wipe, a = add.')
review(C, 'seek', 'seek() and tell()', 'tell() gives the position of the file pointer, counted from 0. seek(n) moves the pointer to position n from the start.',
       ['f.tell()    -> current position', 'f.seek(0)   -> back to the beginning', 'f.seek(4); f.read(3) -> characters 4, 5, 6'], 'Adding the seek value to the current position instead of counting from the start.', 'tell = "where am I?", seek = "go to seat number n".')
review(C, 'write', 'write() and writelines()', 'write(s) writes one string. writelines(L) writes every string of a list. Neither adds a newline.',
       ['f.write("hello\\n")', 'f.writelines(["a\\n", "b\\n"])'], 'Expecting writelines to put each item on its own line.', 'Python writes what you give, nothing more. Want a new line? Add \\n yourself.')
review(C, 'open', 'Opening and closing files', 'open(name, mode) returns a file object. close() saves and releases it. A with block closes the file automatically.',
       ['f = open("a.txt", "w")\nf.write("hi")\nf.close()', 'with open("a.txt") as f:\n    data = f.read()'], 'Leaving the quotes off the mode, or forgetting to close after writing.', 'with = automatic door: it closes behind you.')
review(C, 'text-ideas', 'Text files: key ideas', 'A text file stores characters in lines ending with an EOL character. A binary file stores raw bytes. An absolute path starts at the root; a relative path starts at the current folder.',
       ['text:   .txt, .py, .csv   readable', 'binary: .dat, images     not readable', 'absolute: C:\\school\\a.txt', 'relative: notes\\a.txt'], 'Saying read() returns a list. It returns one string.', 'Absolute = full postal address. Relative = "two houses down from here".')

# ---------------- Chapter 105: Binary Files ----------------
C = 105
out('CS05-dump-load', C, 'dump() and load()', 'pickle', 2, 'import pickle\nrec = [$r, "$n", $m]\nf = open("stu.dat", "wb")\npickle.dump(rec, f)\nf.close()\nf = open("stu.dat", "rb")\nx = pickle.load(f)\nf.close()\nprint(x[1], x[2] + 5, len(x))',
    [dict(r=101, n='Asha', m=88, m5='885'), dict(r=7, n='Ravi', m=45, m5='455'), dict(r=23, n='Meena', m=70, m5='705'), dict(r=9, n='John', m=95, m5='955')],
    wrong=[('$n $m5 3', 'Thinks pickle stores every value as text')],
    traps=[('Index counted from 1', 'x[1], x[2] + 5', 'x[0], x[1] * 1')],
    hints=['load() gives back the same object that was dumped: a list with the same items and types.'],
    sol='pickle keeps the object exactly as it was. x is the list again, with the name as a string and the marks as an integer. Output: <b>$out</b>.')

out('CS05-loop', C, 'Reading all records', 'eof-loop', 3,
    'import pickle\ndata = [[1, "Anu", $a], [2, "Ben", $b], [3, "Cia", $c]]\nf = open("m.dat", "wb")\nfor r in data:\n    pickle.dump(r, f)\nf.close()\nf = open("m.dat", "rb")\nn = 0\ntry:\n    while True:\n        r = pickle.load(f)\n        if r[2] > $k:\n            n += 1\n            print(r[1])\nexcept EOFError:\n    f.close()\nprint(n)',
    [dict(a=80, b=60, c=75, k=70), dict(a=50, b=50, c=90, k=50), dict(a=33, b=95, c=40, k=35), dict(a=70, b=71, c=69, k=70)],
    traps=[('> treated as >=', 'r[2] > $k', 'r[2] >= $k'), ('Comparison direction reversed', 'r[2] > $k', 'r[2] < $k'), ('Loop stops after the first record', 'while True:', 'for i in range(1):')],
    hints=['Each load() reads the next record. When the file ends, load() raises EOFError, which ends the loop.'],
    sol='Three records were dumped one by one, so three loads succeed and the fourth raises EOFError. Names with marks above $k are printed, then the count. Output:<pre class="code">$out</pre>')

out('CS05-one-load', C, 'dump() and load()', 'pickle', 3, 'import pickle\nf = open("it.dat", "wb")\nfor r in [["pen", $a], ["ink", $b], ["pad", $c]]:\n    pickle.dump(r, f)\nf.close()\nf = open("it.dat", "rb")\nx = pickle.load(f)\ny = pickle.load(f)\nf.close()\nprint(x)\nprint(len(x), y[1])',
    [dict(a=5, b=20, c=35), dict(a=12, b=8, c=50), dict(a=9, b=9, c=1), dict(a=30, b=15, c=45)],
    traps=[('One load reads the whole file', 'x = pickle.load(f)\ny = pickle.load(f)', 'f.close()\nf = open("it.dat", "rb")\nx = [pickle.load(f), pickle.load(f), pickle.load(f)]\ny = x[1]'), ('Second load reads the first record again', 'y = pickle.load(f)', 'y = x')],
    hints=['One dump stores one object. One load reads back exactly one object, in the order they were written.'],
    sol='The three lists were dumped separately. The first load returns only the first list; the second load returns the second. Output:<pre class="code">$out</pre>')

out('CS05-update', C, 'Updating records', 'update', 4,
    'import pickle\nf = open("s.dat", "wb")\npickle.dump([[1, $a], [2, $b], [3, $c]], f)\nf.close()\nf = open("s.dat", "rb")\nL = pickle.load(f)\nf.close()\nfor r in L:\n    if r[0] == $roll:\n        r[1] += $add\nf = open("s.dat", "wb")\npickle.dump(L, f)\nf.close()\nf = open("s.dat", "rb")\nM = pickle.load(f)\nf.close()\nprint(len(M), M[$roll - 1][1], sum(r[1] for r in M))',
    [dict(a=40, b=55, c=70, roll=2, add=5), dict(a=10, b=20, c=30, roll=3, add=10), dict(a=61, b=72, c=83, roll=1, add=9), dict(a=90, b=45, c=30, roll=2, add=15)],
    traps=[('Update not written back to the file', 'f = open("s.dat", "wb")\npickle.dump(L, f)\nf.close()\nf = open("s.dat", "rb")', 'f = open("s.dat", "rb")'), ('ab mode thought to replace the data', 'f = open("s.dat", "wb")\npickle.dump(L, f)', 'f = open("s.dat", "ab")\npickle.dump(L, f)')],
    hints=['Here the whole list was dumped as ONE object, so one load brings back all three records.', 'The change is made in memory and then the whole list is written again with "wb".'],
    sol='Read the list, change the record in memory, rewrite the file with "wb", then read it back. Output: <b>$out</b>.', novel=True)

out('CS05-dict', C, 'dump() and load()', 'pickle', 3, 'import pickle\nd = {"$k1": $a, "$k2": $b}\nwith open("d.dat", "wb") as f:\n    pickle.dump(d, f)\nwith open("d.dat", "rb") as f:\n    e = pickle.load(f)\ne["$k1"] += $n\nprint(e["$k1"], d["$k1"], len(e))',
    [dict(k1='pen', k2='ink', a=10, b=4, n=5), dict(k1='x', k2='y', a=1, b=2, n=9), dict(k1='tea', k2='milk', a=20, b=30, n=1), dict(k1='in', k2='out', a=7, b=7, n=7)],
    traps=[('Loaded object thought to be the same object as the original', 'e = pickle.load(f)', 'e = d')],
    hints=['load() builds a NEW object from the file. Changing it does not change the original d.'],
    sol='e is a fresh dictionary rebuilt from the file, so changing e leaves d as it was. Output: <b>$out</b>.')

mcq('CS05-modes', C, 'Binary file modes', 'bin-modes', 2, [
    dict(text='Which mode opens a binary file for writing, erasing any old content?', right='<code>"wb"</code>', wrong=[('<code>"w"</code>', 'Text and binary modes confused'), ('<code>"rb"</code>', 'Read and write modes confused'), ('<code>"ab"</code>', 'w and a modes confused')], sol='"wb" = write, binary. "ab" would keep the old records and add after them.'),
    dict(text='A new record must be added to <code>stu.dat</code> without losing the old ones. Which mode is right?', right='<code>"ab"</code>', wrong=[('<code>"wb"</code>', 'w and a modes confused'), ('<code>"rb"</code>', 'Read and write modes confused'), ('<code>"a"</code>', 'Text and binary modes confused')], sol='"ab" appends in binary mode, keeping the existing records.'),
    dict(text='This code raises an error. Why?', code='import pickle\nf = open("s.dat", "w")\npickle.dump([1, 2], f)', right='The file is opened in text mode; pickle needs a binary mode such as <code>"wb"</code>', wrong=[('pickle cannot store a list', 'Thinks pickle stores only strings'), ('dump needs the file name, not the file object', 'Arguments of dump'), ('The file must exist before it is opened', 'Thinks w mode needs an existing file')],
         bad_py=('import pickle\nf = open("s.dat", "w")\npickle.dump([1, 2], f)', 'TypeError'), sol='pickle writes bytes, so the file must be opened in a binary mode: "wb", "ab" or "rb".')],
    hints=['Add b to the mode for a binary file: rb, wb, ab.'])

fill('CS05-fill', C, 'dump() and load()', 'pickle', 2, [
    dict(text='Type the missing function name so that the record is written to the file.', code='import pickle\nf = open("a.dat", "wb")\npickle.____(["pen", 10], f)\nf.close()\nprint(pickle.load(open("a.dat", "rb")))', answer='dump', alts=[],
         traps=[('write', 'pickle function names'), ('load', 'dump and load confused'), ('dumps', 'dump and dumps confused')], sol='<code>pickle.dump(object, file)</code> writes an object to a binary file.'),
    dict(text='Type the missing function name so that the record is read back.', code='import pickle\nf = open("a.dat", "wb")\npickle.dump(["pen", 10], f)\nf.close()\nf = open("a.dat", "rb")\nrec = pickle.____(f)\nprint(rec[0])', answer='load', alts=[],
         traps=[('read', 'pickle function names'), ('dump', 'dump and load confused')], sol='<code>pickle.load(file)</code> reads the next object from a binary file.'),
    dict(text='Type the missing mode so that the record can be read.', code='import pickle\npickle.dump([1, 2], open("a.dat", "wb"))\nf = open("a.dat", ____)\nprint(pickle.load(f))', answer='"rb"', alts=["'rb'", '"rb+"', "'rb+'", '"r+b"'],
         traps=[('"r"', 'Text and binary modes confused'), ('"wb"', 'Read and write modes confused')], sol='A binary file is read in mode <code>"rb"</code>.'),
    dict(text='Type the missing exception name. It ends the loop when no records are left.', code='import pickle\nf = open("a.dat", "wb")\npickle.dump(1, f)\npickle.dump(2, f)\nf.close()\nf = open("a.dat", "rb")\ntry:\n    while True:\n        print(pickle.load(f))\nexcept ____:\n    f.close()', answer='EOFError', alts=['Exception'],
         traps=[('FileNotFoundError', 'Exception names confused'), ('EOF', 'Exception names confused')], sol='load() raises <code>EOFError</code> when it reaches the end of the file.')],
    hints=['pickle.dump(object, file) writes. pickle.load(file) reads. Modes end in b.'])

mcq('CS05-concepts', C, 'Pickling: ideas', 'pickle-ideas', 1, [
    dict(text='What is pickling?', right='Converting a Python object into a stream of bytes so it can be stored in a file', wrong=[('Converting a text file into a CSV file', 'Meaning of pickling'), ('Reading a file line by line', 'Meaning of pickling'), ('Compressing a file to save space', 'Meaning of pickling')], sol='Pickling (serialisation) turns an object into bytes. Unpickling turns the bytes back into the object.'),
    dict(text='Which statement must come before <code>pickle.dump()</code> can be used?', right='<code>import pickle</code>', wrong=[('<code>import binary</code>', 'Module needed for binary files'), ('<code>import csv</code>', 'Module needed for binary files'), ('No import is needed', 'Built-in and module functions confused')], sol='dump() and load() belong to the pickle module, which must be imported.'),
    dict(text='Which is an advantage of a binary file over a text file?', right='Lists and dictionaries can be stored and read back directly, without converting to strings', wrong=[('It can be read easily in Notepad', 'Text and binary files confused'), ('Each record is always on a separate line', 'Text and binary files confused'), ('It needs no module to read and write objects', 'Module needed for binary files')], sol='With pickle, whole objects go in and come out unchanged. The file is not human-readable.')],
    hints=['Pickle = preserve. The object is preserved as bytes.'])

order('CS05-arrange', C, 'Reading all records', 'eof-loop', 3, [
    dict(text='Put the lines in the usual order (import first) to write a record and read it back.', steps=['import pickle', 'f = open("item.dat", "wb")', 'pickle.dump(["pen", 10], f)', 'f.close()', 'f = open("item.dat", "rb")', 'print(pickle.load(f))'], sol='Import, open for binary writing, dump, close, open for binary reading, load.'),
    dict(text='Put the lines in the usual order (import first) to print every record of a binary file.', files={}, steps=['import pickle', 'pickle.dump("A", open("r.dat", "wb"))', 'f = open("r.dat", "rb")', 'try:', '    while True:', '        print(pickle.load(f))', 'except EOFError:', '    f.close()'], sol='The loop sits inside try. When load() runs out of records, EOFError moves control to except, where the file is closed.')],
    hints=['The while True loop goes inside try, and except EOFError ends it.'])

review(C, 'pickle', 'dump() and load()', 'pickle.dump(obj, f) writes one object to a binary file. pickle.load(f) reads the next object back, exactly as it was.',
       ['import pickle', 'pickle.dump(rec, f)    # f opened with "wb" or "ab"', 'rec = pickle.load(f)   # f opened with "rb"'], 'Expecting one load() to return everything when the records were dumped one at a time.', 'One dump, one load. Three dumps need three loads.')
review(C, 'eof-loop', 'Reading every record', 'To read all records, call load() inside while True within a try block. When the records run out, load() raises EOFError and the except block ends the loop.',
       ['try:\n    while True:\n        rec = pickle.load(f)\n        ...\nexcept EOFError:\n    f.close()'], 'Leaving out the try block, so the program crashes at the end of the file.', 'EOFError is the "last page" signal, not a real mistake.')
review(C, 'update', 'Updating a record', 'Read the records into a list, change the one you want in memory, then write everything back with "wb".',
       ['L = pickle.load(f)        # read', 'r[1] += 5                 # change in memory', 'pickle.dump(L, open(..., "wb"))  # rewrite'], 'Changing the list in memory and forgetting to write it back to the file.', 'Read, change, rewrite. Until you rewrite, the file knows nothing.')
review(C, 'bin-modes', 'Binary file modes', 'Binary modes end in b. pickle works only with files opened in a binary mode.',
       ['"rb" read    "wb" write (erases)    "ab" append', '"rb+" read and write'], 'Opening the file with "w" or "r" and getting a TypeError from pickle.', 'b for bytes. No b, no pickle.')
review(C, 'pickle-ideas', 'Pickling: key ideas', 'Pickling turns an object into bytes for storing. Unpickling turns bytes back into the object. Both need import pickle.',
       ['pickling   = serialisation   (dump)', 'unpickling = de-serialisation (load)'], 'Calling a binary file human-readable. It is not.', 'Pickle a mango to store it, open the jar to get it back.')

# ---------------- Chapter 106: CSV Files ----------------
C = 106
MARKS = {'marks.csv': 'Roll,Name,Marks\n1,$n1,$m1\n2,$n2,$m2\n3,$n3,$m3\n'}
PM = [dict(n1='Anu', m1=78, n2='Ben', m2=45, n3='Cia', m3=90), dict(n1='Dev', m1=60, n2='Eva', m2=60, n3='Fay', m3=35), dict(n1='Gita', m1=88, n2='Hari', m2=92, n3='Isha', m3=71), dict(n1='Jay', m1=40, n2='Kim', m2=55, n3='Leo', m3=65)]

out('CS06-writer', C, 'csv.writer', 'writer', 2, 'import csv\nf = open("s.csv", "w", newline="")\nw = csv.writer(f)\nw.writerow(["Roll", "Name"])\nw.writerows([[1, "$a"], [2, "$b"]])\nf.close()\nf = open("s.csv")\nprint(f.read())',
    [dict(a='Anu', b='Ben'), dict(a='Ravi', b='Sita'), dict(a='Tom', b='Uma'), dict(a='Zoya', b='Yash')],
    traps=[('writerow and writerows confused', 'w.writerows([[1, "$a"], [2, "$b"]])', 'w.writerow([[1, "$a"], [2, "$b"]])'), ('Header row left out', 'w.writerow(["Roll", "Name"])\n', '')],
    wrong=[('Roll Name\n1 $a\n2 $b', 'Thinks CSV values are separated by spaces')],
    hints=['writerow writes ONE row. writerows writes one row for each inner list.', 'Values in a CSV file are separated by commas.'],
    sol='writerow writes the header as one line; writerows writes each inner list as its own line. Values are joined by commas. Output:<pre class="code">$out</pre>')

out('CS06-strings', C, 'csv.reader', 'reader', 3, 'import csv\nf = open("marks.csv")\nr = csv.reader(f)\nnext(r)\nfor row in r:\n    print(row[0] + row[2])\nf.close()',
    PM, files=MARKS,
    traps=[('CSV values read as numbers', 'row[0] + row[2]', 'int(row[0]) + int(row[2])'), ('Header row not skipped', 'next(r)\n', '')],
    hints=['csv.reader gives every value as a STRING, even if it looks like a number.', 'Adding two strings joins them.'],
    sol='Every field read from a CSV file is a string, so + joins the roll number and the marks as text. next(r) skips the header. Output:<pre class="code">$out</pre>')

out('CS06-count', C, 'csv.reader', 'reader', 3, 'import csv\nf = open("marks.csv")\nr = csv.reader(f)\nrows = list(r)\nf.close()\nc = 0\nfor row in rows[1:]:\n    if int(row[2]) >= $k:\n        c += 1\nprint(len(rows), c, rows[1][1])',
    [dict(p, k=k) for p, k in zip(PM, [78, 60, 90, 50])], files=MARKS,
    traps=[('>= treated as >', '>= $k', '> $k'), ('Header row not counted as a row', 'print(len(rows),', 'print(len(rows) - 1,'), ('Index counted from 1', 'rows[1][1]', 'rows[1][0]')],
    hints=['list(r) includes the header row. rows[1:] skips it.', 'int() is needed because CSV values are strings.'],
    sol='rows holds 4 lists: the header and 3 records. The loop skips the header and counts marks of $k or more. rows[1][1] is the first student\'s name. Output: <b>$out</b>.')

out('CS06-delimiter', C, 'csv.writer', 'writer', 3, 'import csv\nf = open("p.csv", "w", newline="")\nw = csv.writer(f, delimiter="$d")\nw.writerow(["$a", $x, $y])\nw.writerow(["$b", $y])\nf.close()\nprint(open("p.csv").read())',
    [dict(d='|', a='pen', b='ink', x=10, y=5), dict(d=';', a='tea', b='milk', x=2, y=30), dict(d='-', a='A', b='B', x=1, y=2), dict(d='#', a='cpu', b='ram', x=8, y=16)],
    traps=[('delimiter argument ignored', ', delimiter="$d"', '')],
    wrong=[('["$a", $x, $y]\n["$b", $y]', 'Thinks writerow writes the list as it looks')],
    hints=['The delimiter replaces the comma between values.'],
    sol='With delimiter="$d", the values of each row are joined by $d instead of a comma. Output:<pre class="code">$out</pre>')

out('CS06-search', C, 'Searching a CSV file', 'search', 3, 'import csv\nwith open("marks.csv") as f:\n    r = csv.reader(f)\n    next(r)\n    best = ""\n    top = 0\n    for row in r:\n        if int(row[2]) > top:\n            top = int(row[2])\n            best = row[1]\nprint(best, top)',
    PM, files=MARKS,
    traps=[('Comparison direction reversed', 'int(row[2]) > top:', 'int(row[2]) < top or top == 0:'), ('Last record always replaces the best', 'if int(row[2]) > top:', 'if True:')],
    hints=['top keeps the highest marks seen so far, and best the name that goes with it.'],
    sol='The loop keeps the highest marks seen so far and the matching name. Output: <b>$out</b>.')

mcq('CS06-concepts', C, 'CSV files: ideas', 'csv-ideas', 1, [
    dict(text='What does CSV stand for?', right='Comma Separated Values', wrong=[('Common Sheet Values', 'CSV full form'), ('Column Separated Variables', 'CSV full form'), ('Comma Sorted Values', 'CSV full form')], sol='CSV = Comma Separated Values: a text file with one record per line and commas between fields.'),
    dict(text='Why is <code>newline=""</code> used when opening a CSV file for writing?', right='To stop a blank line appearing between rows', wrong=[('To write all rows on one line', 'Purpose of newline=""'), ('To make the file binary', 'Text and binary modes confused'), ('To remove the commas', 'Purpose of newline=""')], sol='Without newline="", Windows adds an extra line ending and a blank row appears after each record.'),
    dict(text='What does <code>csv.reader()</code> give for each row?', right='A list of strings', wrong=[('A tuple of numbers', 'CSV values read as numbers'), ('One string with commas', 'reader thought to return the raw line'), ('A dictionary', 'reader thought to return a dictionary')], sol='Each row comes back as a list of strings. Convert with int() or float() when numbers are needed.'),
    dict(text='Which statement about a CSV file is true?', right='It is a text file that can be opened in a spreadsheet or in Notepad', wrong=[('It is a binary file and needs pickle', 'Text and binary files confused'), ('It can store only numbers', 'What a CSV file stores'), ('The delimiter must always be a comma', 'delimiter argument ignored')], sol='A CSV file is plain text. The comma is the default delimiter and can be changed.')],
    hints=['CSV is a text file. Reader gives lists of strings.'])

fill('CS06-fill', C, 'csv.writer', 'writer', 2, [
    dict(text='Type the missing function name that makes the writer object.', code='import csv\nf = open("a.csv", "w", newline="")\nw = csv.____(f)\nw.writerow(["a", "b"])\nf.close()\nprint(open("a.csv").read())', answer='writer', alts=[],
         traps=[('write', 'csv function names'), ('writerow', 'writer object and writerow confused'), ('reader', 'reader and writer confused')], sol='<code>csv.writer(f)</code> returns a writer object for the open file.'),
    dict(text='Type the missing method name so that all three rows are written by one call.', code='import csv\nf = open("a.csv", "w", newline="")\nw = csv.writer(f)\nw.____([[1, "a"], [2, "b"], [3, "c"]])\nf.close()\nprint(len(open("a.csv").readlines()))', answer='writerows', alts=[],
         traps=[('writerow', 'writerow and writerows confused'), ('writelines', 'csv function names')], sol='<code>writerows()</code> takes a list of rows and writes each on its own line.'),
    dict(text='Type the missing function name that makes the reader object.', code='import csv\nf = open("a.csv")\nfor row in csv.____(f):\n    print(row[1])', files={'a.csv': 'x,10\ny,20\n'}, answer='reader', alts=[],
         traps=[('read', 'csv function names'), ('writer', 'reader and writer confused'), ('readlines', 'csv function names')], sol='<code>csv.reader(f)</code> returns an object that gives one list per row.')],
    hints=['csv.writer(f) then writerow / writerows. csv.reader(f) then a for loop.'])

order('CS06-arrange', C, 'Searching a CSV file', 'search', 3, [
    dict(text='Put the lines in the usual order (import first) to print the names in the file.', files={'marks.csv': 'Roll,Name\n1,Anu\n2,Ben\n'}, steps=['import csv', 'f = open("marks.csv")', 'r = csv.reader(f)', 'next(r)', 'for row in r:', '    print(row[1])'], sol='Import, open, make the reader, skip the header with next(r), then loop over the remaining rows.'),
    dict(text='Put the lines in the usual order (import first) to write two rows and show the file.', steps=['import csv', 'f = open("t.csv", "w", newline="")', 'w = csv.writer(f)', 'w.writerow(["Item", "Qty"])', 'w.writerow(["pen", 5])', 'f.close()', 'print(open("t.csv").read())'], sol='Import, open for writing, make the writer, write the header, write the record, close, then read.')],
    hints=['The reader or writer object is made from the open file.'])

review(C, 'writer', 'Writing a CSV file', 'csv.writer(f) makes a writer. writerow(list) writes one row; writerows(list of lists) writes many rows.',
       ['f = open("a.csv", "w", newline="")', 'w = csv.writer(f)', 'w.writerow(["Roll", "Name"])', 'w.writerows([[1, "Anu"], [2, "Ben"]])'], 'Passing a list of lists to writerow, which writes everything on one line.', 'writerow = one row. writerowS = rowS.')
review(C, 'reader', 'Reading a CSV file', 'csv.reader(f) gives each row as a list of strings. next(r) skips the header. Use int() before doing arithmetic.',
       ['r = csv.reader(f)', 'next(r)                 # skip the header', 'for row in r:\n    total += int(row[2])'], 'Adding row values without int() and getting joined text such as "190".', 'Everything from a file is text until you convert it.')
review(C, 'search', 'Searching and counting in a CSV file', 'Loop over the rows, convert the field you need, and test it. Keep a counter or the best value so far.',
       ['if int(row[2]) >= 60:\n    count += 1', 'if int(row[2]) > top:\n    top = int(row[2]); best = row[1]'], 'Counting the header as a record, or mixing > with >=.', 'Skip the header, convert, compare.')
review(C, 'csv-ideas', 'CSV files: key ideas', 'A CSV file is a text file: one record per line, fields separated by a delimiter (a comma by default). newline="" prevents blank lines between rows.',
       ['open("a.csv", "w", newline="")', 'csv.writer(f, delimiter="|")'], 'Calling a CSV file binary, or thinking the comma cannot be changed.', 'CSV = a table written as plain text.')

# ---------------- Chapter 107: Stack ----------------
C = 107
out('CS07-trace', C, 'Push and pop', 'push-pop', 2, 'st = []\nfor x in [$x]:\n    if x % 2 == 0:\n        st.append(x)\n    elif st:\n        st.pop()\nprint(st)',
    [dict(x='4, 6, 3, 8, 5, 2'), dict(x='1, 2, 4, 7, 6'), dict(x='8, 2, 5, 9, 4, 4'), dict(x='2, 3, 3, 6, 8, 1')],
    traps=[('Stack popped from the front (FIFO)', 'st.pop()', 'st.pop(0)'), ('pop ignored', 'st.pop()', 'pass'), ('Odd and even branches swapped', 'x % 2 == 0', 'x % 2 == 1')],
    hints=['Even numbers are pushed. An odd number pops the top item, if the stack is not empty.', 'pop() removes the LAST item added.'],
    sol='Each even number is pushed on top. Each odd number removes the top item (the most recent one), if any. Final stack: <b>$out</b>.')

out('CS07-ops', C, 'Push and pop', 'push-pop', 2, 'st = []\nst.append($a)\nst.append($b)\nx = st.pop()\nst.append($c)\nst.append(x + $c)\ny = st.pop()\nprint(st[-1], len(st), y)',
    [dict(a=5, b=9, c=2), dict(a=1, b=4, c=7), dict(a=10, b=20, c=30), dict(a=3, b=3, c=6)],
    traps=[('Stack popped from the front (FIFO)', 'x = st.pop()', 'x = st.pop(0)'), ('Top taken as the first item', 'st[-1]', 'st[0]')],
    hints=['st[-1] is the top of the stack. pop() removes and returns the top.'],
    sol='Follow the stack step by step: push $a, push $b, pop gives $b, push $c, push the sum, pop it again. The top is st[-1]. Output: <b>$out</b>.')

out('CS07-reverse', C, 'Using a stack', 'stack-use', 3, 'st = []\nfor ch in "$w":\n    st.append(ch)\nr = ""\nwhile len(st) > $k:\n    r += st.pop()\nprint(r, len(st))',
    [dict(w='STACK', k=0), dict(w='PYTHON', k=2), dict(w='LIFO', k=1), dict(w='QUEUE', k=3)],
    traps=[('Stack popped from the front (FIFO)', 'st.pop()', 'st.pop(0)'), ('Loop condition off by one', 'len(st) > $k', 'len(st) >= $k and st')],
    hints=['Items come out of a stack in the reverse of the order they went in.'],
    sol='Letters are pushed in order and popped from the top, so they come out reversed, until only $k are left. Output: <b>$out</b>.')

out('CS07-functions', C, 'Stack functions', 'stack-func', 3, 'def push(st, d):\n    for k in d:\n        if d[k] > $k:\n            st.append(k)\ndef pop_all(st):\n    while st:\n        print(st.pop(), end=" ")\n    print("Empty")\nst = []\npush(st, {$d})\npop_all(st)',
    [dict(k=70, d='"Anu": 82, "Ben": 65, "Cia": 91, "Dev": 70'), dict(k=50, d='"pen": 20, "bag": 450, "box": 75, "cap": 60'), dict(k=5, d='"a": 6, "b": 9, "c": 2'), dict(k=100, d='"TV": 150, "fan": 90, "AC": 300, "bulb": 100')],
    traps=[('Stack popped from the front (FIFO)', 'st.pop()', 'st.pop(0)'), ('> treated as >=', 'd[k] > $k', 'd[k] >= $k'), ('Values pushed instead of keys', 'st.append(k)', 'st.append(d[k])')],
    hints=['push adds the KEYS whose value is above $k. pop_all removes from the top, so the last key pushed comes out first.'],
    sol='Keys with a value greater than $k are pushed in dictionary order. Popping gives them in reverse order, then "Empty" is printed. Output: <b>$out</b>.')

out('CS07-underflow', C, 'Stack functions', 'stack-func', 3, 'def pop(st):\n    if len(st) == 0:\n        return "Underflow"\n    return st.pop()\nst = [$x]\nfor i in range($n):\n    print(pop(st), end=" ")',
    [dict(x='7, 3', n=3), dict(x='5', n=3), dict(x='1, 2, 3', n=4), dict(x='9, 8', n=2)],
    traps=[('Stack popped from the front (FIFO)', 'return st.pop()', 'return st.pop(0)')],
    wrong=[('$x', 'Stack printed without popping')],
    hints=['Each call removes the top item. When nothing is left, the function reports Underflow.'],
    sol='Items come off from the top (the right end of the list). Once the stack is empty, every further pop reports Underflow. Output: <b>$out</b>')

mcq('CS07-concepts', C, 'Stack: ideas', 'stack-ideas', 1, [
    dict(text='Which rule does a stack follow?', right='LIFO: the last item in is the first one out', wrong=[('FIFO: the first item in is the first one out', 'Stack and queue confused'), ('Items leave in sorted order', 'Stack thought to sort items'), ('Any item can be removed at any time', 'Stack access rule')], sol='A stack is Last In, First Out. FIFO describes a queue.'),
    dict(text='What is "underflow" in a stack?', right='Trying to pop from an empty stack', wrong=[('Trying to push to a full stack', 'Overflow and underflow confused'), ('Pushing a negative number', 'Meaning of underflow'), ('Reading the top without removing it', 'Peek and pop confused')], sol='Underflow = pop on an empty stack. Overflow = push on a full stack.'),
    dict(text='A stack is made with a Python list <code>st</code>. Which pair of operations is correct?', right='Push: <code>st.append(x)</code>, Pop: <code>st.pop()</code>', wrong=[('Push: <code>st.append(x)</code>, Pop: <code>st.pop(0)</code>', 'Stack popped from the front (FIFO)'), ('Push: <code>st.insert(0, x)</code>, Pop: <code>st.pop()</code>', 'Push and pop at different ends'), ('Push: <code>st.push(x)</code>, Pop: <code>st.pop()</code>', 'Thinks a list has a push method')], sol='Both operations work at the same end, the end of the list: append to push, pop() to pop.'),
    dict(text='Which is a real use of a stack?', right='The Undo feature of an editor', wrong=[('A printer queue', 'Stack and queue confused'), ('People waiting at a ticket counter', 'Stack and queue confused'), ('Sorting names in a register', 'Stack thought to sort items')], sol='Undo reverses the most recent action first: LIFO. Printer jobs and ticket lines are queues.')],
    hints=['Think of a pile of plates: add on top, take from the top.'])

fill('CS07-fill', C, 'Push and pop', 'push-pop', 2, [
    dict(text='Type the missing method name that pushes x on the stack.', code='st = [1, 2]\nx = 9\nst.____(x)\nprint(st)', answer='append', alts=[], traps=[('push', 'Thinks a list has a push method'), ('add', 'List method recall'), ('insert', 'Push and pop at different ends')], sol='A list has no push method. <code>st.append(x)</code> adds at the top.'),
    dict(text='Type the missing index so that the top item is shown without removing it.', code='st = [4, 8, 6]\nprint(st[____], len(st))', answer='-1', alts=['len(st)-1', 'len(st) - 1', '2'], traps=[('0', 'Top taken as the first item'), ('1', 'Index counted from 1')], sol='The top is the last item: <code>st[-1]</code>. This is the peek operation.'),
    dict(text='Type the missing condition that is true when the stack is empty.', code='st = []\nif ____:\n    print("Underflow")\nelse:\n    print(st.pop())', answer='len(st) == 0', alts=['st == []', 'not st', 'len(st)==0', 'st==[]', 'len(st) < 1'], traps=[('st == 0', 'Empty list compared with 0'), ('len(st) = 0', '= used where == is needed')], sol='An empty stack has length 0: <code>len(st) == 0</code>, <code>st == []</code> or <code>not st</code>.')],
    hints=['Push = append. Pop = pop(). Top = st[-1]. Empty = len(st) == 0.'])

order('CS07-arrange', C, 'Stack functions', 'stack-func', 3, [
    dict(text='Put the lines in order: define the pop function, then use it.', steps=['def pop(st):', '    if st == []:', '        return "Underflow"', '    return st.pop()', 'print(pop([5, 7]))'], sol='Check for an empty stack first. Only if it is not empty, remove and return the top.'),
    dict(text='Put the lines in order: push three marks, then show and remove the top.', steps=['st = []', 'for m in [40, 55, 70]:', '    st.append(m)', 'print("Top:", st[-1])', 'print("Popped:", st.pop())', 'print("Left:", len(st))'], sol='Create the stack, push in a loop, peek at st[-1], pop, then count what is left.')],
    hints=['Check for underflow BEFORE popping.'])

review(C, 'push-pop', 'Push and pop with a list', 'A stack is a list used at one end only. Push with append, pop with pop(), and read the top with st[-1].',
       ['st.append(x)   # push', 'x = st.pop()   # pop the top', 'st[-1]         # peek', 'len(st) == 0   # empty?'], 'Popping from the front with pop(0), which is a queue, not a stack.', 'A pile of plates: the plate you put last is the one you take first.')
review(C, 'stack-use', 'What a stack does to order', 'Items leave a stack in the reverse of the order they entered. That is why a stack reverses a string.',
       ['push S, T, A, C, K', 'pop gives K, C, A, T, S'], 'Reading the popped items in the same order they were pushed.', 'In forward, out backward.')
review(C, 'stack-func', 'Push and pop functions', 'Board questions ask for PUSH and POP functions. PUSH appends the items that pass a test. POP checks for an empty stack first, then removes the top.',
       ['def push(st, x):\n    st.append(x)', 'def pop(st):\n    if st == []:\n        return "Underflow"\n    return st.pop()'], 'Forgetting the empty check, or pushing values when the question asks for keys.', 'Before you pop, peep: is anything there?')
review(C, 'stack-ideas', 'Stack: key ideas', 'A stack is LIFO: Last In, First Out. Overflow is pushing to a full stack; underflow is popping an empty one.',
       ['LIFO  -> stack   (Undo, back button)', 'FIFO  -> queue   (printer jobs)'], 'Mixing LIFO with FIFO.', 'Stack = plates. Queue = canteen line.')
