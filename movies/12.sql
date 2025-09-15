SELECT DISTINCT movies.title AS "Movies Starring Johnny Depp and Helena Bonham Carter" FROM movies
JOIN stars ON movies.id = stars.movie_id
JOIN people ON stars.person_id = people.id
WHERE movies.id IN (SELECT movies.id FROM stars JOIN movies ON movies.id = stars.movie_id JOIN people ON stars.person_id = people.id WHERE people.name = "Johnny Depp")
AND movies.id IN (SELECT movies.id FROM stars JOIN movies ON movies.id = stars.movie_id  JOIN people ON stars.person_id = people.id WHERE people.name = "Helena Bonham Carter");