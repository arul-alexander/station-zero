"""Unit 3: Database concepts (109), SQL tables and data (110), queries (111), joins (112), Python with MySQL (113)."""
from cslib import out, mcq, typed, sql, order, review, db, run_sql, show_db, DBS, PROBLEMS, code

EMP_SQL = """
CREATE TABLE DEPT (dno INT PRIMARY KEY, dname VARCHAR(15), loc VARCHAR(15));
INSERT INTO DEPT VALUES (10, 'Sales', 'Chennai'), (20, 'Accounts', 'Delhi'), (30, 'IT', 'Chennai'), (40, 'HR', 'Mumbai');
CREATE TABLE EMP (eno INT PRIMARY KEY, name VARCHAR(15), dno INT, salary INT, comm INT, FOREIGN KEY (dno) REFERENCES DEPT(dno));
INSERT INTO EMP VALUES (1, 'Asha', 10, 52000, NULL), (2, 'Bala', 20, 38000, 2000), (3, 'Chitra', 10, 45000, NULL),
 (4, 'Deepak', 30, 30000, 1500), (5, 'Esha', 20, 38000, NULL), (6, 'Farhan', 10, 61000, 3000);
"""
STU_SQL = """
CREATE TABLE STUDENT (roll INT PRIMARY KEY, name VARCHAR(15), stream VARCHAR(10), marks INT, city VARCHAR(15));
INSERT INTO STUDENT VALUES (1, 'Anu', 'Science', 88, 'Chennai'), (2, 'Bharat', 'Commerce', 72, 'Madurai'), (3, 'Charu', 'Science', 95, 'Chennai'),
 (4, 'Dinesh', 'Arts', NULL, 'Salem'), (5, 'Elango', 'Commerce', 64, 'Chennai'), (6, 'Fathima', 'Science', 72, 'Madurai');
"""
db('emp', EMP_SQL, ['EMP', 'DEPT'])
db('stu', STU_SQL, ['STUDENT'])
E, D, S = ['EMP'], ['DEPT'], ['STUDENT']


def works(dbname, stmt):
    return run_sql(dbname, stmt)[2] is None


def must(dbname, good=(), bad=()):
    for g in good:
        if not works(dbname, g):
            PROBLEMS.append('SQL expected to run: ' + g)
    for b in bad:
        if works(dbname, b):
            PROBLEMS.append('SQL expected to fail: ' + b)


def pick(text, right, wrong, sol, tag, **kw):
    return dict(text=text, right=right, wrong=[(w, tag) for w in wrong], sol=sol, **kw)


def val(dbname, q):
    return run_sql(dbname, q)[1][0][0]


# ---------------- Chapter 109: Database Concepts ----------------
C = 109
_T = [('emp', 'EMP', E), ('emp', 'DEPT', D), ('stu', 'STUDENT', S)]
_dc = []
for dbn, t, show in _T:
    cols, rows, _ = run_sql(dbn, 'SELECT * FROM ' + t)
    d, c = len(cols), len(rows)
    _dc.append(dict(text='What is the <b>degree</b> of this table?' + show_db(dbn, show), answer=str(d), traps=[(str(c), 'Degree and cardinality swapped')], sol='Degree = number of columns (attributes) = <b>%d</b>. Cardinality = number of rows = %d.' % (d, c), note='Type a number.', err='Counting slip'))
    _dc.append(dict(text='What is the <b>cardinality</b> of this table?' + show_db(dbn, show), answer=str(c), traps=[(str(d), 'Degree and cardinality swapped'), (str(c + 1), 'Heading row counted as a tuple')], sol='Cardinality = number of rows (tuples) = <b>%d</b>. The heading is not a row. Degree = number of columns = %d.' % (c, d), note='Type a number.', err='Counting slip'))
typed('CS09-degree', C, 'Degree and cardinality', 'degree', 1, _dc, hints=['Degree counts columns. Cardinality counts rows.'])

typed('CS09-degree-change', C, 'Degree and cardinality', 'degree', 3, [
    dict(text='A table has %d columns and %d rows. Then %d rows are added, %d rows are deleted and %d new column is added. What is its new <b>%s</b>?' % (d, c, a, r, k, what),
         answer=str(d + k if what == 'degree' else c + a - r), traps=[(str(c + a - r if what == 'degree' else d + k), 'Degree and cardinality swapped'), (str(c + a if what == 'cardinality' else d), 'Change not applied')],
         sol='Degree = columns = %d + %d = %d. Cardinality = rows = %d + %d − %d = %d.' % (d, k, d + k, c, a, r, c + a - r), note='Type a number.', err='Counting slip')
    for d, c, a, r, k, what in [(5, 12, 4, 1, 1, 'degree'), (5, 12, 4, 1, 1, 'cardinality'), (3, 20, 6, 2, 1, 'cardinality'), (7, 9, 3, 3, 1, 'degree'), (4, 30, 5, 10, 1, 'cardinality')]],
    hints=['Rows change the cardinality. Columns change the degree.'])

mcq('CS09-terms', C, 'Relational model terms', 'terms', 1, [
    pick('In the relational model, what is a row of a table called?', 'Tuple', ['Attribute', 'Domain', 'Degree'], 'Row = tuple (record). Column = attribute (field). Table = relation.', 'Relational terms confused'),
    pick('In the relational model, what is a column of a table called?', 'Attribute', ['Tuple', 'Relation', 'Cardinality'], 'Column = attribute. Row = tuple. Table = relation.', 'Relational terms confused'),
    pick('What is a domain?', 'The set of values a column is allowed to take', ['The number of rows in a table', 'The name of the database', 'A row that has no NULL values'], 'A domain is the pool of permitted values for an attribute, for example marks from 0 to 100.', 'Relational terms confused'),
    pick('What is a table called in the relational model?', 'Relation', ['Tuple', 'Attribute', 'Domain'], 'A relation is a table: a set of tuples that share the same attributes.', 'Relational terms confused')],
    hints=['Relation = table, Tuple = row, Attribute = column.'])

mcq('CS09-keys', C, 'Keys', 'keys', 2, [
    pick('What is a candidate key?', 'Any column, or set of columns, that can identify each row uniquely', ['A column that refers to another table', 'The first column of a table', 'A column that allows duplicate values'], 'Every column (or combination) that could serve as the primary key is a candidate key.', 'Types of keys confused'),
    pick('A table has candidate keys AdmNo and Aadhaar. AdmNo is chosen as the primary key. What is Aadhaar?', 'Alternate key', ['Foreign key', 'Primary key', 'Composite key'], 'Candidate keys that are not chosen as the primary key are alternate keys.', 'Types of keys confused'),
    pick('What is a foreign key?', 'A column that refers to the primary key of another table', ['A key that comes from another database software', 'A column with no duplicate values', 'The second primary key of a table'], 'A foreign key links two tables: its values must match a primary key value in the other table.', 'Types of keys confused'),
    pick('Which statement about a primary key is true?', 'It cannot hold duplicate values and cannot be NULL', ['It can be NULL but not duplicate', 'It can be duplicate but not NULL', 'A table can have many primary keys'], 'Primary key = unique + not null, and a table has only one.', 'Rules of a primary key'),
    pick('Which statement about keys is true?', 'Every primary key is a candidate key', ['Every candidate key is a primary key', 'A foreign key must be unique', 'An alternate key is not a candidate key'], 'The primary key is chosen FROM the candidate keys. The rest are alternate keys. A foreign key may repeat.', 'Types of keys confused')],
    hints=['Candidate keys = primary key + alternate keys. A foreign key points to another table.'])

typed('CS09-alt-keys', C, 'Keys', 'keys', 2, [
    dict(text='A table has %d candidate keys. One of them is made the primary key. How many <b>alternate keys</b> does it have?' % n, answer=str(n - 1), traps=[(str(n), 'Primary key not removed from the count'), ('1', 'Alternate and primary key confused')],
         sol='Alternate keys = candidate keys − primary key = %d − 1 = <b>%d</b>.' % (n, n - 1), note='Type a number.', err='Counting slip') for n in (2, 3, 4, 5)],
    hints=['Candidate = Primary + Alternate.'])

must('emp', good=["INSERT INTO EMP VALUES (7, 'Gopi', 40, 20000, NULL)", "DELETE FROM DEPT WHERE dno = 40"], bad=["INSERT INTO EMP VALUES (7, 'Gopi', 50, 20000, NULL)", "INSERT INTO EMP VALUES (3, 'Gopi', 10, 20000, NULL)", "DELETE FROM DEPT WHERE dno = 10"])
mcq('CS09-foreign', C, 'Foreign key', 'foreign', 3, [
    pick('<code>dno</code> is the primary key of DEPT. What is <code>dno</code> in EMP?' + show_db('emp'), 'A foreign key', ['A primary key', 'An alternate key', 'A candidate key'], 'EMP.dno takes its values from the primary key of DEPT, so it is a foreign key. It can repeat in EMP.', 'Types of keys confused'),
    pick('EMP.dno is a foreign key that refers to DEPT.dno. Which statement is rejected?' + show_db('emp'), "<code>INSERT INTO EMP VALUES (7, 'Gopi', 50, 20000, NULL)</code>", ["<code>INSERT INTO EMP VALUES (7, 'Gopi', 40, 20000, NULL)</code>", '<code>DELETE FROM DEPT WHERE dno = 40</code>', "<code>UPDATE EMP SET salary = 0 WHERE eno = 1</code>"],
         'Department 50 does not exist in DEPT, so the foreign key rule rejects the row. Department 40 exists and has no employees, so it can be used or deleted.', 'Foreign key rule'),
    pick('EMP.eno is the primary key of EMP. Which statement is rejected?' + show_db('emp', E), "<code>INSERT INTO EMP VALUES (3, 'Gopi', 10, 20000, NULL)</code>", ["<code>INSERT INTO EMP VALUES (7, 'Asha', 10, 52000, NULL)</code>", "<code>INSERT INTO EMP VALUES (8, 'Gopi', 10, 20000, 0)</code>", "<code>UPDATE EMP SET name = 'Bala' WHERE eno = 1</code>"],
         'eno 3 already exists, and a primary key cannot repeat. Names and salaries may repeat freely.', 'Rules of a primary key')],
    hints=['A foreign key value must already exist as a primary key value in the other table.'])

typed('CS09-cartesian', C, 'Cartesian product', 'cartesian', 3, [
    dict(text='Table A has %d columns and %d rows. Table B has %d columns and %d rows. What is the <b>%s</b> of their Cartesian product?' % (d1, c1, d2, c2, what),
         answer=str(d1 + d2 if what == 'degree' else c1 * c2), traps=[(str(c1 * c2 if what == 'degree' else d1 + d2), 'Degree and cardinality swapped'), (str(c1 + c2 if what == 'cardinality' else d1 * d2), 'Add and multiply swapped in a Cartesian product')],
         sol='Cartesian product: degree = %d + %d = %d (columns add), cardinality = %d × %d = %d (rows multiply).' % (d1, d2, d1 + d2, c1, c2, c1 * c2), note='Type a number.', err='Counting slip')
    for d1, c1, d2, c2, what in [(3, 4, 2, 5, 'cardinality'), (3, 4, 2, 5, 'degree'), (5, 6, 3, 4, 'cardinality'), (4, 10, 4, 3, 'degree'), (2, 7, 6, 3, 'cardinality')]],
    hints=['In a Cartesian product, columns ADD and rows MULTIPLY.'])

