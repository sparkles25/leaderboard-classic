from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Player, Score


def create_score(db: Session, player_id: int, value: int) -> Score:
    score = Score(player_id=player_id, value=value)
    db.add(score)
    db.commit()
    db.refresh(score)
    return score


def get_global_totals(db: Session, limit: int = 10) -> list[tuple[int, str, int]]:
    stmt = (
        select(Player.id, Player.username, func.sum(Score.value).label("total_score"))
        .join(Score, Score.player_id == Player.id)
        .group_by(Player.id, Player.username)
        .order_by(func.sum(Score.value).desc(), Player.id.asc())
        .limit(limit)
    )
    return [(row[0], row[1], int(row[2])) for row in db.execute(stmt).all()]
