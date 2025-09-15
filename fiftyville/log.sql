-- Keep a log of any SQL queries you execute as you solve the mystery.
/*QUERY 1:
SELECT * FROM crime_scene_reports
WHERE year = 2021
AND day = 28
AND month = 7
AND street = "Humphrey Street";
I was expecting to find Data about the crime of the duck. I know now that the transcripts of the interviews
pointed at the bakery, so I am going to ckeck data about the interviews themselves to make sure I have all the details.
Time of theft 10:15
Locaton: Humphrey Street Bakery
*/
/*QUERY 2:
SELECT * FROM interviews
WHERE year = 2021
AND day = 28
AND month = 7
AND transcript LIKE "%bakery%";
I was expecting to find the people who were interviewed and get all the possible data to find the criminal before heading
to the bakery. Here I found about Ruth, Eugene and Raymond. They were the people interviewed.
Data Obtained by now:
Time of theft 10:15
Locaton: Humphrey Street Bakery
Ruth's data: 10 minutes after the theft, 10:25, thief got in the car and drove away.
Eugene's data: The thief is someone Eugene recognizes and used the atm at Legget Street earlier in the morning
Raymond's data: The thief left the bakery, used the phone (Making a callerfor less than a minute. The thief is taking the
earliest flight out of Fiftyville tomorrow, then the other person (The accomplice) bought the ticket.
*/
/*
Query 3:
Possible atm_transactions:
SELECT * FROM atm_transactions
WHERE year = 2021
AND day = 28
AND month = 7
AND atm_location = "Leggett Street"
AND transaction_type = "withdraw";
First I decided to check the atm_transactions with the data provided.
*/
/*
Query 4:
Possible Licenses:
SELECT * FROM bakery_security_logs
WHERE year = 2021
AND day = 28
AND month = 7
AND hour = 10
AND minute >= 15 AND minute <= 25
AND activity = "extit";
Then I did the same with the licenses.
*/
/*
Query 5:
POSSIBLE CANDIDATES:
SELECT * FROM phone_calls
WHERE year = 2021
AND day = 28
AND month = 7
AND duration < 60
ORDER BY duration;
Then I did the same with the calls, I know the caller is the thief due to the Raymond's data
so the accomplice should be revealed one I find the thief this is what I found.
*/
/*
Query 6:
The Flight:
SELECT flights.* FROM flights
JOIN airports ON flights.origin_airport_id = airports.id
WHERE flights.year = 2021
AND flights.day = 29
AND flights.month = 7
AND airports.city = "Fiftyville"
ORDER BY flights.hour, flights.minute;
Raymond said the criminal bought a ticket for the next day's earliest flight out of Fiftyville. This is the reason the
day of the flight is the 29. Secondly now that I know the flight he took, all I need to know is uncover which city is
the destination_airport_id 4. After that I will check the passengers lists on the flight with id 36. Then, I
will do a massive query to uncover who was the criminal mastermind who stole the duck.
*/
/*
Query 7:
The City the thief escaped to:
SELECT city FROM airports
WHERE airports.id = 4;
The thief escaped to New York City, of course a city to spend a lot of money and be very well hidden amongst the
citizens of a big city. I guess its time to see who the criminal is. I just need to make a query that tells me
the people who attended the flight and I'll discover who the criminal was.
*/
/*
Query 8:
The Passengers in the flight:
SELECT * FROM passengers
WHERE flight_id = 36;
It was a small plane, but now that I have all the data, it is time to reveal the criminal
*/
/*
Query 9:
The Criminal:
SELECT DISTINCT people.* FROM people
JOIN bakery_security_logs ON people.license_plate = bakery_security_logs.license_plate
JOIN phone_calls ON bakery_security_logs.year = phone_calls.year
JOIN passengers ON people.passport_number = passengers.passport_number
JOIN atm_transactions ON bakery_security_logs.year = atm_transactions.year
JOIN bank_accounts ON people.id = bank_accounts.person_id
WHERE people.license_plate IN (SELECT bakery_security_logs.license_plate FROM bakery_security_logs WHERE bakery_security_logs.year = 2021 AND bakery_security_logs.day = 28 AND bakery_security_logs.month = 7 AND bakery_security_logs.hour = 10 AND bakery_security_logs.minute >= 15 AND bakery_security_logs.minute <= 25)
AND people.phone_number IN (SELECT phone_calls.caller FROM phone_calls WHERE year = 2021 AND day = 28 AND month = 7 AND duration < 60)
AND people.passport_number IN (SELECT passengers.passport_number FROM passengers WHERE passengers.flight_id = 36)
AND people.id IN (SELECT bank_accounts.person_id FROM bank_accounts WHERE bank_accounts.account_number IN (SELECT atm_transactions.account_number FROM atm_transactions WHERE year = 2021 AND day = 28 AND month = 7 AND atm_location = "Leggett Street" AND transaction_type = "withdraw"));
So the criminal was Bruce. Of course, probably wanted vengance after someone stole his favorite rubber ducky. Who knows
where he lost it. Anyways its time to find out who was the asistant.
*/
/*
Query 10:
The Asistant:
SELECT people.* FROM people
JOIN phone_calls ON people.phone_number = phone_calls.receiver
WHERE phone_calls.year = 2021
AND phone_calls.day = 28
AND phone_calls.month = 7
AND phone_calls.duration < 60
AND phone_calls.caller = "(367) 555-5533";
So I reused the code of the phone calls, but in the end I found who the assistant was. It was non other than
Robin. Classic Robin, always helping Batman steal the mythical CS50 Duck. Anyways the city of Fiftyville is safe once
again thanks to one of many's Cs50 detective programers who outsmarted the darkest knight.
THE END
*/


