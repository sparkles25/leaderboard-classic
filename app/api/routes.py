from fastapi import APIRouter, Depends, Request, status
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db import get_db
from app.repositories.players import create_player, get_player_by_username, list_players
from app.schemas import (
    LeaderboardResponse,
    PlayerCreate,
    PlayerRead,
    ScoreCreate,
    ScoreRead,
)
from app.services.leaderboard_service import get_global_leaderboard
from app.services.score_service import submit_score


templates = Jinja2Templates(directory="templates")
router = APIRouter()
settings = get_settings()


@router.get("/", include_in_schema=False)
def dashboard(request: Request):
    return templates.TemplateResponse(request, "dashboard.html", {})


@router.get("/health")
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/players", response_model=list[PlayerRead])
def list_players_route(db: Session = Depends(get_db)) -> list[PlayerRead]:
    return list_players(db)


@router.post("/players", response_model=PlayerRead, status_code=status.HTTP_201_CREATED)
def create_player_route(payload: PlayerCreate, db: Session = Depends(get_db)) -> PlayerRead:
    existing = get_player_by_username(db, payload.username)
    if existing is not None:
        return existing
    return create_player(db, payload.username)


@router.post("/scores", response_model=ScoreRead, status_code=status.HTTP_201_CREATED)
def submit_score_route(payload: ScoreCreate, db: Session = Depends(get_db)) -> ScoreRead:
    return submit_score(db, settings.leaderboard_key, payload.player_id, payload.value)


@router.get("/leaderboard", response_model=LeaderboardResponse)
def global_leaderboard(limit: int = 10, db: Session = Depends(get_db)) -> LeaderboardResponse:
    entries = get_global_leaderboard(db, limit=limit)
    return LeaderboardResponse(entries=entries)