mcq('CS09-ddl-dml', C, 'DDL and DML', 'ddl-dml', 2, [
    pick('Which group has only DDL commands?', 'CREATE, ALTER, DROP', ['SELECT, INSERT, UPDATE', 'CREATE, INSERT, DROP', 'DELETE, DROP, ALTER'], 'DDL (Data Definition Language) defines structure: CREATE, ALTER, DROP. DML works on the data: SELECT, INSERT, UPDATE, DELETE.', 'DDL and DML confused'),
    pick('Which group has only DML commands?', 'INSERT, UPDATE, DELETE', ['CREATE, ALTER, DROP', 'INSERT, ALTER, DELETE', 'DROP, DELETE, UPDATE'], 'DML (Data Manipulation Language) changes or reads rows: INSERT, UPDATE, DELETE, SELECT.', 'DDL and DML confused'),
    pick('Is DELETE a DDL or a DML command, and why?', 'DML, because it removes rows and leaves the table structure', ['DDL, because it removes the table', 'DDL, because it changes the columns', 'DML, because it removes the table structure'], 'DELETE removes rows only. DROP, a DDL command, removes the whole table.', 'DDL and DML confused'),
    pick('Which command changes the structure of an existing table?', 'ALTER TABLE', ['UPDATE', 'INSERT INTO', 'SELECT'], 'ALTER TABLE adds, removes or changes columns: it is DDL. UPDATE changes the data in rows: it is DML.', 'ALTER and UPDATE confused')],
    hints=['DDL = structure (CREATE, ALTER, DROP). DML = data (SELECT, INSERT, UPDATE, DELETE).'])

mcq('CS09-dbms', C, 'Database ideas', 'dbms', 1, [
    pick('Which is an advantage of a database over separate files?', 'Less repeated data and fewer mismatches between copies', ['Data can no longer be shared', 'More repeated data', 'No software is needed'], 'A DBMS reduces redundancy (repetition) and inconsistency, and lets many users share the data safely.', 'Advantages of a database'),
    pick('Which of these is an RDBMS?', 'MySQL', ['Python', 'HTML', 'Windows'], 'MySQL is a Relational Database Management System. Others include Oracle and PostgreSQL.', 'What a DBMS is'),
    pick('What does SQL stand for?', 'Structured Query Language', ['Simple Query Language', 'Structured Question Language', 'Sequential Query Language'], 'SQL = Structured Query Language, the language used to work with relational databases.', 'What a DBMS is'),
    pick('What is data redundancy?', 'The same data stored in more than one place', ['Data that is wrong', 'Data that is locked', 'Data that is deleted'], 'Redundancy is repetition. It wastes space and leads to inconsistency when one copy is updated and another is not.', 'Advantages of a database')],
    hints=['A database keeps data in one place, organised in related tables.'])

review(C, 'degree', 'Degree and cardinality', 'Degree is the number of columns (attributes). Cardinality is the number of rows (tuples). The heading row is not counted.',
       ['degree      = columns', 'cardinality = rows', 'add a column -> degree + 1', 'add a row    -> cardinality + 1'], 'Swapping the two, or counting the heading as a row.', 'DegrEE has two E\'s standing up like columns. CaRdinality has R for Rows.')
review(C, 'terms', 'Relational model terms', 'A relation is a table. A tuple is a row. An attribute is a column. A domain is the set of values an attribute may take.',
       ['relation = table', 'tuple = row = record', 'attribute = column = field', 'domain = allowed values'], 'Calling a column a tuple.', 'Tuple and Row both lie flat. Attribute and Column both stand tall.')
review(C, 'keys', 'Keys', 'A candidate key can identify each row uniquely. One candidate key is chosen as the primary key (unique, not NULL). The others are alternate keys. A foreign key refers to the primary key of another table.',
       ['candidate keys = primary key + alternate keys', 'primary key: unique and NOT NULL, one per table', 'foreign key: links to another table, may repeat'], 'Saying a foreign key must be unique, or that a table may have two primary keys.', 'Candidates stand for election. One wins (primary). The rest are alternates.')
review(C, 'foreign', 'Foreign key rules', 'A foreign key value must match an existing primary key value in the parent table. A parent row that is still referred to cannot be deleted.',
       ['EMP.dno -> DEPT.dno', 'insert EMP with dno 50: rejected if DEPT has no 50'], 'Thinking a foreign key column cannot repeat. It can: many employees share a department.', 'A child cannot name a parent who does not exist.')
review(C, 'cartesian', 'Cartesian product', 'The Cartesian product pairs every row of one table with every row of the other. Columns add, rows multiply.',
       ['degree      = d1 + d2', 'cardinality = c1 × c2', 'SELECT * FROM A, B;'], 'Multiplying the columns or adding the rows.', 'Columns stand side by side (add). Rows shake hands with every row (multiply).')
review(C, 'ddl-dml', 'DDL and DML', 'DDL commands define the structure: CREATE, ALTER, DROP. DML commands work on the data: SELECT, INSERT, UPDATE, DELETE.',
       ['DDL: CREATE, ALTER, DROP', 'DML: SELECT, INSERT, UPDATE, DELETE', 'ALTER changes columns, UPDATE changes values', 'DROP removes the table, DELETE removes rows'], 'Mixing ALTER with UPDATE, or DROP with DELETE.', 'DDL builds the cupboard. DML moves the clothes.')
review(C, 'dbms', 'Database ideas', 'A database stores related data in one organised place. A DBMS is the software that manages it. It cuts redundancy and inconsistency and allows sharing and security.',
       ['RDBMS: MySQL, Oracle, PostgreSQL', 'SQL = Structured Query Language'], 'Naming Python or HTML as a DBMS.', 'One copy, one truth.')

# ---------------- Chapter 110: SQL tables and data ----------------
C = 110
mcq('CS10-types', C, 'Data types', 'types', 2, [
    pick('What is the difference between <code>CHAR(10)</code> and <code>VARCHAR(10)</code>?', 'CHAR always uses 10 characters of space; VARCHAR uses only as many as the value needs', ['CHAR stores numbers and VARCHAR stores text', 'VARCHAR always uses 10 characters; CHAR uses only what is needed', 'There is no difference'], 'CHAR is fixed length (padded with spaces). VARCHAR is variable length, up to the given maximum.', 'CHAR and VARCHAR confused'),
    pick('Which data type suits a price such as 149.50?', '<code>DECIMAL(7,2)</code> or <code>FLOAT</code>', ['<code>INT</code>', '<code>CHAR(1)</code>', '<code>DATE</code>'], 'A value with a fractional part needs DECIMAL or FLOAT. INT stores whole numbers only.', 'Choice of data type'),
    pick('In which format does MySQL store and expect a DATE value?', "<code>'YYYY-MM-DD'</code>", ["<code>'DD-MM-YYYY'</code>", "<code>'MM/DD/YYYY'</code>", '<code>DDMMYYYY</code> without quotes'], "MySQL dates are written as 'YYYY-MM-DD' inside quotes, for example '2027-03-31'.", 'DATE format'),
    pick('Which data type suits a student name?', '<code>VARCHAR(30)</code>', ['<code>INT</code>', '<code>DATE</code>', '<code>FLOAT</code>'], 'Names are text of varying length: VARCHAR.', 'Choice of data type')],
    hints=['CHAR = fixed, VARCHAR = variable. Numbers: INT, FLOAT, DECIMAL. Dates: DATE.'])

must('emp', good=["CREATE TABLE T (id INT PRIMARY KEY, nm VARCHAR(20) NOT NULL, ph VARCHAR(10) UNIQUE)", "INSERT INTO DEPT VALUES (50, 'Admin', NULL)", "INSERT INTO DEPT (dno, dname) VALUES (50, 'Admin')"],
     bad=["INSERT INTO DEPT VALUES (NULL, 'Admin', 'Salem'), (NULL, 'Stores', 'Salem'), (10, 'x', 'y')", "INSERT INTO DEPT VALUES (10, 'Admin', 'Salem')", "CREATE TABLE T (id INT PRIMARY KEY, nm VARCHAR(20) PRIMARY KEY)", "INSERT INTO DEPT VALUES (50, 'Admin')", "INSERT INTO DEPT VALUES (50, Admin, 'Salem')"])
mcq('CS10-constraints', C, 'Constraints', 'constraints', 2, [
    pick('Which constraint makes sure a column never holds NULL?', '<code>NOT NULL</code>', ['<code>UNIQUE</code>', '<code>DISTINCT</code>', '<code>NO EMPTY</code>'], 'NOT NULL forces a value in every row. UNIQUE only forbids duplicates.', 'Constraints confused'),
    pick('What is the difference between UNIQUE and PRIMARY KEY?', 'A PRIMARY KEY column cannot be NULL and a table has only one; a table can have several UNIQUE columns', ['UNIQUE cannot be NULL but PRIMARY KEY can', 'A table can have several primary keys but one UNIQUE column', 'There is no difference'], 'PRIMARY KEY = UNIQUE + NOT NULL, one per table. UNIQUE columns may be many.', 'Constraints confused'),
    pick('A column is declared <code>PRIMARY KEY</code>. Which two rules does it get?', 'No duplicates and no NULL', ['No duplicates only', 'No NULL only', 'Values must be in ascending order'], 'A primary key is both UNIQUE and NOT NULL.', 'Rules of a primary key'),
    pick('Which CREATE TABLE statement is NOT valid?', '<code>CREATE TABLE T (id INT PRIMARY KEY, nm VARCHAR(20) PRIMARY KEY)</code>', ['<code>CREATE TABLE T (id INT PRIMARY KEY, nm VARCHAR(20) NOT NULL)</code>', '<code>CREATE TABLE T (id INT PRIMARY KEY, ph VARCHAR(10) UNIQUE)</code>', '<code>CREATE TABLE T (id INT, nm VARCHAR(20))</code>'], 'A table can have only one primary key.', 'Rules of a primary key')],
    hints=['PRIMARY KEY = UNIQUE + NOT NULL, one per table.'])

