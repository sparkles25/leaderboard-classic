from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.redis_client import redis_client
from app.repositories.players import get_player
from app.repositories.scores import create_score


def submit_score(db: Session, leaderboard_key: str, player_id: int, value: int):
    player = get_player(db, player_id)
    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Player not found")

    score = create_score(db, player_id=player_id, value=value)
    redis_client.zincrby(leaderboard_key, value, str(player_id))
    return score
