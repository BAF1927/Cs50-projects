SELECT DISTINCT people.name AS "People who directed a movie with a rating of at least 9.0" FROM movies
JOIN ratings ON movies.id = ratings.movie_id
JOIN directors ON movies.id = directors.movie_id
JOIN people ON directors.person_id = people.id
WHERE ratings.rating >= 9.0;