mcq('CS10-insert', C, 'INSERT', 'insert', 2, [
    pick('Which statement adds a row to DEPT correctly?' + show_db('emp', D), "<code>INSERT INTO DEPT VALUES (50, 'Admin', 'Salem')</code>", ["<code>INSERT INTO DEPT VALUES (50, Admin, Salem)</code>", "<code>INSERT DEPT VALUES (50, 'Admin', 'Salem')</code>", "<code>ADD INTO DEPT VALUES (50, 'Admin', 'Salem')</code>"], 'The form is INSERT INTO table VALUES (...), with text values in quotes.', 'INSERT syntax'),
    pick('Only dno and dname are known. Which statement works?' + show_db('emp', D), "<code>INSERT INTO DEPT (dno, dname) VALUES (50, 'Admin')</code>", ["<code>INSERT INTO DEPT VALUES (50, 'Admin')</code>", "<code>INSERT INTO DEPT (dno, dname) VALUES (50)</code>", "<code>INSERT INTO DEPT VALUES (dno = 50, dname = 'Admin')</code>"], 'To fill only some columns, list them after the table name. The missing column gets NULL.', 'INSERT syntax'),
    pick("Which statement is rejected? dno is the primary key." + show_db('emp', D), "<code>INSERT INTO DEPT VALUES (10, 'Admin', 'Salem')</code>", ["<code>INSERT INTO DEPT VALUES (50, 'Sales', 'Chennai')</code>", "<code>INSERT INTO DEPT VALUES (50, 'Admin', NULL)</code>", "<code>INSERT INTO DEPT (dno, dname) VALUES (60, 'HR')</code>"], 'dno 10 already exists, and a primary key cannot repeat. Other columns may repeat or be NULL.', 'Rules of a primary key')],
    hints=['INSERT INTO table VALUES (v1, v2, ...). Text in quotes, numbers without.'])

sql('CS10-insert-count', C, 'INSERT', 'insert', 2, 'emp', "INSERT INTO DEPT VALUES ($a, 'Admin', 'Salem'), ($b, 'Stores', 'Salem')", [dict(a=50, b=60), dict(a=70, b=80)], after='SELECT COUNT(*) FROM DEPT', show=D,
    text='After this statement runs, how many rows does DEPT have?', wrong=[('5', 'Thinks one INSERT adds only one row'), ('4', 'Change not applied'), ('2', 'Counts only the new rows')], hints=['Each bracketed group after VALUES is one new row.'],
    sol='Two rows are added to the existing four: <b>$out</b> rows.')

sql('CS10-update', C, 'UPDATE', 'update', 3, 'emp', 'UPDATE EMP SET salary = salary + $n WHERE dno = $d', [dict(n=1000, d=10), dict(n=2000, d=20), dict(n=500, d=30), dict(n=5000, d=10)], after='SELECT SUM(salary) FROM EMP', show=E,
    text='The total of all salaries is 264000 now. What is the total after this statement?', traps=[('UPDATE without WHERE changes every row', ' WHERE dno = $d', ''), ('Change applied to one row only', 'WHERE dno = $d', 'WHERE eno = (SELECT MIN(eno) FROM EMP WHERE dno = $d)')],
    wrong=[('264000', 'Change not applied')], hints=['Count the rows that match the WHERE condition. Each of them gets the increase.'],
    sol='Only the rows of department $d change. New total = 264000 + $n × (rows in department $d) = <b>$out</b>.')

sql('CS10-update-table', C, 'UPDATE', 'update', 3, 'stu', "UPDATE STUDENT SET marks = marks + 5 WHERE stream = '$s'", [dict(s='Commerce', o='Science'), dict(s='Science', o='Commerce'), dict(s='Arts', o='Science')], after='SELECT name, marks FROM STUDENT ORDER BY roll', show=S,
    text='Which table shows the names and marks after this statement?', traps=[('UPDATE without WHERE changes every row', " WHERE stream = '$s'", ''), ('Condition matched to the wrong rows', "stream = '$s'", "stream = '$o'"), ('Change not applied', 'marks + 5', 'marks + 0')],
    hints=['Only rows whose stream matches are changed. NULL + 5 is still NULL.'], sol='Only the $s rows get 5 more marks. A NULL mark stays NULL, because NULL + 5 is NULL.')

sql('CS10-delete', C, 'DELETE and DROP', 'delete', 2, 'emp', 'DELETE FROM EMP WHERE salary < $s', [dict(s=38000), dict(s=45000), dict(s=52000), dict(s=30000)], after='SELECT COUNT(*) FROM EMP', show=E, mode='type',
    text='How many rows are left in EMP after this statement?', traps=[('< treated as <=', '< $s', '<= $s'), ('DELETE without WHERE removes every row', ' WHERE salary < $s', ''), ('Comparison direction reversed', '< $s', '> $s')],
    hints=['Rows where the condition is TRUE are deleted. A salary equal to $s is not less than $s.'], sol='Rows with a salary below $s are removed. Rows left: <b>$out</b>.')

mcq('CS10-drop', C, 'DELETE and DROP', 'delete', 2, [
    pick('What is the difference between <code>DELETE FROM EMP</code> and <code>DROP TABLE EMP</code>?', 'DELETE removes all rows but keeps the empty table; DROP removes the table itself', ['DELETE removes the table; DROP removes the rows', 'Both remove only the rows', 'DROP can be used with WHERE; DELETE cannot'], 'DELETE is DML and works on rows. DROP is DDL and removes the table with its structure.', 'DELETE and DROP confused'),
    pick('Which statement removes only the employees of department 20?', '<code>DELETE FROM EMP WHERE dno = 20</code>', ['<code>DROP FROM EMP WHERE dno = 20</code>', '<code>DELETE EMP WHERE dno = 20</code>', '<code>REMOVE FROM EMP WHERE dno = 20</code>'], 'The form is DELETE FROM table WHERE condition.', 'DELETE syntax'),
    pick('What does <code>DELETE FROM EMP;</code> do, with no WHERE clause?', 'It deletes every row of EMP', ['It deletes the first row only', 'It gives an error', 'It deletes the table EMP'], 'Without WHERE, the command applies to all rows. The table stays, empty.', 'DELETE without WHERE removes every row')],
    hints=['DELETE = rows. DROP = whole table.'])

sql('CS10-alter', C, 'ALTER TABLE', 'alter', 3, 'emp', '$q', [dict(q='ALTER TABLE DEPT ADD budget INT', w1='3', w2='5'), dict(q='ALTER TABLE DEPT DROP COLUMN loc', w1='3', w2='4'), dict(q='ALTER TABLE EMP ADD city VARCHAR(20)', w1='5', w2='7'), dict(q='ALTER TABLE EMP DROP COLUMN comm', w1='5', w2='6')],
    after="SELECT COUNT(*) FROM pragma_table_info(CASE WHEN '$q' LIKE '%DEPT%' THEN 'DEPT' ELSE 'EMP' END)", text='What is the <b>degree</b> of the changed table after this statement?', wrong=[('$w1', 'ALTER thought not to change the degree'), ('$w2', 'Degree and cardinality swapped')],
    hints=['ALTER TABLE ... ADD gives one more column. DROP COLUMN gives one fewer.'], sol='ADD puts in a new column (filled with NULL); DROP COLUMN removes one. The degree becomes <b>$out</b>. The number of rows does not change.')

mcq('CS10-alter-syntax', C, 'ALTER TABLE', 'alter', 3, [
    pick('Which statement adds a primary key to an existing table STUDENT on the column roll?', '<code>ALTER TABLE STUDENT ADD PRIMARY KEY (roll)</code>', ['<code>UPDATE STUDENT SET PRIMARY KEY = roll</code>', '<code>ALTER STUDENT PRIMARY KEY roll</code>', '<code>INSERT PRIMARY KEY (roll) INTO STUDENT</code>'], 'Structure changes use ALTER TABLE. The primary key is added with ADD PRIMARY KEY (column).', 'ALTER syntax'),
    pick('Which statement removes the primary key from the table STUDENT?', '<code>ALTER TABLE STUDENT DROP PRIMARY KEY</code>', ['<code>DELETE PRIMARY KEY FROM STUDENT</code>', '<code>DROP TABLE STUDENT PRIMARY KEY</code>', '<code>ALTER TABLE STUDENT DELETE PRIMARY KEY</code>'], 'ALTER TABLE ... DROP PRIMARY KEY removes the key, not the column or its data.', 'ALTER syntax'),
    pick('Which statement adds a new column email to STUDENT?', '<code>ALTER TABLE STUDENT ADD email VARCHAR(40)</code>', ['<code>UPDATE STUDENT ADD email VARCHAR(40)</code>', '<code>INSERT INTO STUDENT email VARCHAR(40)</code>', '<code>ALTER STUDENT ADD COLUMN email</code>'], 'ALTER TABLE table ADD column datatype. UPDATE and INSERT work on rows, not on structure.', 'ALTER and UPDATE confused'),
    pick('A new column is added to a table that already has 6 rows. What do the 6 rows hold in the new column?', 'NULL', ['0', 'An empty string in quotes', 'The value of the previous column'], 'Existing rows get NULL in a newly added column, unless a default value is given.', 'New column values')],
    hints=['ALTER TABLE ... ADD / DROP changes the structure.'])

typed('CS10-commands', C, 'Database commands', 'commands', 2, [
    dict(text='Type the command that shows the structure of the table EMP (its columns and data types).', answer='DESCRIBE EMP', alts=['DESC EMP', 'DESCRIBE EMP;', 'DESC EMP;'], traps=[('SHOW EMP', 'SHOW and DESCRIBE confused'), ('SELECT * FROM EMP', 'Structure and data confused')], sol='<code>DESCRIBE EMP;</code> (or DESC EMP;) lists the columns, types and keys.', note='Type the SQL command.', err='Command recall'),
    dict(text='Type the command that lists all the tables in the current database.', answer='SHOW TABLES', alts=['SHOW TABLES;'], traps=[('SHOW DATABASES', 'SHOW TABLES and SHOW DATABASES confused'), ('DESCRIBE TABLES', 'SHOW and DESCRIBE confused')], sol='<code>SHOW TABLES;</code> lists the tables of the database in use.', note='Type the SQL command.', err='Command recall'),
    dict(text='Type the command that makes the database <b>school</b> the current database.', answer='USE school', alts=['USE school;'], traps=[('OPEN school', 'Command recall'), ('CREATE DATABASE school', 'CREATE and USE confused')], sol='<code>USE school;</code> selects the database to work in.', note='Type the SQL command.', err='Command recall'),
    dict(text='Type the command that creates a new database named <b>school</b>.', answer='CREATE DATABASE school', alts=['CREATE DATABASE school;'], traps=[('CREATE school', 'Command recall'), ('USE school', 'CREATE and USE confused')], sol='<code>CREATE DATABASE school;</code>', note='Type the SQL command.', err='Command recall'),
    dict(text='Type the command that removes the table EMP completely, with its structure.', answer='DROP TABLE EMP', alts=['DROP TABLE EMP;'], traps=[('DELETE FROM EMP', 'DELETE and DROP confused'), ('DELETE TABLE EMP', 'DELETE and DROP confused'), ('DROP EMP', 'Command recall')], sol='<code>DROP TABLE EMP;</code> removes the table itself. DELETE would only empty it.', note='Type the SQL command.', err='Command recall'),
    dict(text='Type the command that lists all the databases on the server.', answer='SHOW DATABASES', alts=['SHOW DATABASES;'], traps=[('SHOW TABLES', 'SHOW TABLES and SHOW DATABASES confused')], sol='<code>SHOW DATABASES;</code>', note='Type the SQL command.', err='Command recall')],
    hints=['CREATE DATABASE, USE, SHOW DATABASES, SHOW TABLES, DESCRIBE, DROP TABLE.'])

