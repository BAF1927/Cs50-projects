SELECT DISTINCT people.name AS "People who starred in a movie from 2004" FROM movies
JOIN stars ON movies.id = stars.movie_id
JOIN people ON stars.person_id = people.id
WHERE movies.year = 2004
ORDER BY people.birth;