SELECT DISTINCT people.name AS "People Starring at movies with Kevin Bacon" FROM movies
JOIN stars ON movies.id = stars.movie_id
JOIN people ON stars.person_id = people.id
WHERE NOT people.name = "Kevin Bacon"
AND movies.id IN (SELECT movies.id FROM stars JOIN movies ON movies.id = stars.movie_id JOIN people ON stars.person_id = people.id WHERE people.name = "Kevin Bacon" AND people.birth == 1958);