SELECT AVG(ratings.rating) AS "Average ratings of 2012" FROM movies
JOIN ratings ON movies.id = ratings.movie_id
WHERE movies.year = 2012;