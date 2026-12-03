---
# Learner-facing lesson. Content licence CC BY-SA 4.0; code licence MIT.
id: "M02-L06"
title: "SQL basics with SQLite"
module: "M02"
objectives:
  - "You will be able to create an in-memory SQLite database with Python's sqlite3 module, create a table and insert rows safely with ? placeholders and executemany."
  - "You will be able to write SELECT queries with WHERE, ORDER BY, LIMIT, GROUP BY and aggregate functions (COUNT, SUM, AVG), and fetch the results into Python."
  - "You will be able to join two tables in SQL and load a query result into a pandas DataFrame with pd.read_sql_query, checking that it matches the equivalent pandas code."
duration_minutes: 85
difficulty: intermediate
prerequisites: ["M02-L05"]
outcomes: ["OUT-M02-05"]
context_example: {region: india, description: "A small railway database with two tables: stations (code, name, state) and train_runs (train number, origin code, destination code, date, delay in minutes); questions such as 'average delay per origin state'."}
resources: ["RES-PYDOCS-SQLITE3", "RES-SQLITE-SELECT", "RES-PANDAS-COMPARISON-SQL"]
notebook: notebook.ipynb
gpu: none
license_content: CC-BY-SA-4.0
license_code: MIT
---

# SQL basics with SQLite

