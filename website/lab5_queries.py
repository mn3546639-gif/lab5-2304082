# SQL for Lab 5 pages.

ABOVE_AVERAGE = """
SELECT D.title, D.price,
       (SELECT AVG(price) FROM BOOK) AS library_average
FROM book_details AS D
WHERE D.price > (SELECT AVG(price) FROM BOOK)
ORDER BY D.price DESC, D.book_id
"""

NEVER_BOOKS = """
SELECT B.book_id, B.title
FROM BOOK AS B
WHERE NOT EXISTS (
    SELECT * FROM LOAN AS L WHERE L.book_id = B.book_id
)
ORDER BY B.book_id
"""

NEVER_MEMBERS = """
SELECT M.member_id, M.name, M.email
FROM MEMBER AS M
WHERE NOT EXISTS (
    SELECT * FROM LOAN AS L WHERE L.member_id = M.member_id
)
ORDER BY M.member_id
"""

CATEGORY_BEST = """
SELECT D.category, D.title, D.price
FROM book_details AS D
WHERE D.price = (
    SELECT MAX(B.price) FROM BOOK AS B
    WHERE B.category_id = D.category_id
)
ORDER BY D.category_id, D.book_id
"""

CATEGORY_ABOVE = """
SELECT D.category, D.title, D.price,
       (SELECT AVG(B.price) FROM BOOK AS B
        WHERE B.category_id = D.category_id) AS category_average
FROM book_details AS D
WHERE D.price > (
    SELECT AVG(B.price) FROM BOOK AS B
    WHERE B.category_id = D.category_id
)
ORDER BY D.category_id, D.price DESC, D.book_id
"""

LOAN_AVERAGE = """
SELECT AVG(T.loans) AS average_loans
FROM (
    SELECT M.member_id, COUNT(L.loan_id) AS loans
    FROM MEMBER AS M
    LEFT JOIN LOAN AS L ON M.member_id = L.member_id
    GROUP BY M.member_id
) AS T
"""

ACTIVE_MEMBERS = """
SELECT M.member_id, M.name, COUNT(L.loan_id) AS loans
FROM MEMBER AS M
LEFT JOIN LOAN AS L ON M.member_id = L.member_id
GROUP BY M.member_id, M.name
HAVING COUNT(L.loan_id) > (
    SELECT AVG(T.loans)
    FROM (
        SELECT M2.member_id, COUNT(L2.loan_id) AS loans
        FROM MEMBER AS M2
        LEFT JOIN LOAN AS L2 ON M2.member_id = L2.member_id
        GROUP BY M2.member_id
    ) AS T
)
ORDER BY loans DESC, M.member_id
"""

BORROWED_AUTHORS = """
SELECT A.author_id, A.name
FROM AUTHOR AS A
WHERE EXISTS (
    SELECT * FROM BOOK AS B
    JOIN LOAN AS L ON B.book_id = L.book_id
    WHERE B.author_id = A.author_id
)
ORDER BY A.author_id
"""

REVIEW_SUMMARY = """
SELECT B.book_id, B.title, COUNT(R.review_id) AS reviews,
       COALESCE(AVG(R.rating), 0) AS average_rating,
       CASE
           WHEN COUNT(R.review_id) = 0 THEN 'No review'
           WHEN AVG(R.rating) >= 4.5 THEN 'Excellent'
           WHEN AVG(R.rating) >= 3.5 THEN 'Good'
           ELSE 'Fair'
       END AS label
FROM BOOK AS B
LEFT JOIN REVIEW AS R ON B.book_id = R.book_id
GROUP BY B.book_id, B.title
ORDER BY B.book_id
"""

BEST_RATED = """
SELECT B.book_id, B.title, AVG(R.rating) AS average_rating
FROM BOOK AS B
JOIN REVIEW AS R ON B.book_id = R.book_id
GROUP BY B.book_id, B.title
HAVING AVG(R.rating) > (SELECT AVG(rating) FROM REVIEW)
ORDER BY average_rating DESC, B.book_id
"""

COUNTRIES_UNION = """
SELECT country FROM AUTHOR
UNION
SELECT country FROM PUBLISHER
ORDER BY country
"""

COUNTRIES_BOTH = """
SELECT country FROM AUTHOR
INTERSECT
SELECT country FROM PUBLISHER
ORDER BY country
"""

COUNTRIES_AUTHOR_ONLY = """
SELECT country FROM AUTHOR
EXCEPT
SELECT country FROM PUBLISHER
ORDER BY country
"""

PEOPLE = """
SELECT name, 'Author' AS type FROM AUTHOR
UNION ALL
SELECT name, 'Member' AS type FROM MEMBER
ORDER BY name, type
"""
