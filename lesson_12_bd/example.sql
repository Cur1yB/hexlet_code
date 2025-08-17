CREATE TABLE authors (
    author_id INT PRIMARY KEY,
    author_name VARCHAR(50)
);

CREATE TABLE books (
    book_id INT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
    book_author_id INT,
    title VARCHAR(100) NULL
);

INSERT INTO authors (author_id, author_name) VALUES 
(1, 'А.С. Пушкин'),
(2, 'Л.Н. Толстой'),
(3, 'А.П. Чехов');

INSERT INTO books (book_id, book_author_id, title) VALUES 
(500, 1, 'Евгений Онегин'),
(501, 2, 'Анна Каренина'),
(502, 2, 'Война и мир');


INSERT INTO books(title)
SELECT md5(random()::text) FROM generate_series(1, 10000);

SELECT b.title AS books,(
    SELECT a.author_name AS author
    FROM authors AS a WHERE a.author_id = b.book_author_id) AS author
FROM books as b;
