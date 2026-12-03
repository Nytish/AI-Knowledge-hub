---
lesson_id: M02-L06
title: SQL basics with SQLite
module: M02
brief_status: approved
outcomes: [OUT-M02-05]
objectives:
  - "You will be able to create an in-memory SQLite database with Python's sqlite3 module, create a table and insert rows safely with ? placeholders and executemany."
  - "You will be able to write SELECT queries with WHERE, ORDER BY, LIMIT, GROUP BY and aggregate functions (COUNT, SUM, AVG), and fetch the results into Python."
  - "You will be able to join two tables in SQL and load a query result into a pandas DataFrame with pd.read_sql_query, checking that it matches the equivalent pandas code."
prerequisites: [M02-L05]
recommended: []
duration_minutes: 85
difficulty: intermediate
context_examples:
  primary:
    region: india
    description: "A small railway database with two tables: stations (code, name, state) and train_runs (train number, origin code, destination code, date, delay in minutes); questions such as 'average delay per origin state'."
  alternatives:
    - region: global
      description: "A library loans database: books (id, title, genre) and loans (book id, member type, days borrowed); 'which genre is borrowed longest?'"
    - region: global
      description: "A weather-station database where readings are filtered by date and station before analysis, showing why databases filter before Python loads the data."
datasets:
  - name: "Synthetic railway database (12 stations, 400 train runs)"
    source: "Generated in the notebook: station codes and names invented (not real station codes), states as labels; runs generated with np.random.default_rng(31); inserted into sqlite3.connect(':memory:')"
    license_status: synthetic-original
  - name: "Synthetic library loans database (15 books, 200 loans)"
    source: "Written in the notebook (books by hand, invented titles) and generated with np.random.default_rng(9) (loans); in-memory SQLite"
    license_status: synthetic-original
resources_to_verify: [RES-PYDOCS-SQLITE3, RES-SQLITE-SELECT, RES-PANDAS-COMPARISON-SQL]
misconceptions:
  - "Building SQL by joining strings (f\"... WHERE state = '{state}'\"); this breaks on quotes and allows SQL injection. Use ? placeholders."
  - "Forgetting that cursor.execute only runs the query; the rows come from fetchall() or fetchone()."
  - "Using WHERE to filter on an aggregate (AVG(delay) > 10); conditions on groups go in HAVING."
  - "Expecting rows in a fixed order without ORDER BY; SQL returns rows in no guaranteed order."
  - "Thinking an in-memory database is saved somewhere; ':memory:' disappears when the connection closes."
exercise_plan:
  warm-up: "Create the stations table and insert the 12 given rows with executemany and ? placeholders. Check: SELECT COUNT(*) returns 12, and the column names from PRAGMA table_info equal ['code', 'name', 'state']. (Objective 1)"
  practice: "Write query_late = SQL returning the 5 train runs with the largest delay from a given origin code, passed as a ? parameter, ordered by delay descending then train number (so ties have a fixed order). Check: len(rows) == 5, the delays are in non-increasing order, and rows equal the reference rows computed with pandas on the same data. (Objective 2)"
  challenge: "Write one SQL query that joins train_runs to stations on the origin code and returns origin state, number of runs and average delay (rounded to 1 decimal) per state, keeping only states with at least 50 runs (HAVING), ordered by average delay descending. Load it with pd.read_sql_query. Check: list(result.columns) == ['state', 'n_runs', 'avg_delay'], (result['n_runs'] >= 50).all(), and the values match the pandas merge + groupby reference. (Objectives 2 and 3)"
quiz_focus:
  - "Which line inserts a user-supplied station name safely? (single-choice; placeholders versus f-string) -- objective 1"
  - "Predict the output of a COUNT(*) ... GROUP BY query on a 5-row table (predict-output, executed by the validator against an in-memory database) -- objective 2"
  - "WHERE or HAVING for 'states whose average delay is above 10'? (single-choice) -- objective 2"
  - "Which pandas code gives the same result as SELECT s.state, AVG(r.delay) FROM train_runs r JOIN stations s ON r.origin = s.code GROUP BY s.state? (single-choice; merge + groupby) -- objective 3"
  - "What does pd.read_sql_query return? (single-choice; DataFrame with column names from the SELECT) -- objective 3"
notebook:
  cpu_only: true
  extra_packages: [numpy, pandas]
  colab_primer: false
  estimated_runtime_seconds: 15
accessibility:
  - "The two-table schema diagram (stations and train_runs, linked by station code) has a full text description and is repeated as a printed list of columns."
  - "Query results are printed as text tables; no plots, so no information depends on colour."
  - "SQL keywords are written in capitals and each clause starts on a new line, which helps screen-reader and low-vision readers follow the structure."
  - "Readable on a phone; running the notebook is easier on a laptop. sqlite3 is in the standard library; the warm-up and practice could later run in the browser runner (D-053) if pandas is not needed."
