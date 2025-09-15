SELECT movies.title AS "Movies 2010", ratings.rating AS "Rating" FROM movies
JOIN ratings ON movies.id = ratings.movie_id
WHERE movies.year = 2010
ORDER BY ratings.rating DESC, movies.title ASC;