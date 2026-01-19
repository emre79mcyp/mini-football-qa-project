-- Verify upcoming matches are loaded correctly
SELECT match_id, home_team, away_team, match_date
FROM matches
WHERE match_date > CURRENT_DATE;

-- Verify ticket availability
SELECT match_id, COUNT(*) AS available_tickets
FROM tickets
WHERE status = 'available'
GROUP BY match_id;
   