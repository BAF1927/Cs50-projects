SELECT COUNT(movies.id) AS "Movies with 10.0 rating" FROM movies
JOIN ratings ON movies.id = ratings.movie_id
WHERE ratings.rating == 10.0;