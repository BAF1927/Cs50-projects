SELECT songs.name AS "Post Malone Songs" FROM songs
JOIN artists ON songs.artist_id = artists.id
WHERE artists.name = "Post Malone";