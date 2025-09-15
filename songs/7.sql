SELECT AVG(songs.energy) AS "Average Energy Of Drake Songs" FROM songs
JOIN artists ON songs.artist_id = artists.id
WHERE artists.name = "Drake";