review(C, 'types', 'Data types', 'CHAR(n) is fixed length, VARCHAR(n) is variable length. INT holds whole numbers, FLOAT and DECIMAL hold fractions, DATE holds a date.',
       ["CHAR(5), VARCHAR(30)", 'INT, FLOAT, DECIMAL(7,2)', "DATE  ->  '2027-03-31'"], 'Writing a date as DD-MM-YYYY.', 'VARCHAR VARies. CHAR is a fixed CHAIR: same size whoever sits.')
review(C, 'constraints', 'Constraints', 'NOT NULL forbids empty values. UNIQUE forbids duplicates. PRIMARY KEY does both, and a table has only one.',
       ['roll INT PRIMARY KEY', 'name VARCHAR(30) NOT NULL', 'phone VARCHAR(10) UNIQUE'], 'Giving a table two primary keys.', 'Primary key = Unique + Not null. Remember PUN.')
review(C, 'insert', 'INSERT', 'INSERT INTO adds rows. Text and dates go in quotes. To fill only some columns, list them.',
       ["INSERT INTO DEPT VALUES (50, 'Admin', 'Salem');", "INSERT INTO DEPT (dno, dname) VALUES (50, 'Admin');"], 'Leaving the quotes off text values, or giving fewer values than columns without listing the columns.', 'INSERT INTO: the word INTO is never optional in the exam.')
review(C, 'update', 'UPDATE', 'UPDATE changes values in existing rows. Only rows matching WHERE change. With no WHERE, every row changes.',
       ['UPDATE EMP SET salary = salary + 1000 WHERE dno = 10;'], 'Forgetting WHERE and changing the whole table.', 'No WHERE means everywhere.')
review(C, 'delete', 'DELETE and DROP', 'DELETE removes rows (DML) and keeps the table. DROP TABLE removes the table itself (DDL).',
       ['DELETE FROM EMP WHERE dno = 20;', 'DELETE FROM EMP;      -- empties the table', 'DROP TABLE EMP;       -- table gone'], 'Writing DROP when only some rows must go.', 'DELETE empties the bucket. DROP throws the bucket away.')
review(C, 'alter', 'ALTER TABLE', 'ALTER TABLE changes the structure: add or remove a column, add or remove the primary key. Existing rows get NULL in a new column.',
       ['ALTER TABLE T ADD city VARCHAR(20);', 'ALTER TABLE T DROP COLUMN city;', 'ALTER TABLE T ADD PRIMARY KEY (roll);', 'ALTER TABLE T DROP PRIMARY KEY;'], 'Using UPDATE to add a column.', 'ALTER changes the furniture, UPDATE changes what is in the drawers.')
review(C, 'commands', 'Database commands', 'CREATE DATABASE makes a database, USE selects it, SHOW lists databases or tables, DESCRIBE shows the structure of a table.',
       ['CREATE DATABASE school;', 'USE school;', 'SHOW DATABASES;   SHOW TABLES;', 'DESCRIBE EMP;     DROP TABLE EMP;'], 'Using SHOW to see the structure of one table. That is DESCRIBE.', 'SHOW lists names. DESCRIBE opens one up.')

# ---------------- Chapter 111: Queries and aggregates ----------------
C = 111
sql('CS11-where', C, 'WHERE', 'where', 1, 'emp', 'SELECT COUNT(*) FROM EMP WHERE salary $op $s', [dict(op='>', s=38000, o='>='), dict(op='>=', s=45000, o='>'), dict(op='<', s=52000, o='<='), dict(op='<=', s=38000, o='<'), dict(op='<>', s=38000, o='=')],
    traps=[('Boundary value handled wrongly', 'salary $op $s', 'salary $o $s')], show=E, hints=['Check each salary against the condition. Mind whether the boundary value itself is included.'],
    sol='Count the rows where <code>salary $op $s</code> is true: <b>$out</b>.')

sql('CS11-and-or', C, 'AND, OR, NOT', 'logic', 2, 'emp', 'SELECT name FROM EMP WHERE dno = $d $lg salary $op $s', [dict(d=10, lg='AND', op='>', r='<', s=50000, o='OR'), dict(d=20, lg='OR', op='<', r='>', s=35000, o='AND'), dict(d=10, lg='AND', op='<', r='>', s=60000, o='OR'), dict(d=30, lg='OR', op='>', r='<', s=50000, o='AND')],
    traps=[('AND and OR confused', '$lg', '$o'), ('Comparison direction reversed', 'salary $op $s', 'salary $r $s'), ('Only the first condition used', ' $lg salary $op $s', '')], show=E,
    hints=['AND needs both conditions true. OR needs at least one.'], sol='$lg: check both conditions for every row. The query returns $out row(s).')

sql('CS11-precedence', C, 'AND, OR, NOT', 'logic', 4, 'emp', 'SELECT COUNT(*) FROM EMP WHERE dno = $a OR dno = $b AND salary > $s', [dict(a=10, b=20, s=40000), dict(a=20, b=10, s=50000), dict(a=30, b=10, s=60000), dict(a=10, b=30, s=20000)],
    traps=[('AND evaluated after OR', 'dno = $a OR dno = $b AND', '(dno = $a OR dno = $b) AND'), ('AND and OR confused', 'AND', 'OR')], show=E, novel=True,
    hints=['AND is done before OR, like × before + in maths.', 'Read it as: dno = $a OR (dno = $b AND salary > $s).'],
    sol='AND binds tighter than OR, so the condition is dno = $a OR (dno = $b AND salary > $s). Rows returned: <b>$out</b>.')

sql('CS11-between', C, 'BETWEEN and IN', 'between-in', 2, 'emp', 'SELECT COUNT(*) FROM EMP WHERE salary BETWEEN $a AND $b', [dict(a=38000, b=52000), dict(a=30000, b=45000), dict(a=40000, b=61000), dict(a=38000, b=38000)],
    traps=[('BETWEEN thought to leave out the end values', 'salary BETWEEN $a AND $b', 'salary > $a AND salary < $b'), ('BETWEEN upper limit left out', 'salary BETWEEN $a AND $b', 'salary >= $a AND salary < $b'), ('NOT BETWEEN confused with BETWEEN', 'salary BETWEEN', 'salary NOT BETWEEN')], show=E,
    hints=['BETWEEN a AND b includes both a and b.'], sol='BETWEEN includes both end values: salary ≥ $a and salary ≤ $b. Rows: <b>$out</b>.')

sql('CS11-in', C, 'BETWEEN and IN', 'between-in', 2, 'stu', "SELECT name FROM STUDENT WHERE city $n ('$a', '$b')", [dict(n='IN', o='NOT IN', a='Chennai', b='Salem'), dict(n='NOT IN', o='IN', a='Chennai', b='Salem'), dict(n='IN', o='NOT IN', a='Madurai', b='Salem'), dict(n='NOT IN', o='IN', a='Madurai', b='Delhi')],
    traps=[('IN and NOT IN confused', "city $n (", "city $o ("), ('Only the first value of the IN list used', "('$a', '$b')", "('$a')"), ('Only the last value of the IN list used', "('$a', '$b')", "('$b')")], show=S,
    hints=['IN (a, b) is true when the value equals a OR b.'], sol="<code>IN ('$a', '$b')</code> matches a city equal to either value; NOT IN matches the rest. The query returns $out row(s).")

sql('CS11-like', C, 'LIKE', 'like', 3, 'stu', "SELECT name FROM STUDENT WHERE name LIKE '$p'", [dict(p='%a', q='%a%', r='a%'), dict(p='_h%', q='%h%', r='h%'), dict(p='A%', q='%A%', r='_A%'), dict(p='____', q='%', r='_____'), dict(p='%ar%', q='ar%', r='%ar'), dict(p='E_____', q='E%', r='E____')],
    traps=[('Wildcards % and _ confused', "LIKE '$p'", "LIKE '$q'"), ('Position of the wildcard misread', "LIKE '$p'", "LIKE '$r'"), ('LIKE and NOT LIKE confused', 'name LIKE', 'name NOT LIKE')], show=S,
    hints=['% stands for any number of characters, including none. _ stands for exactly one character.'],
    sol="In the pattern '$p', % matches any run of characters and each _ matches exactly one. The query returns $out row(s).")

sql('CS11-null', C, 'NULL', 'null', 2, 'emp', 'SELECT COUNT(*) FROM EMP WHERE comm $t', [dict(t='IS NULL', o='IS NOT NULL', e='= NULL'), dict(t='IS NOT NULL', o='IS NULL', e='<> NULL'), dict(t='= NULL', o='IS NULL', e='IS NOT NULL'), dict(t='> 1500', o='>= 1500', e='IS NOT NULL')],
    traps=[('IS NULL and IS NOT NULL confused', 'comm $t', 'comm $o'), ('NULL compared with = or other operators', 'comm $t', 'comm $e')], show=E,
    hints=['NULL means "no value". It can be tested only with IS NULL or IS NOT NULL.', 'Any comparison with NULL using =, <> or > is never true.'],
    sol='NULL is tested with IS NULL / IS NOT NULL. A comparison such as = NULL is never true, and rows with NULL never pass &gt; or &lt;. Result: <b>$out</b>.')

sql('CS11-null-math', C, 'NULL', 'null', 3, 'emp', 'SELECT salary + comm FROM EMP WHERE eno = $e', [dict(e=1, w='52000'), dict(e=2, w='38000'), dict(e=3, w='45000'), dict(e=6, w='61000')], show=E, mode='type',
    wrong=[('$w', 'NULL treated as zero'), ('0', 'NULL treated as zero')], hints=['Any arithmetic with NULL gives NULL.'],
    sol='If comm is NULL, salary + comm is NULL, not the salary. Otherwise the two are added. Result: <b>$out</b>.')

sql('CS11-distinct', C, 'DISTINCT', 'distinct', 2, 'emp', 'SELECT COUNT(DISTINCT $c) FROM EMP', [dict(c='dno'), dict(c='salary'), dict(c='comm')],
    traps=[('DISTINCT ignored', 'COUNT(DISTINCT $c)', 'COUNT($c)'), ('NULL counted by COUNT', 'COUNT(DISTINCT $c)', 'COUNT(*)')], show=E, wrong=[('4', 'NULL counted as a distinct value')],
    hints=['DISTINCT removes repeats. COUNT of a column skips NULL.'], sol='DISTINCT keeps one copy of each value, and COUNT ignores NULL. Result: <b>$out</b>.')

sql('CS11-order', C, 'ORDER BY', 'order', 2, 'stu', "SELECT name, marks FROM STUDENT WHERE stream = '$s' ORDER BY $k", [dict(s='Science', k='marks DESC', o='marks', n='name'), dict(s='Commerce', k='marks', o='marks DESC', n='name DESC'), dict(s='Science', k='name DESC', o='name', n='marks'), dict(s='Science', k='marks, name DESC', o='marks DESC, name', n='name')],
    traps=[('Ascending and descending confused', 'ORDER BY $k', 'ORDER BY $o'), ('Sorted on the wrong column', 'ORDER BY $k', 'ORDER BY $n'), ('WHERE condition ignored', " WHERE stream = '$s'", '')], show=S,
    hints=['ORDER BY sorts in ascending order unless DESC is written.'], sol='Rows of the $s stream, sorted by <code>$k</code>. Ascending is the default; DESC reverses it.')

