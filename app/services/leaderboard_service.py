from sqlalchemy.orm import Session

from app.repositories.scores import get_global_totals
from app.schemas import LeaderboardEntry


def get_global_leaderboard(db: Session, limit: int = 10) -> list[LeaderboardEntry]:
    totals = get_global_totals(db, limit=limit)
    entries: list[LeaderboardEntry] = []
    for rank, (player_id, username, total_score) in enumerate(totals, start=1):
        entries.append(
            LeaderboardEntry(
                rank=rank,
                player_id=player_id,
                username=username,
                total_score=total_score,
            )
        )
    return entries
