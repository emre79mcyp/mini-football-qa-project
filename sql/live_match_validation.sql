-- Verify live score updates
SELECT match_id, home_score, away_score, last_updated
FROM live_match_stats
WHERE match_id = 1;

-- Verify event logs (goals, cards, substitutions)
SELECT match_id, event_type, player_id, event_time
FROM match_events
WHERE match_id = 1
ORDER BY event_time ASC;
