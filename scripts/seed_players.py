import os

import psycopg


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://leaderboard:leaderboard@localhost:5432/leaderboard",
)

PLAYERS = ["alice", "bob", "charlie", "diana"]


def main() -> None:
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            for username in PLAYERS:
                cur.execute(
                    """
                    INSERT INTO players (username)
                    VALUES (%s)
                    ON CONFLICT (username) DO NOTHING
                    """,
                    (username,),
                )
        conn.commit()
    print(f"Seeded {len(PLAYERS)} players")


if __name__ == "__main__":
    main()