sql('CS11-order-two', C, 'ORDER BY', 'order', 3, 'emp', 'SELECT name FROM EMP ORDER BY $a, $b', [dict(a='dno', b='salary DESC', x='dno', y='salary'), dict(a='salary', b='name DESC', x='salary', y='name'), dict(a='dno DESC', b='name', x='dno', y='name'), dict(a='salary DESC', b='name', x='salary DESC', y='name DESC')],
    traps=[('Second sort key direction misread', 'ORDER BY $a, $b', 'ORDER BY $x, $y'), ('Only the first sort key used', ', $b', ', eno'), ('Sort keys applied in the wrong order', 'ORDER BY $a, $b', 'ORDER BY $b, $a')], show=E, novel=True,
    hints=['Sort by the first key. The second key only decides the order among rows that tie on the first.'], sol='Rows are sorted by $a first; ties are broken by $b.')

sql('CS11-aggregate', C, 'Aggregate functions', 'aggregate', 2, 'emp', 'SELECT $f(salary) FROM EMP WHERE dno = $d', [dict(f='SUM', g='MAX', h='COUNT', d=10), dict(f='MAX', g='MIN', h='SUM', d=20), dict(f='MIN', g='MAX', h='COUNT', d=10), dict(f='AVG', g='SUM', h='MAX', d=20), dict(f='COUNT', g='SUM', h='MAX', d=10)],
    traps=[('Aggregate functions confused', '$f(salary)', '$g(salary)'), ('Aggregate functions mixed up', '$f(salary)', '$h(salary)'), ('WHERE condition ignored', ' WHERE dno = $d', '')], show=E,
    hints=['First keep only the rows of department $d. Then apply $f to their salaries.'], sol='Filter to department $d, then $f of the salaries = <b>$out</b>.')

sql('CS11-count', C, 'Aggregate functions', 'aggregate', 3, 'emp', 'SELECT COUNT($c) FROM EMP', [dict(c='*', o='comm'), dict(c='comm', o='*'), dict(c='name', o='DISTINCT dno')],
    traps=[('COUNT(*) and COUNT(column) confused', 'COUNT($c)', 'COUNT($o)')], show=E, wrong=[('5', 'Counting slip')],
    hints=['COUNT(*) counts rows. COUNT(column) counts only the rows where that column is not NULL.'], sol='COUNT(*) counts every row; COUNT(column) skips NULL values. Result: <b>$out</b>.')

sql('CS11-avg-null', C, 'Aggregate functions', 'aggregate', 4, 'stu', 'SELECT $f(marks) FROM STUDENT', [dict(f='AVG', w='65.1667'), dict(f='COUNT', w='6'), dict(f='MIN', w='0'), dict(f='SUM', w='0')], show=S, mode='type', novel=True,
    wrong=[('$w', 'NULL counted by an aggregate function'), ('NULL', 'Thinks one NULL makes the whole result NULL')], hints=['Aggregate functions skip NULL values completely.'],
    sol='Aggregates ignore NULL. Dinesh has no marks, so only five values are used. $f(marks) = <b>$out</b>.')

sql('CS11-group', C, 'GROUP BY', 'group', 3, 'emp', 'SELECT dno, $f FROM EMP GROUP BY dno ORDER BY dno', [dict(f='COUNT(*)', g='COUNT(comm)', h='SUM(salary)'), dict(f='MAX(salary)', g='MIN(salary)', h='SUM(salary)'), dict(f='SUM(salary)', g='MAX(salary)', h='COUNT(*)'), dict(f='COUNT(comm)', g='COUNT(*)', h='SUM(comm)')],
    traps=[('Aggregate functions confused', 'dno, $f', 'dno, $g'), ('Aggregate functions mixed up', 'dno, $f', 'dno, $h'), ('GROUP BY ignored: one row for the whole table', 'dno, $f FROM EMP GROUP BY dno', "'all' AS dno, $f FROM EMP")], show=E,
    hints=['GROUP BY dno makes one group per department. The function is worked out separately inside each group.'], sol='One output row per department: the function $f is applied within each group.')

sql('CS11-group-stream', C, 'GROUP BY', 'group', 3, 'stu', 'SELECT $k, $f FROM STUDENT GROUP BY $k ORDER BY $k', [dict(k='stream', f='MAX(marks)', g='MIN(marks)', h='COUNT(*)'), dict(k='city', f='COUNT(*)', g='COUNT(marks)', h='SUM(marks)'), dict(k='stream', f='COUNT(marks)', g='COUNT(*)', h='MAX(marks)'), dict(k='city', f='SUM(marks)', g='MAX(marks)', h='COUNT(*)')],
    traps=[('Aggregate functions confused', '$k, $f', '$k, $g'), ('Aggregate functions mixed up', '$k, $f', '$k, $h'), ('Grouped on the wrong column', 'GROUP BY $k ORDER BY $k', 'GROUP BY roll % 2 ORDER BY $k')], show=S,
    hints=['Make one group for each different value of $k, then apply the function inside each group.'], sol='One row per $k. Inside each group, $f is computed; NULL marks are skipped.')

sql('CS11-having', C, 'HAVING', 'having', 3, 'emp', 'SELECT dno, COUNT(*) FROM EMP GROUP BY dno HAVING $h ORDER BY dno', [dict(h='COUNT(*) > 1', o='COUNT(*) >= 1', p='COUNT(*) > 2'), dict(h='SUM(salary) > 70000', o='SUM(salary) > 30000', p='SUM(salary) > 100000'), dict(h='MAX(salary) < 50000', o='MIN(salary) < 50000', p='MAX(salary) < 35000'), dict(h='COUNT(*) = 2', o='COUNT(*) >= 2', p='COUNT(*) <= 2')],
    traps=[('HAVING condition ignored', ' HAVING $h', ''), ('HAVING condition read loosely', 'HAVING $h', 'HAVING $o'), ('HAVING condition read too strictly', 'HAVING $h', 'HAVING $p')], show=E,
    hints=['First form the groups. HAVING then keeps only the GROUPS that pass the condition.'], sol='Groups are formed per department; HAVING <code>$h</code> keeps only the groups that satisfy it.')

mcq('CS11-where-having', C, 'HAVING', 'having', 3, [
    pick('What is the difference between WHERE and HAVING?', 'WHERE filters rows before grouping; HAVING filters groups after grouping', ['HAVING filters rows before grouping; WHERE filters groups', 'They are the same', 'WHERE works only with numbers and HAVING only with text'], 'WHERE acts on single rows, HAVING on the groups made by GROUP BY.', 'WHERE and HAVING confused'),
    pick('Which query is NOT valid?', '<code>SELECT dno, COUNT(*) FROM EMP WHERE COUNT(*) > 1 GROUP BY dno</code>', ['<code>SELECT dno, COUNT(*) FROM EMP GROUP BY dno HAVING COUNT(*) > 1</code>', '<code>SELECT dno, COUNT(*) FROM EMP WHERE salary > 30000 GROUP BY dno</code>', '<code>SELECT COUNT(*) FROM EMP WHERE dno = 10</code>'], 'An aggregate function cannot be used in WHERE. A condition on a group total belongs in HAVING.', 'WHERE and HAVING confused'),
    pick('What is the correct order of clauses in a SELECT statement?', 'SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY', ['SELECT, FROM, GROUP BY, WHERE, HAVING, ORDER BY', 'SELECT, WHERE, FROM, GROUP BY, ORDER BY, HAVING', 'SELECT, FROM, WHERE, ORDER BY, GROUP BY, HAVING'], 'The fixed order is SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY.', 'Order of SQL clauses')],
    hints=['WHERE before GROUP BY, HAVING after it, ORDER BY last.'])
must('emp', good=['SELECT dno, COUNT(*) FROM EMP GROUP BY dno HAVING COUNT(*) > 1', 'SELECT dno, COUNT(*) FROM EMP WHERE salary > 30000 GROUP BY dno'], bad=['SELECT dno, COUNT(*) FROM EMP WHERE COUNT(*) > 1 GROUP BY dno', 'SELECT name FROM EMP ORDER salary', 'SELECT name, FROM EMP', 'SELECT name FROM EMP WHERE salary => 30000', 'SELECT * FROM EMP, DEPT WHERE dno = 10'])

mcq('CS11-find-error', C, 'Errors in queries', 'sql-errors', 3, [
    pick('This query has one error. What is it?<pre class="code">SELECT name FROM EMP ORDER salary;</pre>', 'The keyword BY is missing after ORDER', ['FROM must come after ORDER', 'name must be written in quotes', 'A WHERE clause is compulsory'], 'Sorting is written ORDER BY column.', 'SQL syntax slip'),
    pick('This query has one error. What is it?<pre class="code">SELECT name, FROM EMP;</pre>', 'There is an extra comma before FROM', ['The table name must be in quotes', 'SELECT needs a WHERE clause', 'name must be written as EMP(name)'], 'Column names are separated by commas, with no comma after the last one.', 'SQL syntax slip'),
    pick('This query runs but returns no rows. Why?<pre class="code">SELECT name FROM EMP WHERE comm = NULL;</pre>', 'NULL cannot be compared with =. It needs IS NULL', ['comm must be in quotes', 'NULL must be written as 0', 'The table has no NULL values'], 'A comparison with NULL is never true. Use <code>WHERE comm IS NULL</code>.', 'NULL compared with = or other operators'),
    pick('This query has one error. What is it?<pre class="code">SELECT name FROM EMP WHERE salary =&gt; 30000;</pre>', 'The operator must be written &gt;=', ['salary must be in quotes', 'WHERE must come before FROM', '30000 needs a rupee sign'], 'Greater than or equal to is <code>&gt;=</code>, never =&gt;.', 'SQL syntax slip')],
    skill='debug', hints=['Check the keywords, the commas and the operators.'])

order('CS11-arrange', C, 'Writing a query', 'write', 3, [
    dict(text='Put the clauses in order to list the name and salary of department 10, highest salary first.', db='emp', show=E, steps=['SELECT name, salary', 'FROM EMP', 'WHERE dno = 10', 'ORDER BY salary DESC'], sol='SELECT, FROM, WHERE, ORDER BY.'),
    dict(text='Put the clauses in order to show each stream that has more than one student, with its number of students.', db='stu', show=S, steps=['SELECT stream, COUNT(*)', 'FROM STUDENT', 'GROUP BY stream', 'HAVING COUNT(*) > 1'], sol='SELECT, FROM, GROUP BY, HAVING. The condition is on a group count, so it goes in HAVING.'),
    dict(text='Put the clauses in order to show, for each department, the total salary of employees earning above 35000, largest total first.', db='emp', show=E, steps=['SELECT dno, SUM(salary)', 'FROM EMP', 'WHERE salary > 35000', 'GROUP BY dno', 'ORDER BY SUM(salary) DESC'], sol='SELECT, FROM, WHERE (row filter), GROUP BY, ORDER BY.')],
    lang='sql', skill='query', hints=['Order of clauses: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY.'])

