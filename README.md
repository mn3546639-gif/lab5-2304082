# Lab 5 - Part II: Library Website

Name: Mohamed Nader El-ashry  
Student ID: 2304082

## Requirements

- Python
- MySQL Server 8.0.31 or later (needed for INTERSECT and EXCEPT)
- MySQL Workbench

## How to run on Windows

1. Open MySQL Workbench and connect to MySQL. Run these files in order:
   - problem2_DDL.sql
   - problem2_DML.sql
   - problem2_Queries.sql

   DDL deletes and recreates the library database. Export your old data first
   if you need it. DML must run once after DDL. Do not run DDL each time you start
   the website. To check your version, run SELECT VERSION();

2. If registration does not exist, run website/database/schema.sql.
   Skip this if you already have it; this script resets registration accounts.

3. Open a terminal inside website and run:

```bat
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
copy .env.example .env
```

4. Edit .env. Enter your MySQL password and replace SECRET_KEY with a long random
   value. Keep DB_NAME=registration. The library pages connect to library separately.
   You can generate the secret using:

```bat
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))"
```

5. Start the app from the website terminal:

```bat
.\.venv\Scripts\python.exe app.py
```

6. Open http://127.0.0.1:5000/register and register using a new email.
   Then open http://127.0.0.1:5000/library and use the Lab 5 links.
   Keep the terminal running. Use Ctrl+C to stop it.

## New features

- F2.1 Above the average: scalar subqueries.
- F2.2 Never borrowed: NOT EXISTS for books and members.
- F2.3 Best of the category: correlated subqueries, including tied maximum prices.
- F2.4 Active members: derived table including zero-loan members, and EXISTS.
- F2.5 Reviews: LEFT JOIN, CASE, COALESCE and HAVING.
- F2.6 Countries and people: UNION, INTERSECT, EXCEPT and UNION ALL.
- Bonus: book_details view is created in DDL and used by F2.1 and F2.3.

Lab 4 pages and original book/author management pages are kept.
No review entry form is required by the lab; review data is inserted by DML.

## Files

- problem2_DDL.sql: Seven tables and book_details view.
- problem2_DML.sql: Original seed data plus 10 reviews.
- problem2_Queries.sql: Lab 5 queries labelled F2.1-F2.6.
- lab4_Queries.sql: Old Lab 4 queries for comparison.
- website/: Flask application, templates, requirements and .env.example.

## Test results to expect

- Above average: Reading and Writing, 1984, Palace of Desire, The Future City.
  Library average = 19.15.
- Never borrowed: book IDs 6, 8, 9, 10 and member ID 5.
  These match the Lab 4 Loans page.
- Most expensive per category: 1984 (25), The Future City (20),
  Reading and Writing (30).
- Average loans per member = 2.4. Mohamed Nader has 5 and Omar Nader has 3.
- All 10 books appear in Reviews, including books with no reviews (rating 0).
  Palace Walk is Excellent (4.5), Palace of Desire is Good (4),
  Sugar Street is Fair (2.5), and Utopia is Excellent (5).
  Overall review average = 3.9. Above it: Utopia, Palace Walk, Palace of Desire.
- Country union: Egypt, Ireland, UK, USA. Intersection: Egypt, UK.
  Author-only country: Ireland. People list has 5 authors and 5 members.

James Joyce is added from Ireland to demonstrate EXCEPT.
Some book titles are sample data. All required Lab 4 cases are preserved.
Keep the seed data for the discussion. Add the other group members' names and IDs
before submission; the Lab 5 sheet states groups of 3.
Do not upload .env, .venv, .sessions or __pycache__. Keep .env.example.
This project contains Part II only.
