import sqlite3

# Connect to demo SQLite DB
conn = sqlite3.connect('football_db.db')
cursor = conn.cursor()

def run_query(query, description):
    print(f"\n--- {description} ---")
    cursor.execute(query)
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    print(f"Total rows: {len(rows)}")

# Pre-match validation
run_query("SELECT match_id, home_team, away_team, match_date FROM matches WHERE match_date > CURRENT_DATE;",
          "Upcoming Matches")
run_query("SELECT match_id, COUNT(*) AS available_tickets FROM tickets WHERE status='available' GROUP BY match_id;",
          "Ticket Availability")

# Live match validation
run_query("SELECT match_id, home_score, away_score, last_updated FROM live_match_stats WHERE match_id = 1;",
          "Live Scores")
run_query("SELECT match_id, event_type, player_id, event_time FROM match_events WHERE match_id = 1 ORDER BY event_time ASC;",
          "Match Events")

# Post-match validation
run_query("SELECT match_id, home_score, away_score, status FROM matches WHERE match_id = 1;",
          "Final Scores")
run_query("SELECT player_id, match_id, goals, assists, minutes_played FROM player_stats WHERE match_id = 1;",
          "Player Stats")

conn.close()