review(C, 'where', 'WHERE', 'WHERE keeps the rows for which the condition is true. Operators: =, <>, <, >, <=, >=.',
       ['SELECT name FROM EMP WHERE salary >= 45000;', '<> means not equal'], 'Including the boundary value with > or leaving it out with >=.', 'The = sign in >= is the invitation for the boundary value.')
review(C, 'logic', 'AND, OR, NOT', 'AND needs both conditions true. OR needs at least one. AND is evaluated before OR unless brackets say otherwise.',
       ['a OR b AND c   means   a OR (b AND c)', '(a OR b) AND c  needs the brackets'], 'Working left to right and doing OR before AND.', 'AND is ×, OR is +. Multiply first.')
review(C, 'between-in', 'BETWEEN and IN', 'BETWEEN a AND b includes both ends. IN (x, y, z) is true if the value equals any item of the list.',
       ['salary BETWEEN 30000 AND 45000', "city IN ('Chennai', 'Salem')", "city NOT IN ('Chennai')"], 'Leaving out the end values of BETWEEN.', 'BETWEEN the goalposts, and the posts count.')
review(C, 'like', 'LIKE', 'LIKE matches patterns. % stands for any number of characters (even none). _ stands for exactly one character.',
       ["'A%'   starts with A", "'%a'   ends with a", "'_h%'  second letter is h", "'____' exactly four characters"], 'Treating _ like %, or forgetting that % can match nothing.', '% is a rubber band (any length). _ is one empty box.')
review(C, 'null', 'NULL', 'NULL means no value. It is not zero and not an empty string. Test it with IS NULL or IS NOT NULL. Arithmetic with NULL gives NULL.',
       ['WHERE comm IS NULL', 'WHERE comm IS NOT NULL', 'salary + NULL  ->  NULL'], 'Writing comm = NULL, which is never true.', 'NULL is an unanswered question, and you cannot compare an unanswered question.')
review(C, 'distinct', 'DISTINCT', 'DISTINCT removes duplicate values from the result.',
       ['SELECT DISTINCT dno FROM EMP;', 'SELECT COUNT(DISTINCT dno) FROM EMP;'], 'Counting NULL as one of the distinct values inside COUNT.', 'DISTINCT = each value once.')
review(C, 'order', 'ORDER BY', 'ORDER BY sorts the result: ascending by default, DESC for descending. A second key sorts only the rows that tie on the first.',
       ['ORDER BY marks DESC', 'ORDER BY dno, salary DESC'], 'Applying DESC to both keys when it is written after only one.', 'DESC sticks only to the column just before it.')
review(C, 'aggregate', 'Aggregate functions', 'SUM, AVG, MAX, MIN and COUNT work on a column of values and give one result. They all ignore NULL. COUNT(*) counts rows.',
       ['COUNT(*)     -> all rows', 'COUNT(comm)  -> rows where comm is not NULL', 'AVG(marks)   -> sum of non-NULL ÷ count of non-NULL'], 'Dividing by the total number of rows in AVG when some values are NULL.', 'Aggregates walk past NULL as if it is not there.')
review(C, 'group', 'GROUP BY', 'GROUP BY makes one group for each different value of a column. Aggregate functions are then worked out inside each group, giving one row per group.',
       ['SELECT dno, COUNT(*) FROM EMP GROUP BY dno;', 'SELECT stream, MAX(marks) FROM STUDENT GROUP BY stream;'], 'Giving one total for the whole table instead of one per group.', 'GROUP BY = sort students into houses, then count each house.')
review(C, 'having', 'HAVING', 'WHERE filters rows before grouping. HAVING filters the groups afterwards, and may use aggregate functions.',
       ['SELECT dno, COUNT(*) FROM EMP\nGROUP BY dno HAVING COUNT(*) > 1;'], 'Putting COUNT(*) > 1 in WHERE.', 'WHERE checks each student at the gate. HAVING checks each house after the teams are formed.')
review(C, 'sql-errors', 'Common errors in queries', 'Typical slips: ORDER without BY, a comma before FROM, => for >=, = NULL for IS NULL, an aggregate inside WHERE.',
       ['ORDER BY, GROUP BY: two words', '>=  <=  <>', 'IS NULL'], 'Writing =>.', 'Read the query aloud: "greater than or equal" is typed in that order, > then =.')
review(C, 'write', 'Order of clauses', 'Every SELECT statement uses the same order of clauses.',
       ['SELECT   columns', 'FROM     table', 'WHERE    row condition', 'GROUP BY column', 'HAVING   group condition', 'ORDER BY column'], 'Putting ORDER BY before GROUP BY, or WHERE after GROUP BY.', 'Some French Waiters Grow Healthy Oranges.')

# ---------------- Chapter 112: Joins ----------------
C = 112
sql('CS12-cartesian', C, 'Cartesian product', 'product', 2, 'emp', 'SELECT COUNT(*) FROM EMP, DEPT$w', [dict(w='', o=' WHERE EMP.dno = DEPT.dno'), dict(w=' WHERE EMP.dno = DEPT.dno', o=''), dict(w=" WHERE loc = 'Chennai'", o=" WHERE EMP.dno = DEPT.dno AND loc = 'Chennai'"), dict(w=' WHERE salary > 50000', o=' WHERE EMP.dno = DEPT.dno AND salary > 50000')],
    traps=[('Cartesian product and equi-join confused', 'FROM EMP, DEPT$w', 'FROM EMP, DEPT$o')], wrong=[('10', 'Rows added instead of multiplied'), ('6', 'Counting slip'), ('4', 'Counting slip')],
    hints=['With no joining condition, every row of EMP is paired with every row of DEPT.', 'A joining condition EMP.dno = DEPT.dno keeps only the matching pairs.'],
    sol='Two tables with no joining condition give every possible pair (6 × 4 = 24). A condition then keeps only the pairs that satisfy it. Result: <b>$out</b>.')

sql('CS12-equi', C, 'Equi-join', 'equi', 3, 'emp', "SELECT name, dname FROM EMP, DEPT WHERE EMP.dno = DEPT.dno AND $c", [dict(c="loc = 'Chennai'", o="loc = 'Delhi'"), dict(c='salary < 40000', o='salary > 40000'), dict(c='comm IS NULL', o='comm IS NOT NULL'), dict(c="dname = 'Sales'", o="dname = 'Accounts'")],
    traps=[('Condition matched to the wrong rows', '$c', '$o'), ('Extra condition ignored', ' AND $c', ''), ('Names paired with the wrong department', 'EMP.dno = DEPT.dno', 'EMP.dno + 10 = DEPT.dno')],
    hints=['For each employee, find the DEPT row with the same dno. Then apply the extra condition.'], sol='Each employee is matched to their department through dno, then the condition <code>$c</code> filters the pairs.')

sql('CS12-equi-count', C, 'Equi-join', 'equi', 2, 'emp', "SELECT COUNT(*) FROM EMP E, DEPT D WHERE E.dno = D.dno AND D.dname = '$n'", [dict(n='Sales'), dict(n='Accounts'), dict(n='IT'), dict(n='HR')],
    traps=[('Extra condition ignored', " AND D.dname = '$n'", ''), ('Join condition left out', 'E.dno = D.dno AND ', '')],
    hints=['E and D are short names (aliases) for the tables. Count the employees whose department name is $n.'], sol='Match each employee to a department, then keep the $n department: <b>$out</b> row(s). A department with no employees gives 0.')

sql('CS12-join-on', C, 'JOIN ... ON', 'join-on', 3, 'emp', 'SELECT COUNT(*) FROM EMP JOIN DEPT ON EMP.dno = DEPT.dno WHERE $c', [dict(c='salary > 40000', o='salary >= 38000'), dict(c="loc = 'Chennai'", o="loc <> 'Chennai'"), dict(c="loc = 'Mumbai'", o="loc = 'Delhi'"), dict(c='comm > 1500', o='comm >= 1500')],
    traps=[('Condition matched to the wrong rows', 'WHERE $c', 'WHERE $o'), ('WHERE condition ignored', ' WHERE $c', ''), ('Join condition left out', 'EMP JOIN DEPT ON EMP.dno = DEPT.dno', 'EMP, DEPT')],
    hints=['JOIN ... ON is another way to write the joining condition. WHERE then filters the joined rows.'], sol='EMP JOIN DEPT ON EMP.dno = DEPT.dno pairs each employee with their department. WHERE <code>$c</code> then keeps <b>$out</b> row(s).')

sql('CS12-who', C, 'Equi-join', 'equi', 2, 'emp', "SELECT $x FROM EMP, DEPT WHERE EMP.dno = DEPT.dno AND name = '$n'", [dict(x='dname', y='loc', n='Deepak'), dict(x='loc', y='dname', n='Bala'), dict(x='dname', y='loc', n='Farhan'), dict(x='loc', y='dname', n='Esha')], mode='type',
    traps=[('Wrong column read from the joined row', 'SELECT $x', 'SELECT $y')], hints=['Find the employee, read their dno, then look up that dno in DEPT.'], sol='$n\'s dno leads to one row of DEPT. Its $x is <b>$out</b>.')

sql('CS12-group', C, 'Join with GROUP BY', 'join-group', 4, 'emp', 'SELECT dname, $f FROM EMP E, DEPT D WHERE E.dno = D.dno GROUP BY dname ORDER BY dname', [dict(f='COUNT(*)', g='SUM(salary)'), dict(f='MAX(salary)', g='MIN(salary)'), dict(f='SUM(salary)', g='MAX(salary)')],
    traps=[('Aggregate functions confused', 'dname, $f', 'dname, $g'), ('Join condition left out', ' WHERE E.dno = D.dno', ''), ('Departments without employees shown', 'FROM EMP E, DEPT D WHERE E.dno = D.dno', 'FROM DEPT D LEFT JOIN EMP E ON E.dno = D.dno')], novel=True,
    hints=['Join first, then group the joined rows by department name.', 'A department with no employee has no joined row, so it does not appear.'], sol='After the join there is one row per employee, carrying the department name. Grouping by dname gives one row per department that has employees.')

_cols = {}
for label, q in [('cart', 'SELECT * FROM EMP, DEPT'), ('equi', 'SELECT * FROM EMP, DEPT WHERE EMP.dno = DEPT.dno'), ('nat', 'SELECT * FROM EMP NATURAL JOIN DEPT')]:
    c_, r_, e_ = run_sql('emp', q)
    _cols[label] = (len(c_), len(r_))
