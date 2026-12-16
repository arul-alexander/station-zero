/* NCERT textbooks (official, free at ncert.nic.in). Links only: the books are not copied into this app.
   SZN.books[sub] = [{ code, title, chapters }]; SZN.map[ch] = [[pdfCode, label]] (chapter of the app -> NCERT chapter PDFs). */
(function (root) {
  const B = 'https://ncert.nic.in/textbook/pdf/';
  const books = {
    phy: [{ code: 'leph1', title: 'Physics Part I (Class 12)', chapters: 8, mb: 23 }, { code: 'leph2', title: 'Physics Part II (Class 12)', chapters: 6, mb: 16 }],
    chem: [{ code: 'lech1', title: 'Chemistry Part I (Class 12)', chapters: 5, mb: 23 }, { code: 'lech2', title: 'Chemistry Part II (Class 12)', chapters: 5, mb: 20 }],
    math: [{ code: 'lemh1', title: 'Mathematics Part I (Class 12)', chapters: 6 }, { code: 'lemh2', title: 'Mathematics Part II (Class 12)', chapters: 7 }],
    cs: [{ code: 'lecs1', title: 'Computer Science (Class 12)', chapters: 13, mb: 24 }, { code: 'kecs1', title: 'Computer Science (Class 11), for the Python basics', chapters: 11 }]
  };
  const csT = { 1: 'Exception Handling in Python', 2: 'File Handling in Python', 3: 'Stack', 8: 'Database Concepts', 9: 'Structured Query Language (SQL)', 10: 'Computer Networks', 11: 'Data Communication', 12: 'Security Aspects' };
  const c11 = { 5: 'Getting Started with Python', 6: 'Flow of Control', 7: 'Functions', 8: 'Strings', 9: 'Lists', 10: 'Tuples and Dictionaries' };
  const p2 = n => String(n).padStart(2, '0');
  const map = {};
  for (let i = 1; i <= 8; i++) map[i] = [[`leph1${p2(i)}`, `Physics Part I, Chapter ${i}`]];
  for (let i = 1; i <= 6; i++) map[8 + i] = [[`leph2${p2(i)}`, `Physics Part II, Chapter ${i}`]];
  for (let i = 1; i <= 5; i++) { map[200 + i] = [[`lech1${p2(i)}`, `Chemistry Part I, Chapter ${i}`]]; map[205 + i] = [[`lech2${p2(i)}`, `Chemistry Part II, Chapter ${i}`]]; }
  for (let i = 1; i <= 6; i++) map[300 + i] = [[`lemh1${p2(i)}`, `Mathematics Part I, Chapter ${i}`]];
  for (let i = 1; i <= 7; i++) map[306 + i] = [[`lemh2${p2(i)}`, `Mathematics Part II, Chapter ${i}`]];
  const cs = (n) => [`lecs1${p2(n)}`, `Class 12, Chapter ${n}: ${csT[n]}`], k = n => [`kecs1${p2(n)}`, `Class 11, Chapter ${n}: ${c11[n]}`];
  Object.assign(map, {
    101: [k(5), k(6), k(8), k(9), k(10)], 102: [k(7)], 103: [cs(1)], 104: [cs(2)], 105: [cs(2)], 106: [cs(2)], 107: [cs(3)],
    108: [cs(10), cs(11), cs(12)], 109: [cs(8)], 110: [cs(9)], 111: [cs(9)], 112: [cs(9)], 113: [cs(9)]
  });
  root.SZN = { base: B, books, map, url: code => B + code + '.pdf', bookPage: b => `https://ncert.nic.in/textbook.php?${b.code}=0-${b.chapters}`, zip: b => B + b.code + 'dd.zip' };
})(typeof window !== 'undefined' ? window : globalThis);