[Open the notebook in Google Colab](https://colab.research.google.com/github/Nytish/AI-Knowledge-hub/blob/main/content/m02-numpy-and-pandas/m02-l06-sql-basics-with-sqlite/notebook.ipynb) -- free; a Google account is needed to run it in Colab. You can also [download the notebook](notebook.ipynb) and run it locally with Jupyter.

*Time: about 85 minutes (less if you only read). Prerequisites: M02-L05 (merging and joining), which builds on M02-L04 (filtering and grouping). You also use `try`/`except` from M01-L07.*

## How to follow this lesson
Choose the way that suits you. You do not need an account for the first one.

1. **Read only.** You can learn everything by reading this page. No account and no installation are needed. Every code example shows the output it really produces. The self-check quiz is near the end of this page (and also at the end of [the notebook](notebook.ipynb)).
2. **Run the exercises in your browser (not available for this lesson).** The in-browser Python runner is available for lessons that use only standard Python. `sqlite3` is part of the standard library, but this lesson also needs libraries (NumPy and pandas), so use option 3 (Colab or local Jupyter).
3. **Run the full notebook (optional).** Open it in Google Colab (needs a free Google account; NumPy and pandas are already installed there), or download it and run it in Jupyter on your own computer (needs Python, NumPy and pandas: `pip install numpy pandas`). You do not install any database software: `sqlite3` comes with Python. It runs on any CPU in a few seconds and downloads nothing.

Reading works on a phone. Typing the exercises is easier on a laptop or desktop computer.

## Learning goals
By the end of this lesson:
1. You will be able to create an in-memory SQLite database with Python's sqlite3 module, create a table and insert rows safely with ? placeholders and executemany.
2. You will be able to write SELECT queries with WHERE, ORDER BY, LIMIT, GROUP BY and aggregate functions (COUNT, SUM, AVG), and fetch the results into Python.
3. You will be able to join two tables in SQL and load a query result into a pandas DataFrame with pd.read_sql_query, checking that it matches the equivalent pandas code.

## Why it matters
A railway operator keeps two tables. `stations` lists every station: its code, name and state. `train_runs` has one row per train run: the train number, the origin and destination station codes, the date and the delay in minutes. A planner asks: *which origin states have the largest average delay?* In M02-L05 you would load both tables into pandas, merge and group. In SQL, the language of databases, the same question is one sentence that the database answers for you. (In this lesson, station codes such as `S01`, the names and all numbers are invented; the states are only labels.)

A **database** is a program that stores tables and answers questions about them. **SQL** (Structured Query Language, often said "sequel" or "S-Q-L") is the language you ask in. A lot of real data lives in databases: shop orders, hospital records, sensor readings, app logs. For example, a weather service may store millions of readings; you ask the database for one station and one month, and only those rows travel to Python. Being able to filter and summarise *where the data lives* saves time and memory, and it is a common skill in data jobs.

**SQLite** is a small database that runs inside your own program: no server, no account, no installation. Python's standard library includes the `sqlite3` module to use it.

## Intuition first
Think of a database as a cabinet of tables, each with fixed column names and types. You do not tell the database *how* to find the answer (no loops). You describe *what* you want, and it works out the steps:

```sql
SELECT    columns you want
FROM      which table
WHERE     which rows (a condition)
GROUP BY  how to split into groups
HAVING    which groups to keep
ORDER BY  how to sort the result
LIMIT     how many rows at most
```

You write the clauses in this order. Only `SELECT` and `FROM` are always needed. Each clause has a pandas cousin from M02-L04 and M02-L05:

| SQL | pandas |
|---|---|
| `SELECT a, b FROM t` | `t[["a", "b"]]` |
| `WHERE x > 5` | `t[t["x"] > 5]` (a mask) |
| `GROUP BY g` with `COUNT(*)`, `SUM(x)`, `AVG(x)` | `t.groupby("g").agg(...)` with `size`, `sum`, `mean` |
| `HAVING COUNT(*) >= 20` | filter the result after aggregating |
| `ORDER BY x DESC` | `sort_values("x", ascending=False)` |
| `LIMIT 5` | `.head(5)` |
| `JOIN s ON t.code = s.code` | `pd.merge(t, s, on="code")` (inner) |

The railway database has two tables, linked by the station code:

![Two tables. train_runs (400 rows): train_no INTEGER, origin TEXT, destination TEXT, run_date TEXT, delay_min INTEGER. stations (12 rows): code TEXT, name TEXT, state TEXT. An arrow from origin to code is labelled JOIN ON origin = code; a dashed arrow goes from destination to code.](railway-schema.svg)

**Text description of the diagram.** On the left is the table `train_runs` with 400 rows and five columns: `train_no` (integer), `origin` (text), `destination` (text), `run_date` (text) and `delay_min` (integer). On the right is the table `stations` with 12 rows and three columns: `code`, `name` and `state` (all text). An arrow goes from `origin` to `code`, labelled "JOIN ON origin = code". A dashed arrow also goes from `destination` to `code`. Each run starts at one station, and that station's row says which state it is in. To answer "average delay per origin state", you follow the solid arrow.

## Worked example
The notebook contains the same steps. Run each cell there, or read along here. The output under each block is what Python really printed (Python 3.13, SQLite 3.53.1, pandas 3.1.1; with another version, memory addresses and some error wording can look different).

### Step 0 -- the data
The first code cell builds the invented railway database `rail` (tables `stations` and `train_runs`, written from the DataFrames `stations_df` and `runs_df` with the pandas shortcut `to_sql`) and two Python lists for a small library: `book_rows` (15 invented books) and `loan_rows` (200 loans). In the worked example you put the library into a database yourself; in the exercises you use the railway.

```text
pandas 3.1.1 | SQLite 3.53.1
railway: 12 stations, 400 train runs | library: 15 books, 200 loans
```

### Step 1 -- create a database, a table, and rows
- `sqlite3.connect(":memory:")` opens a **connection** to a brand-new, empty database that lives only in memory.
- `CREATE TABLE` describes a table: its name, and each column with a type (`INTEGER` for whole numbers, `REAL` for decimals, `TEXT`).
- `INSERT INTO ... VALUES (?, ?, ?)` adds a row. Each `?` is a **placeholder**: `sqlite3` fills it with a value that you pass separately. `executemany` repeats the insert once for every tuple in a list.
- `commit()` makes the changes final inside the database.

SQL keywords are written in capitals only to make them easy to see; SQLite also accepts lower case. A long SQL text can be written between triple quotes `"""` over several lines.

```python
library = sqlite3.connect(":memory:")      # a new, empty database in memory
library.execute("""
CREATE TABLE books (
    id INTEGER,
    title TEXT,
    genre TEXT
)
""")
library.execute("CREATE TABLE loans (book_id INTEGER, member_type TEXT, days INTEGER)")
library.executemany("INSERT INTO books VALUES (?, ?, ?)", book_rows)
library.executemany("INSERT INTO loans VALUES (?, ?, ?)", loan_rows)
library.commit()
print(library.execute("SELECT COUNT(*) FROM books").fetchone())
print(library.execute("SELECT COUNT(*) FROM loans").fetchone())
```

```text
(15,)
(200,)
```

`SELECT COUNT(*) FROM books` counts the rows; `fetchone()` returns one row as a tuple, here with one value.

### Step 2 -- SELECT, and fetching the rows
`SELECT columns FROM table` asks for data. `execute` returns a **cursor**: a pointer to the answer, not the rows themselves. `fetchall()` gets all rows as a list of tuples; `fetchone()` gets the next row. `LIMIT 3` keeps at most 3 rows. `PRAGMA table_info(books)` is a SQLite command that describes the columns; the second value of each of its rows is the column name.

```python
cursor = library.execute("SELECT id, title FROM books LIMIT 3")
print(cursor)              # only a cursor: the rows are not fetched yet
print(cursor.fetchall())
print([row[1] for row in library.execute("PRAGMA table_info(books)")])
```

```text
<sqlite3.Cursor object at 0x7fc8183632c0>
[(1, 'The Quiet River'), (2, 'Stars Over the Desert'), (3, 'A Short History of Bridges')]
['id', 'title', 'genre']
```

### Step 3 -- WHERE, ORDER BY and LIMIT, with a placeholder
- `WHERE condition` keeps the rows where the condition is true, like a mask in pandas. Text values in SQL go in single quotes, but here the value comes through a placeholder.
- `ORDER BY column DESC` sorts from largest to smallest (`ASC`, the default, sorts from smallest to largest). More columns after a comma break ties. **Without `ORDER BY`, the order of the rows is not guaranteed**, even if it looks stable.
- The values for the `?` are passed as a tuple: `("senior",)`. The comma makes it a tuple with one value; `("senior")` would just be text.

```python
query = """
SELECT book_id, member_type, days
FROM loans
WHERE member_type = ?
ORDER BY days DESC, book_id
LIMIT 4
"""
print(library.execute(query, ("senior",)).fetchall())
```

```text
[(4, 'senior', 28), (11, 'senior', 28), (2, 'senior', 27), (6, 'senior', 27)]
```

Two loans have 28 days and two have 27; the second `ORDER BY` column, `book_id`, decides their order.

### Step 4 -- GROUP BY with COUNT, SUM and AVG
`GROUP BY` is SQL's split-apply-combine (M02-L04). `COUNT(*)` counts the rows of each group, `SUM(x)` adds a column, `AVG(x)` averages it, and `ROUND(x, 1)` rounds to 1 decimal. `AS` gives a result column a name, which you can use in `ORDER BY`. Two groups can have the same rounded average, so a second `ORDER BY` column fixes their order.

```python
query = """
SELECT member_type, COUNT(*) AS n_loans, SUM(days) AS total_days, ROUND(AVG(days), 1) AS avg_days
FROM loans
GROUP BY member_type
ORDER BY avg_days DESC, member_type
"""
for row in library.execute(query).fetchall():
    print(row)
```

```text
('senior', 67, 989, 14.8)
('adult', 73, 1075, 14.7)
('student', 60, 879, 14.7)
```

### Step 5 -- conditions on groups go in HAVING
`WHERE` filters **rows before** grouping. `HAVING` filters **groups after** the aggregates are computed. This is the "filter before or after" choice from M02-L04. Here: the books that were borrowed at least 16 times. Putting the aggregate into `WHERE` is an error.

```python
query = """
SELECT book_id, COUNT(*) AS n_loans
FROM loans
GROUP BY book_id
HAVING COUNT(*) >= 16
ORDER BY n_loans DESC, book_id
"""
print(library.execute(query).fetchall())

try:
    library.execute("SELECT book_id, COUNT(*) FROM loans WHERE COUNT(*) >= 16 GROUP BY book_id")
except sqlite3.OperationalError as error:
    print("OperationalError:", error)
```

```text
[(12, 18), (14, 18), (11, 16)]
OperationalError: misuse of aggregate: COUNT()
```

*Misuse of aggregate* means: `COUNT()` cannot be used in `WHERE`, because `WHERE` looks at one row at a time.

One difference from Python to remember: in SQLite, an integer divided by an integer stays an integer (`7 / 2` is `3`). Write one number as a decimal to get a decimal. `AVG` always gives a decimal.

```python
print(library.execute("SELECT 7 / 2, 7 / 2.0, AVG(days) FROM loans").fetchone())
```

```text
(3, 3.5, 14.715)
```

### Step 6 -- JOIN two tables, and load the answer into pandas
`JOIN other_table ON condition` matches rows like `pd.merge` (M02-L05). A plain `JOIN` is an **inner** join: rows without a partner are dropped. `LEFT JOIN` keeps every row of the first table instead. `loans AS l` gives the table a short alias, so `l.days` means "the `days` column of `loans`". Aliases matter when both tables have a column with the same name.

`pd.read_sql_query(sql, connection)` runs a query and returns a **DataFrame**. Its column names come from the `SELECT`, including the `AS` names.

```python
query = """
SELECT b.genre, COUNT(*) AS n_loans, ROUND(AVG(l.days), 1) AS avg_days
FROM loans AS l
JOIN books AS b ON l.book_id = b.id
GROUP BY b.genre
ORDER BY avg_days DESC
"""
genre_sql = pd.read_sql_query(query, library)
print(genre_sql)
```

```text
     genre  n_loans  avg_days
0  science       44      16.8
1  history       41      14.8
2   poetry       40      14.0
3  fiction       75      13.9
```

Which genre is borrowed longest? Read the first row: science, 16.8 days on average. Now check the SQL against the same question asked in pandas: merge, group, aggregate, sort.

```python
books_df = pd.DataFrame(book_rows, columns=["id", "title", "genre"])
loans_df = pd.DataFrame(loan_rows, columns=["book_id", "member_type", "days"])
genre_pd = (
    pd.merge(loans_df, books_df, left_on="book_id", right_on="id")
    .groupby("genre", as_index=False)
    .agg(n_loans=("days", "size"), avg_days=("days", "mean"))
    .sort_values("avg_days", ascending=False, ignore_index=True)
)
print(genre_pd.round(1))
print("same genres in the same order:", genre_sql["genre"].tolist() == genre_pd["genre"].tolist())
print("same counts:", genre_sql["n_loans"].tolist() == genre_pd["n_loans"].tolist())
print("same averages (to 1 decimal):", np.allclose(genre_sql["avg_days"], genre_pd["avg_days"], atol=0.051))
```

```text
     genre  n_loans  avg_days
0  science       44      16.8
1  history       41      14.8
2   poetry       40      14.0
3  fiction       75      13.9
same genres in the same order: True
same counts: True
same averages (to 1 decimal): True
```

The averages are compared with a small tolerance (`atol=0.051`, from `np.allclose`) because SQLite and pandas may round a number that ends in exactly 5 differently. `read_sql_query` also takes placeholders, with `params=`:

```python
poetry = pd.read_sql_query("SELECT id, title FROM books WHERE genre = ? ORDER BY id", library, params=("poetry",))
print(poetry)
```

```text
   id                  title
0   8  Poems for the Morning
1  12           Small Verses
2  15      Rain on Tin Roofs
```

### Step 7 -- why placeholders, not f-strings
It is tempting to build SQL by pasting a value into a string with an f-string. That breaks as soon as the value contains a quote, and it allows **SQL injection**: a cleverly written value can change what your query does, for example delete a table. A placeholder passes the value separately, so it is always treated as a value, never as SQL.

```python
title = "The Fisher's Boat"
bad_sql = f"SELECT id FROM books WHERE title = '{title}'"
print(bad_sql)
try:
    library.execute(bad_sql)
except sqlite3.OperationalError as error:
    print("OperationalError:", error)

print(library.execute("SELECT id FROM books WHERE title = ?", (title,)).fetchall())
```

```text
SELECT id FROM books WHERE title = 'The Fisher's Boat'
OperationalError: near "s": syntax error
[(5,)]
```

The apostrophe in *Fisher's* ended the text early, so SQLite saw the leftover `s Boat'` and stopped with a syntax error. The placeholder version finds the book.

### Step 8 -- an in-memory database disappears
`":memory:"` is not saved anywhere. When the connection closes, the data is gone, and a new connection starts empty. (To keep a database, connect to a file name such as `"library.db"` instead.) `sqlite_master` is SQLite's own list of tables.

```python
temp = sqlite3.connect(":memory:")
temp.execute("CREATE TABLE notes (text TEXT)")
print(temp.execute("SELECT name FROM sqlite_master").fetchall())
temp.close()

temp = sqlite3.connect(":memory:")      # a NEW, empty database
print(temp.execute("SELECT name FROM sqlite_master").fetchall())
temp.close()
```

```text
[('notes',)]
[]
```

The notebook's last cell closes the connections of the lesson with `close()`.

## Exercises
Do these in the notebook (option 3): this lesson also needs pandas, so the exercises do not run in the in-browser runner. Each exercise has a starter cell and a check cell. Replace every `...` with your code, run the cell, then run the check cell below it.

If your answer is not right yet, the check cell shows an error message. This is normal. Read the **last line**: it starts with `AssertionError: Not yet. Hint:`. Change your answer, run your cell again, then run the check again. If you see `NameError`, Python does not know one of the names: run the setup cell (the first code cell) and your own cell first. If you see `OperationalError`, SQLite could not understand your SQL: read its message (for example *syntax error* or *no such column*) and fix the SQL text. When your answer is right, the check prints `Correct!`.

### Warm-up
**Create and fill the stations table.** The starter opens a fresh database `warm_db`. In it, create a table `stations` with three text columns, `code`, `name` and `state`, in that order. Then insert all 12 tuples of `station_rows` (from the setup cell) with **one** `executemany` call and `?` placeholders, and commit. The check counts the rows, reads the column names with `PRAGMA table_info`, compares the values, and checks that you committed. The starter cell always begins with a new, empty database, so you can run it as often as you like.

### Practice
**The five worst delays from one station.** Write `query_late`: a SQL string that returns the columns `train_no`, `run_date` and `delay_min` (in that order) of the **5** runs in `train_runs` with the **largest delay** from **one origin station**. The origin code must be a `?` placeholder; do not type `S06` into the SQL. Order by `delay_min` from largest to smallest, and break ties by `train_no` and then `run_date` (both smallest first). Then run the query on `rail` with `origin_code` and fetch all rows into `rows`.

The check tests the number of rows, the order of the delays and the exact rows (compared with pandas), and it runs your query again for a different station.

### Challenge
**Average delay per origin state.** Write **one** SQL query `query_states` that joins `train_runs` to `stations` on the **origin** code and returns, per origin state: `state`, the number of runs `n_runs`, and the average delay `avg_delay` rounded to 1 decimal. Keep only the states with **at least 50 runs**, and order by `avg_delay` from largest to smallest. Load the answer with `pd.read_sql_query` into a DataFrame `result`. The check compares your result with the same question computed from `runs_df` and `stations_df`.

Then look at the result and answer for yourself: which state has the largest average delay among the states you kept? Is there a state with an even larger average that the 50-run rule removed? Find out with pandas (merge and group, as in M02-L05) or with a second query without `HAVING`. Why might a planner want such a rule?

<details><summary>Discuss: why a 50-run rule?</summary>

To find a state that the rule removed, run a second query that is the same as yours but without the `HAVING` line (or group in pandas) and compare the two lists. Why plan with a rule like this? An average over only a few runs is unreliable: one very late train moves it a lot. A planner therefore compares only states with enough runs.

</details>

## Common mistakes

### Building SQL with f-strings or `+`
**What happens:** a value with an apostrophe, such as *The Fisher's Boat*, gives `OperationalError: near "s": syntax error`, and a value written by an attacker could change the query (SQL injection). **Why:** the value becomes part of the SQL text. **Fix:** write `?` in the SQL and pass the values separately: `conn.execute("... WHERE title = ?", (title,))`.

### Forgetting to fetch the rows
**What happens:** `print(conn.execute("SELECT ..."))` shows `<sqlite3.Cursor object at 0x...>` instead of data. **Why:** `execute` only runs the query and returns a cursor. **Fix:** call `.fetchall()` (all rows) or `.fetchone()` (one row), or use `pd.read_sql_query` to get a DataFrame.

### Using WHERE for a condition on an aggregate
**What happens:** `... WHERE AVG(delay_min) > 10 GROUP BY state` stops with `misuse of aggregate`. **Why:** `WHERE` works on single rows before grouping, when there is no average yet. **Fix:** move the condition to `HAVING`, after `GROUP BY`: `GROUP BY state HAVING AVG(delay_min) > 10`.

### Expecting rows in a fixed order without ORDER BY
**What happens:** "the first 5 rows" change after the data changes, or differ between computers, and a check that compares lists fails. **Why:** SQL returns rows in no guaranteed order. **Fix:** always add `ORDER BY` when the order matters, with extra columns to break ties (as in Step 3).

### Thinking an in-memory database is saved
**What happens:** after restarting the notebook or closing the connection, the tables are gone. **Why:** `":memory:"` lives only as long as its connection. **Fix:** that is fine for practice: rerun the setup cell. To keep data, connect to a file such as `sqlite3.connect("trains.db")` and remember to `commit()`.

## Self-check quiz

Try each question before you open the answer. The same questions are at the end of the notebook.

**Question 1.** A user types a station name into a form, and the program stores it in the variable `name`. Which line inserts it safely into the table `stations`?

- **A.** `conn.execute(f"INSERT INTO stations VALUES ('S13', '{name}', 'Kerala')")`
- **B.** `conn.execute("INSERT INTO stations VALUES ('S13', '" + name + "', 'Kerala')")`
- **C.** `conn.execute("INSERT INTO stations VALUES (?, ?, ?)", ("S13", name, "Kerala"))`
- **D.** `conn.execute("INSERT INTO stations VALUES ('S13', 'name', 'Kerala')")`

<details><summary>Show answer</summary>

**Answer:** C. `conn.execute("INSERT INTO stations VALUES (?, ?, ?)", ("S13", name, "Kerala"))`

With ? placeholders, sqlite3 passes the value separately from the SQL text, so quotes inside the name cannot break the query or change it (SQL injection). Options A and B paste the text into the SQL: a name such as Fisher's Point breaks them. Option D inserts the word name, not the value of the variable.

</details>

**Question 2.** What does this code print?

```python
import sqlite3
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE loans (genre TEXT, days INTEGER)")
conn.executemany("INSERT INTO loans VALUES (?, ?)",
                 [("poetry", 7), ("science", 14), ("poetry", 3), ("history", 21), ("poetry", 10)])
print(conn.execute("SELECT genre, COUNT(*) FROM loans GROUP BY genre ORDER BY genre").fetchall())
```

<details><summary>Show answer</summary>

**Answer:** `[('history', 1), ('poetry', 3), ('science', 1)]`

GROUP BY genre makes one group per genre; COUNT(*) counts the rows in each group (poetry has 3 loans). ORDER BY genre sorts the groups alphabetically. fetchall() returns a list of tuples, one per result row.

</details>

**Question 3.** You want the states whose average delay is above 10 minutes. Where does the condition `AVG(delay_min) > 10` go?

- **A.** In WHERE, before GROUP BY
- **B.** In HAVING, after GROUP BY
- **C.** In ORDER BY
- **D.** In SELECT, after the column names

<details><summary>Show answer</summary>

**Answer:** B. In HAVING, after GROUP BY

WHERE filters single rows before grouping, so it cannot use an aggregate: SQLite reports "misuse of aggregate". HAVING filters groups after the aggregates are computed. The pandas version is to aggregate first and then filter the result.

</details>

**Question 4.** Which pandas code gives the same result as `SELECT b.title, COUNT(*) FROM loans AS l JOIN books AS b ON l.book_id = b.id GROUP BY b.title`? (`loans_df` and `books_df` hold the two library tables.)

- **A.** `pd.concat([loans_df, books_df]).groupby("title").size()`
- **B.** `pd.merge(loans_df, books_df, left_on="book_id", right_on="id").groupby("title").size()`
- **C.** `loans_df.groupby("book_id").size()`
- **D.** `pd.merge(loans_df, books_df, left_on="book_id", right_on="id").groupby("genre").size()`

<details><summary>Show answer</summary>

**Answer:** B. `pd.merge(loans_df, books_df, left_on="book_id", right_on="id").groupby("title").size()`

JOIN ... ON l.book_id = b.id is an inner merge with left_on="book_id" and right_on="id"; GROUP BY b.title with COUNT(*) is groupby("title") with size(). concat stacks rows instead of matching them; grouping loans_df by book_id counts per book number and never brings in the titles; and grouping by genre gives one count per genre, not per title.

</details>

**Question 5.** What does `pd.read_sql_query("SELECT state, COUNT(*) AS n_runs FROM ... GROUP BY state", conn)` return?

- **A.** A list of tuples, like fetchall()
- **B.** A cursor; you still need to call fetchall()
- **C.** A DataFrame with the columns state and n_runs
- **D.** The SQL text, checked for errors

<details><summary>Show answer</summary>

**Answer:** C. A DataFrame with the columns state and n_runs

read_sql_query runs the query on the connection and returns a pandas DataFrame. Its column names come from the SELECT, including names given with AS. Without AS, the second column would be called COUNT(*).

</details>


## Go deeper
- [Python documentation: sqlite3 -- DB-API 2.0 interface for SQLite databases](https://docs.python.org/3/library/sqlite3.html) -- Python Software Foundation; free public documentation, no account needed; the page is licensed under the PSF License Version 2. Start with its *Tutorial* section, then read the *How-to guides* on using placeholders to bind values (the safe way from Step 7). The reference part is long; you do not need all of it.
- [SQLite documentation: SELECT](https://www.sqlite.org/lang_select.html) -- SQLite project; free, no account needed; SQLite states that its code and documentation are in the public domain. The complete description of `SELECT` in SQLite, including joins, `GROUP BY` and `HAVING`. It is a reference written for experienced readers and starts with syntax diagrams (railroad-style pictures); the text below the diagrams carries the same information, which also helps screen-reader users.
- [pandas documentation: Comparison with SQL](https://pandas.pydata.org/docs/getting_started/comparison/comparison_with_sql.html) -- pandas development team; free public documentation. The page states no licence itself; the pandas source repository is BSD-3-Clause, so we only link to it. Side-by-side SQL and pandas for `SELECT`, `WHERE`, `GROUP BY`, `JOIN` and more: a longer version of the table in *Intuition first*.