typed('CS12-shape', C, 'Natural join', 'natural', 3, [
    dict(text='EMP has 5 columns and 6 rows. DEPT has 3 columns and 4 rows; every EMP.dno exists in DEPT. How many <b>%s</b> does this query return?' % what + code(q), answer=str(_cols[k][i]), traps=[(str(t), tag) for t, tag in traps if str(t) != str(_cols[k][i])],
         sol=sol % _cols[k], note='Type a number.', err='Counting slip')
    for k, q, what, i, traps, sol in [
        ('equi', 'SELECT * FROM EMP, DEPT WHERE EMP.dno = DEPT.dno;', 'columns', 0, [(7, 'Equi-join and natural join confused'), (15, 'Columns multiplied instead of added')], 'An equi-join keeps all columns of both tables, so dno appears twice: %d columns, %d rows.'),
        ('nat', 'SELECT * FROM EMP NATURAL JOIN DEPT;', 'columns', 0, [(8, 'Equi-join and natural join confused'), (15, 'Columns multiplied instead of added')], 'A natural join shows the common column dno only once: %d columns, %d rows.'),
        ('cart', 'SELECT * FROM EMP, DEPT;', 'rows', 1, [(6, 'Cartesian product and equi-join confused'), (10, 'Rows added instead of multiplied')], 'With no joining condition every pair is formed: %d columns, %d rows.'),
        ('nat', 'SELECT * FROM EMP NATURAL JOIN DEPT;', 'rows', 1, [(24, 'Cartesian product and equi-join confused'), (4, 'Counting slip')], 'Each employee matches exactly one department: %d columns, %d rows.'),
        ('equi', 'SELECT * FROM EMP, DEPT WHERE EMP.dno = DEPT.dno;', 'rows', 1, [(24, 'Cartesian product and equi-join confused'), (4, 'Counting slip')], 'Only matching pairs are kept: %d columns, %d rows.')]],
    hints=['Equi-join: common column appears twice. Natural join: common column appears once.'])

mcq('CS12-concepts', C, 'Joins: ideas', 'join-ideas', 2, [
    pick('What is the difference between an equi-join and a natural join?', 'A natural join shows the common column only once; an equi-join shows it twice', ['An equi-join shows the common column once; a natural join twice', 'A natural join needs no common column', 'An equi-join works only on numbers'], 'Both match rows on equal values of the common column. The natural join removes the duplicate column.', 'Equi-join and natural join confused'),
    pick('This query gives an error. Why?' + code('SELECT name, dno, dname FROM EMP, DEPT WHERE EMP.dno = DEPT.dno;'), 'dno exists in both tables, so it must be written as EMP.dno or DEPT.dno', ['Two tables cannot be used in one query', 'dname must be written before name', 'WHERE cannot compare two columns'], 'A column name that exists in both tables is ambiguous. Prefix it with the table name.', 'Ambiguous column in a join'),
    pick('Two tables are listed in FROM with no joining condition. What is the result called?', 'Cartesian product', ['Natural join', 'Equi-join', 'Union'], 'Every row of the first table is paired with every row of the second.', 'Cartesian product and equi-join confused'),
    pick('In <code>FROM EMP E, DEPT D</code>, what are E and D?', 'Table aliases: short names for the tables in this query', ['New tables created by the query', 'Column names', 'Primary keys'], 'An alias is a temporary short name, used as E.dno, D.dname.', 'Table alias')],
    hints=['A join matches rows of two tables on a common column.'])
must('emp', good=['SELECT name, EMP.dno, dname FROM EMP, DEPT WHERE EMP.dno = DEPT.dno'], bad=['SELECT name, dno, dname FROM EMP, DEPT WHERE EMP.dno = DEPT.dno'])

order('CS12-arrange', C, 'Writing a join', 'join-write', 3, [
    dict(text='Put the clauses in order to list each employee of a Chennai department with the department name.', db='emp', steps=['SELECT name, dname', 'FROM EMP, DEPT', 'WHERE EMP.dno = DEPT.dno', "AND loc = 'Chennai'"], sol='SELECT, FROM both tables, WHERE with the joining condition, then the extra condition with AND.'),
    dict(text='Put the clauses in order to show the number of employees in each department name.', db='emp', steps=['SELECT dname, COUNT(*)', 'FROM EMP JOIN DEPT', 'ON EMP.dno = DEPT.dno', 'GROUP BY dname'], sol='SELECT, FROM ... JOIN, ON with the joining condition, then GROUP BY.')],
    lang='sql', skill='query', hints=['The joining condition comes right after the tables.'])

review(C, 'product', 'Cartesian product in SQL', 'FROM A, B with no joining condition pairs every row of A with every row of B: rows multiply.',
       ['SELECT * FROM EMP, DEPT;   -- 6 × 4 = 24 rows'], 'Expecting only the matching rows without writing the joining condition.', 'No condition, every combination.')
review(C, 'equi', 'Equi-join', 'An equi-join keeps only the pairs where the common column is equal. Prefix the common column with the table name.',
       ['SELECT name, dname\nFROM EMP, DEPT\nWHERE EMP.dno = DEPT.dno;'], 'Leaving out the joining condition, or writing dno without a table name.', 'The common column is the handshake between the two tables.')
review(C, 'join-on', 'JOIN ... ON', 'JOIN ... ON is another way to write the joining condition. WHERE is then free for other filters.',
       ['SELECT name, dname\nFROM EMP JOIN DEPT ON EMP.dno = DEPT.dno\nWHERE salary > 40000;'], 'Writing WHERE in place of ON right after JOIN.', 'JOIN says which table, ON says how.')
review(C, 'join-group', 'Join with GROUP BY', 'Join the tables first, then group the joined rows. A parent row with no matching child does not appear in an equi-join.',
       ['SELECT dname, COUNT(*)\nFROM EMP E, DEPT D\nWHERE E.dno = D.dno\nGROUP BY dname;'], 'Listing a department that has no employees.', 'No match, no row.')
review(C, 'natural', 'Natural join', 'A natural join matches on the column with the same name in both tables and shows that column only once.',
       ['SELECT * FROM EMP NATURAL JOIN DEPT;', 'equi-join columns    = d1 + d2', 'natural join columns = d1 + d2 − 1'], 'Giving the same number of columns for an equi-join and a natural join.', 'Natural join is naturally tidy: no repeated column.')
review(C, 'join-ideas', 'Joins: key ideas', 'A join combines rows of two tables using a common column. An alias is a short temporary name for a table. A column that exists in both tables must be prefixed.',
       ['FROM EMP E, DEPT D', 'E.dno = D.dno'], 'Using an unprefixed common column and getting an "ambiguous column" error.', 'Two students with the same name: you must say which class.')
review(C, 'join-write', 'Writing a join query', 'List both tables, give the joining condition, then add filters, grouping and sorting in the usual order.',
       ['SELECT ... FROM A, B WHERE A.k = B.k AND ...', 'SELECT ... FROM A JOIN B ON A.k = B.k WHERE ...'], 'Putting the extra condition before the joining condition is fine, but forgetting the joining condition is not.', 'Tables, handshake, filter.')

# ---------------- Chapter 113: Python with MySQL ----------------
C = 113
HEAD = 'import mysql.connector as sq\ncon = sq.connect(host="localhost", user="root", passwd="1234", database="office")\ncur = con.cursor()\n'
PRE = 'SETUP = """' + EMP_SQL + '"""\n'
SWAP = [('import mysql.connector as sq', 'import sqlite3 as sq'), ('con = sq.connect(host="localhost", user="root", passwd="1234", database="office")', 'con = sq.connect(":memory:")\ncon.executescript(SETUP)'), ('%s', '?')]
TXT = 'The database <b>office</b> has this table. What does the program print?' + show_db('emp', E)

out('CS13-fetch', C, 'fetchone() and fetchall()', 'fetch', 2, HEAD + 'cur.execute("SELECT name, salary FROM EMP WHERE dno = $d ORDER BY eno")\na = cur.fetchone()\nb = cur.fetchall()\nprint(a)\nprint(len(b))\ncon.close()',
    [dict(d=10), dict(d=20)], pre=PRE, swap=SWAP, text=TXT,
    traps=[('fetchall starts again from the first row', 'b = cur.fetchall()', 'cur.execute("SELECT name, salary FROM EMP WHERE dno = $d ORDER BY eno")\nb = cur.fetchall()'), ('fetchone returns a list', 'print(a)', 'print(list(a))'), ('fetchone returns one value, not a row', 'print(a)', 'print(a[0])')],
    hints=['fetchone() returns the NEXT row as a tuple. fetchall() returns all the rows that are LEFT, as a list of tuples.'],
    sol='fetchone() gives the first row as a tuple. fetchall() then gives only the remaining rows. Output:<pre class="code">$out</pre>')

out('CS13-fetchmany', C, 'fetchone() and fetchall()', 'fetch', 3, HEAD + 'cur.execute("SELECT name FROM EMP ORDER BY eno")\nx = cur.fetchmany($n)\ny = cur.fetchone()\nz = cur.fetchall()\nprint(len(x), y[0], len(z))\ncon.close()',
    [dict(n=2), dict(n=3), dict(n=4), dict(n=1)], pre=PRE, swap=SWAP, text=TXT,
    traps=[('Each fetch starts again from the first row', 'y = cur.fetchone()', 'cur.execute("SELECT name FROM EMP ORDER BY eno")\ny = cur.fetchone()'), ('fetchall returns every row of the query', 'z = cur.fetchall()', 'cur.execute("SELECT name FROM EMP ORDER BY eno")\nz = cur.fetchall()')],
    hints=['The cursor moves forward. Each fetch continues from where the previous one stopped.'],
    sol='fetchmany($n) takes $n rows, fetchone() takes the next one, and fetchall() takes whatever is left. Output: <b>$out</b>.')

out('CS13-loop', C, 'Using the rows', 'rows', 2, HEAD + 'cur.execute("SELECT name, salary FROM EMP WHERE salary > $s")\ntotal = 0\nn = 0\nfor row in cur.fetchall():\n    total += row[1]\n    n += 1\nprint(n, total)\ncon.close()',
    [dict(s=40000), dict(s=50000), dict(s=30000), dict(s=38000)], pre=PRE, swap=SWAP, text=TXT,
    traps=[('> treated as >=', 'salary > $s', 'salary >= $s'), ('Comparison direction reversed', 'salary > $s', 'salary < $s')],
    hints=['Each row is a tuple in the order of the SELECT list: row[0] is the name, row[1] the salary.'],
    sol='The loop visits each fetched row. row[1] is the salary, which is added up. Output: <b>$out</b>.')

out('CS13-param', C, 'Queries with values', 'params', 3, HEAD + 'd = $d\ncur.execute("SELECT name FROM EMP WHERE dno = %s ORDER BY name DESC", (d,))\nrows = cur.fetchall()\nprint(len(rows), rows[0][0])\nq = "SELECT MAX(salary) FROM EMP WHERE dno = {}".format(d)\ncur.execute(q)\nprint(cur.fetchone()[0])\ncon.close()',
    [dict(d=10), dict(d=20), dict(d=30)], pre=PRE, swap=SWAP, text=TXT,
    traps=[('Ascending and descending confused', 'ORDER BY name DESC', 'ORDER BY name'), ('Aggregate functions confused', 'MAX(salary)', 'MIN(salary)')],
    hints=['%s is a placeholder that takes its value from the tuple (d,). format() puts the value into the {}.'],
    sol='Both queries use the value of d: once through the %s placeholder with a tuple, once through format(). Output:<pre class="code">$out</pre>')