approval:
  approved_by: "project-owner (delegated decision D-038, D-054)"
  approved_on: "2026-11-20"
---

# Brief: M02-L06 SQL basics with SQLite

## Summary
After this lesson a learner can create a small database, ask it questions in SQL, and move the answers into pandas. It closes M02 after merging (M02-L05) because SQL joins and GROUP BY are the database form of the same ideas, and many real data sources are databases.

## Learner profile and prerequisites
- Arrives knowing filtering, grouping, named aggregation and merging in pandas (M02-L04, M02-L05), and Python functions, files and exceptions (M01).
- Must not assume: any database software, a server, an account, or knowledge of SQL dialects. Everything runs in memory with the standard-library `sqlite3` module.
- Must not assume: database design (keys, normalisation) beyond "a code in one table points to a row in another".

## Learning objectives
1. Create tables and insert rows with placeholders. Evidence: warm-up; quiz q1.
2. Query with WHERE, ORDER BY, LIMIT, GROUP BY, aggregates and HAVING. Evidence: practice, challenge; quiz q2, q3.
3. Join in SQL and load results with `pd.read_sql_query`, checked against pandas. Evidence: challenge; quiz q4, q5.

## Context examples
- **Primary (India):** a railway database of stations and train runs (invented codes and values).
- **Alternative (global):** a library loans database (used in the worked GROUP BY example and one quiz question).
- **Alternative (global):** weather readings filtered in the database before loading, to motivate "filter where the data lives".

## Teaching sequence
1. **Hook (5 min):** the same question answered in pandas (M02-L05) and in one SQL sentence.
2. **Intuition (10 min):** a database is a set of tables; SQL describes *what* you want, not *how*; schema diagram with text description.
3. **Worked example (25 min):** `sqlite3.connect(':memory:')`, `CREATE TABLE`, `executemany` with `?`, `SELECT ... WHERE ... ORDER BY ... LIMIT`, `fetchall`, `GROUP BY` with `COUNT`, `AVG`, `HAVING`.
4. **Joins and pandas (15 min):** `JOIN ... ON`, `pd.read_sql_query(sql, conn, params=...)`, compare with merge + groupby; a short side-by-side table of SQL and pandas.
5. **Safety (5 min):** why placeholders, not f-strings (a name with an apostrophe breaks the query).
6. **Practice and quiz (25 min).**

## Common misconceptions
See the front matter. The "Common mistakes" section covers string-built SQL, forgetting to fetch, WHERE versus HAVING, missing ORDER BY, and in-memory lifetime.

## Exercise plan
- **Warm-up (obj. 1):** create and fill a table; check row count and columns.
- **Practice (obj. 2):** a parameterised top-5 query; check length, order and values against pandas.
- **Challenge (obj. 2, 3):** join + GROUP BY + HAVING into a DataFrame; check columns, filter and values against pandas.
Each check opens no files; the database is rebuilt in the setup cell so checks are reproducible.

## Quiz plan
Five questions as in `quiz_focus`: objective 1 (q1), objective 2 (q2, q3), objective 3 (q4, q5). q2 runs against an in-memory database in the validator. Answers in `<details>` blocks.

## Notebook plan
- Standard library `sqlite3` plus `numpy` and `pandas` (preinstalled in Colab); database is `':memory:'`, so nothing is written to disk and nothing is downloaded.
- Setup cell builds both databases from the generators in `datasets`; a helper `show(sql, params=())` prints results as a DataFrame.
- Cells: setup, worked example, joins and pandas, safety demo, three exercise pairs, quiz, summary; the connection is closed in the last cell. Runtime under 15 s.

## Resources and licences
| Resource | Access | Licence (expected, unverified) | Use |
|---|---|---|---|
| RES-PYDOCS-SQLITE3 -- Python docs: sqlite3 (proposed) | public documentation | PSF-2.0 expected | link |
| RES-SQLITE-SELECT -- SQLite docs: SELECT (proposed) | public documentation | public domain expected (sqlite.org copyright page to be checked) | link |
| RES-PANDAS-COMPARISON-SQL -- pandas: Comparison with SQL (proposed) | public documentation | BSD-3-Clause expected | link |

Datasets are synthetic and generated in the notebook. All resources need verification before approval.

## Accessibility and low-bandwidth
See the front matter. The SQLite SELECT page uses syntax diagrams; the lesson tells learners the grammar text below the diagrams carries the same information.

## Risks and open questions
1. The outcome OUT-M02-05 is an extension (not benchmark); scope kept to single-table queries and one join type (INNER), with LEFT JOIN mentioned. Confirm.
2. SQLite rounding and integer division differ slightly from pandas (e.g. AVG returns float, integer / integer truncates); checks round both sides and the lesson points this out.
3. Station codes are invented to avoid implying real railway data; confirm the realism level is acceptable.

## Owner approval
Pending.
