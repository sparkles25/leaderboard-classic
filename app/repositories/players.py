from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Player


def create_player(db: Session, username: str) -> Player:
    player = Player(username=username)
    db.add(player)
    db.commit()
    db.refresh(player)
    return player


def get_player(db: Session, player_id: int) -> Player | None:
    return db.get(Player, player_id)


def get_player_by_username(db: Session, username: str) -> Player | None:
    stmt = select(Player).where(Player.username == username)
    return db.scalar(stmt)