out('CS13-commit', C, 'Changing data', 'commit', 3, HEAD + 'cur.execute("UPDATE EMP SET salary = salary + $n WHERE dno = $d")\ncon.commit()\nprint(cur.rowcount)\ncur.execute("SELECT SUM(salary) FROM EMP WHERE dno = $d")\nprint(cur.fetchone()[0])\ncon.close()',
    [dict(n=1000, d=10), dict(n=2000, d=20), dict(n=500, d=30)], pre=PRE, swap=SWAP, text=TXT,
    traps=[('UPDATE without WHERE changes every row', 'salary + $n WHERE dno = $d")', 'salary + $n")'), ('Change not applied', 'salary + $n', 'salary + 0')],
    hints=['cur.rowcount is the number of rows the UPDATE changed.'],
    sol='rowcount gives the number of rows changed. After commit() the new salaries are saved, and the SUM shows them. Output:<pre class="code">$out</pre>')

mcq('CS13-steps', C, 'Connecting to MySQL', 'connect', 2, [
    pick('What is the correct order of steps to read data from MySQL in Python?', 'import the module, connect, create a cursor, execute the query, fetch the rows, close', ['connect, import the module, execute the query, create a cursor, fetch, close', 'import the module, create a cursor, connect, fetch the rows, execute, close', 'import the module, connect, execute the query, create a cursor, close, fetch'], 'import mysql.connector, connect(), cursor(), execute(), fetch...(), close().', 'Order of connectivity steps'),
    pick('Which arguments does <code>mysql.connector.connect()</code> need?', 'host, user, passwd and database', ['table, column, row and value', 'file name and mode', 'query and cursor'], 'connect(host="localhost", user="root", passwd="...", database="school")', 'Arguments of connect()'),
    pick('Which statement must come first in a Python program that uses MySQL?', '<code>import mysql.connector</code>', ['<code>import sql</code>', '<code>import pickle</code>', '<code>import csv</code>'], 'The mysql.connector module provides connect().', 'Module for MySQL'),
    pick('What does <code>con.is_connected()</code> return when the connection has been made?', '<code>True</code>', ['The name of the database', 'The number of tables', '<code>None</code>'], 'is_connected() returns True if the connection is open.', 'Connection functions')],
    hints=['import, connect, cursor, execute, fetch or commit, close.'])

mcq('CS13-functions', C, 'Cursor functions', 'cursor', 2, [
    pick('Which method saves the changes made by INSERT, UPDATE or DELETE permanently?', '<code>con.commit()</code>', ['<code>cur.save()</code>', '<code>con.close()</code>', '<code>cur.execute()</code>'], 'Without commit(), the changes are not saved in the database.', 'commit() forgotten or misnamed'),
    pick('What does <code>cur.fetchone()</code> return when no rows are left?', '<code>None</code>', ['An empty tuple', '0', 'An error'], 'fetchone() returns None at the end. fetchall() returns an empty list.', 'Return value of fetch functions'),
    pick('What does <code>cur.fetchall()</code> return?', 'A list of tuples, one tuple per row', ['One tuple with all the values', 'A dictionary', 'A string'], 'Each row is a tuple and all rows together form a list.', 'Return value of fetch functions'),
    pick('A program runs an INSERT with <code>cur.execute()</code> and closes the connection without <code>commit()</code>. What happens?', 'The new row is not saved in the table', ['The row is saved twice', 'The table is deleted', 'Python gives a syntax error'], 'Changes are made permanent only by con.commit().', 'commit() forgotten or misnamed'),
    pick('What does <code>cur.rowcount</code> give after an UPDATE?', 'The number of rows changed', ['The number of columns', 'The total number of rows in the table', 'The last row changed'], 'rowcount is the number of rows affected by the last statement.', 'Meaning of rowcount')],
    hints=['execute runs SQL. fetch reads rows. commit saves changes.'])

_MY = HEAD.rstrip('\n')
typed('CS13-fill', C, 'Cursor functions', 'cursor', 3, [
    dict(text='Type the missing method name.', code='import mysql.connector as sq\ncon = sq.connect(host="localhost", user="root", passwd="1234", database="office")\ncur = con.____()\ncur.execute("SELECT * FROM EMP")', answer='cursor', alts=['cursor()'], traps=[('connect', 'cursor and connect confused'), ('execute', 'cursor and execute confused')], sol='<code>con.cursor()</code> creates the cursor object that runs queries.', note='Type only the method name.', err='Function name recall'),
    dict(text='Type the missing method name that runs the query.', code=_MY + '\ncur.____("SELECT * FROM EMP")\nprint(cur.fetchall())', answer='execute', alts=['execute()'], traps=[('run', 'Function name recall'), ('query', 'Function name recall'), ('fetchall', 'execute and fetch confused')], sol='<code>cur.execute(sql)</code> sends the SQL statement to MySQL.', note='Type only the method name.', err='Function name recall'),
    dict(text='Type the missing method name so that the new row is saved.', code=_MY + '\ncur.execute("INSERT INTO DEPT VALUES (50, \'Admin\', \'Salem\')")\ncon.____()\ncon.close()', answer='commit', alts=['commit()'], traps=[('save', 'commit() forgotten or misnamed'), ('close', 'commit() forgotten or misnamed')], sol='<code>con.commit()</code> makes the change permanent.', note='Type only the method name.', err='Function name recall'),
    dict(text='Type the missing method name that gets ALL the rows as a list.', code=_MY + '\ncur.execute("SELECT * FROM EMP")\nrows = cur.____()\nprint(len(rows))', answer='fetchall', alts=['fetchall()'], traps=[('fetchone', 'fetchone and fetchall confused'), ('fetch', 'Function name recall'), ('readlines', 'File and database functions confused')], sol='<code>cur.fetchall()</code> returns every remaining row as a list of tuples.', note='Type only the method name.', err='Function name recall'),
    dict(text='Type the missing function name that opens the connection.', code='import mysql.connector as sq\ncon = sq.____(host="localhost", user="root", passwd="1234", database="office")', answer='connect', alts=['connect()'], traps=[('open', 'File and database functions confused'), ('cursor', 'cursor and connect confused'), ('connection', 'Function name recall')], sol='<code>mysql.connector.connect(...)</code> opens the connection.', note='Type only the function name.', err='Function name recall')],
    ci=False, hints=['connect, cursor, execute, fetchone / fetchall / fetchmany, commit, close.'])

mcq('CS13-query-format', C, 'Queries with values', 'params', 3, [
    pick('<code>r = 5</code>. Which line builds the query <code>SELECT * FROM EMP WHERE eno = 5</code> correctly?', '<code>q = "SELECT * FROM EMP WHERE eno = {}".format(r)</code>', ['<code>q = "SELECT * FROM EMP WHERE eno = r"</code>', '<code>q = "SELECT * FROM EMP WHERE eno = " + r</code>', '<code>q = "SELECT * FROM EMP WHERE eno = {}" + format(r)</code>'], 'format() replaces {} with the value of r. Writing r inside the quotes sends the letter r, and + cannot join a string and an integer.', 'Putting a Python value into a query', ok_py='r = 5\nq = "SELECT * FROM EMP WHERE eno = {}".format(r)\nprint(q)', bad_py=('r = 5\nq = "SELECT * FROM EMP WHERE eno = " + r', 'TypeError')),
    pick('<code>n = "Asha"</code>. Which call finds the row for that name safely?', '<code>cur.execute("SELECT * FROM EMP WHERE name = %s", (n,))</code>', ['<code>cur.execute("SELECT * FROM EMP WHERE name = n")</code>', '<code>cur.execute("SELECT * FROM EMP WHERE name = %s", n)</code>', '<code>cur.execute("SELECT * FROM EMP WHERE name = %s")</code>'], '%s is a placeholder; the values are passed as a tuple, so one value is written (n,).', 'Putting a Python value into a query'),
    pick('In <code>cur.execute("INSERT INTO DEPT VALUES (%s, %s, %s)", (50, "Admin", "Salem"))</code>, what does each %s stand for?', 'A placeholder that is filled, in order, from the tuple of values', ['A string that is inserted as the text %s', 'A column name of the table', 'A comment that MySQL ignores'], 'Each %s takes the next value from the tuple. MySQL adds the quotes for text values itself.', 'Putting a Python value into a query')],
    hints=['Two ways: "...{}".format(value) or "...%s" with a tuple of values.'])

review(C, 'connect', 'Connecting Python to MySQL', 'Import mysql.connector, open a connection with connect(), make a cursor, run SQL with execute(), read rows or commit changes, then close.',
       ['import mysql.connector as sq', 'con = sq.connect(host="localhost", user="root",\n                 passwd="1234", database="school")', 'cur = con.cursor()', 'cur.execute("SELECT * FROM EMP")', 'con.close()'], 'Creating the cursor before the connection.', 'I Connect, Cursor Executes, Fetch or Commit, Close: "I Can Call Every Friend, Come Closer".')
review(C, 'cursor', 'Cursor and connection functions', 'The connection object has cursor(), commit() and close(). The cursor object has execute(), fetchone(), fetchall(), fetchmany(n) and rowcount.',
       ['con.cursor()   con.commit()   con.close()', 'cur.execute(sql)', 'cur.fetchone()  cur.fetchall()  cur.fetchmany(n)', 'cur.rowcount'], 'Calling commit() on the cursor, or forgetting it after INSERT, UPDATE or DELETE.', 'The connection commits, the cursor fetches.')
review(C, 'fetch', 'fetchone(), fetchmany(), fetchall()', 'fetchone() returns the next row as a tuple, or None. fetchmany(n) returns the next n rows. fetchall() returns all remaining rows as a list of tuples. Each fetch continues from where the last one stopped.',
       ["cur.fetchone()   -> ('Asha', 52000)", "cur.fetchall()   -> [('Bala', 38000), ...]"], 'Expecting fetchall() to return the rows already fetched.', 'The cursor is a bookmark in the result: it only moves forward.')
review(C, 'rows', 'Using the fetched rows', 'Each row is a tuple in the order of the SELECT list. Use row[0], row[1] and so on, usually inside a for loop.',
       ['for row in cur.fetchall():\n    print(row[0], row[1])'], 'Using the column name as the index, such as row["name"].', 'Row = tuple. Index it like any tuple.')
review(C, 'params', 'Putting Python values into a query', 'Use format() with {} or the %s placeholder with a tuple of values.',
       ['q = "SELECT * FROM EMP WHERE eno = {}".format(r)', 'cur.execute("SELECT * FROM EMP WHERE eno = %s", (r,))'], 'Writing the variable name inside the quotes, which sends the name and not its value.', 'Inside quotes, Python sees letters, not variables.')
review(C, 'commit', 'Changing data from Python', 'INSERT, UPDATE and DELETE run through execute(). They become permanent only after con.commit(). cur.rowcount tells how many rows were affected.',
       ['cur.execute("UPDATE EMP SET salary = salary + 1000 WHERE dno = 10")', 'con.commit()', 'print(cur.rowcount)'], 'Forgetting commit(), so the change disappears when the program ends.', 'No commit, no change. Like forgetting to press Save.')
