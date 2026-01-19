-- Verify final match stats are persisted
SELECT match_id, home_score, away_score, status
FROM matches
WHERE match_id = 1;

-- Verify top player stats are correct
SELECT player_id, match_id, goals, assists, minutes_played
FROM player_stats
WHERE match_id = 1;
