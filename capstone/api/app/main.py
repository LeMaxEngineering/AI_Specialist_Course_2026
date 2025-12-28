from __future__ import annotations

import logging
import os
import threading
import time
from datetime import datetime, timezone
from typing import List, Literal, Optional
from uuid import uuid4

from fastapi import Depends, FastAPI, HTTPException
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette import status
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session, joinedload

from .db import get_db
from .models import TicketCommentORM, TicketORM

app = FastAPI(title="IoT Ops Copilot API", version="0.1.0")

logger = logging.getLogger("app")

_metrics_lock = threading.Lock()
_metrics_requests_total: dict[tuple[str, str, str], int] = {}
_metrics_duration_seconds_sum: dict[tuple[str, str], float] = {}
_metrics_duration_seconds_count: dict[tuple[str, str], int] = {}

_rate_lock = threading.Lock()
_rate_state: dict[str, tuple[float, int]] = {}


def _record_metrics(method: str, path: str, status_code: int, duration_ms: float | None = None) -> None:
    with _metrics_lock:
        req_key = (method, path, str(status_code))
        _metrics_requests_total[req_key] = _metrics_requests_total.get(req_key, 0) + 1

        if duration_ms is not None:
            dur_key = (method, path)
            _metrics_duration_seconds_sum[dur_key] = _metrics_duration_seconds_sum.get(dur_key, 0.0) + (
                duration_ms / 1000.0
            )
            _metrics_duration_seconds_count[dur_key] = _metrics_duration_seconds_count.get(dur_key, 0) + 1


def _api_key_required(request: Request) -> bool:
    api_key = os.getenv("API_KEY")
    if not api_key:
        return False
    if request.url.path == "/metrics":
        return True
    if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
        return True
    return False


def _check_api_key(request: Request) -> bool:
    expected = os.getenv("API_KEY")
    if not expected:
        return True
    provided = request.headers.get("X-API-Key")
    return bool(provided) and provided == expected


def _get_client_ip(request: Request) -> str:
    xff = request.headers.get("X-Forwarded-For")
    if xff:
        return xff.split(",")[0].strip()
    if request.client is None:
        return "unknown"
    return request.client.host


def _rate_limit_allow(ip: str) -> bool:
    window_seconds = int(os.getenv("RATE_LIMIT_WINDOW_SECONDS", "60"))
    max_requests = int(os.getenv("RATE_LIMIT_MAX_REQUESTS", "120"))

    now = time.monotonic()

    with _rate_lock:
        start, count = _rate_state.get(ip, (now, 0))
        if now - start >= window_seconds:
            _rate_state[ip] = (now, 1)
            return True

        if count >= max_requests:
            _rate_state[ip] = (start, count)
            return False

        _rate_state[ip] = (start, count + 1)
        return True


@app.middleware("http")
async def request_logging_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    request.state.request_id = request_id
    start = time.perf_counter()

    path = request.url.path
    rate_exempt = path in {"/health", "/health/db", "/metrics", "/docs", "/openapi.json"}

    if _api_key_required(request) and not _check_api_key(request):
        duration_ms = (time.perf_counter() - start) * 1000
        response = JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            headers={"X-Request-ID": request_id},
            content={
                "error": {
                    "type": "unauthorized",
                    "message": "invalid api key",
                    "details": None,
                },
                "request_id": request_id,
            },
        )
        response.headers["X-Request-ID"] = request_id
        _record_metrics(request.method, path, response.status_code, duration_ms)
        logger.info(
            "%s %s -> %s (%.2fms) request_id=%s",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
            request_id,
        )
        return response

    if not rate_exempt:
        client_ip = _get_client_ip(request)
        if not _rate_limit_allow(client_ip):
            duration_ms = (time.perf_counter() - start) * 1000
            response = JSONResponse(
                status_code=429,
                headers={"X-Request-ID": request_id},
                content={
                    "error": {
                        "type": "rate_limited",
                        "message": "too many requests",
                        "details": None,
                    },
                    "request_id": request_id,
                },
            )
            response.headers["X-Request-ID"] = request_id
            _record_metrics(request.method, path, response.status_code, duration_ms)
            logger.info(
                "%s %s -> %s (%.2fms) request_id=%s",
                request.method,
                request.url.path,
                response.status_code,
                duration_ms,
                request_id,
            )
            return response

    response: Response = await call_next(request)

    duration_ms = (time.perf_counter() - start) * 1000
    response.headers["X-Request-ID"] = request_id

    route = request.scope.get("route")
    route_template = getattr(route, "path", None)
    if route_template is None and response.status_code == status.HTTP_404_NOT_FOUND:
        metrics_path = "__not_found__"
    else:
        metrics_path = route_template or path
    _record_metrics(request.method, metrics_path, response.status_code, duration_ms)

    logger.info(
        "%s %s -> %s (%.2fms) request_id=%s",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
        request_id,
    )
    return response


@app.get("/metrics")
def metrics() -> Response:
    lines: list[str] = []
    lines.append("# TYPE http_requests_total counter")
    with _metrics_lock:
        for (method, path, status_code), value in sorted(_metrics_requests_total.items()):
            lines.append(
                f'http_requests_total{{method="{method}",path="{path}",status="{status_code}"}} {value}'
            )

        lines.append("# TYPE http_request_duration_seconds_sum counter")
        for (method, path), value in sorted(_metrics_duration_seconds_sum.items()):
            lines.append(
                f'http_request_duration_seconds_sum{{method="{method}",path="{path}"}} {value}'
            )

        lines.append("# TYPE http_request_duration_seconds_count counter")
        for (method, path), value in sorted(_metrics_duration_seconds_count.items()):
            lines.append(
                f'http_request_duration_seconds_count{{method="{method}",path="{path}"}} {value}'
            )

    body = "\n".join(lines) + "\n"
    return Response(content=body, media_type="text/plain; version=0.0.4")


def _get_request_id(request: Request) -> str:
    rid = getattr(request.state, "request_id", None)
    return rid or request.headers.get("X-Request-ID") or str(uuid4())


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    request_id = _get_request_id(request)
    return JSONResponse(
        status_code=exc.status_code,
        headers={"X-Request-ID": request_id},
        content={
            "error": {
                "type": "http_error",
                "message": "request failed",
                "details": exc.detail,
            },
            "request_id": request_id,
        },
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    request_id = _get_request_id(request)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        headers={"X-Request-ID": request_id},
        content={
            "error": {
                "type": "validation_error",
                "message": "validation failed",
                "details": exc.errors(),
            },
            "request_id": request_id,
        },
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    request_id = _get_request_id(request)
    logger.exception("Unhandled error request_id=%s", request_id)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        headers={"X-Request-ID": request_id},
        content={
            "error": {
                "type": "internal_error",
                "message": "internal server error",
                "details": None,
            },
            "request_id": request_id,
        },
    )


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _now_dt() -> datetime:
    return datetime.now(timezone.utc)


TicketStatus = Literal["open", "in_progress", "resolved", "closed"]


class TicketCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=1, max_length=5000)
    severity: int = Field(default=2, ge=0, le=3)
    device_id: Optional[str] = Field(default=None, max_length=100)


class TicketUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=3, max_length=200)
    description: Optional[str] = Field(default=None, min_length=1, max_length=5000)
    severity: Optional[int] = Field(default=None, ge=0, le=3)
    status: Optional[TicketStatus] = None


class TicketCommentCreate(BaseModel):
    author: str = Field(default="system", min_length=1, max_length=100)
    message: str = Field(min_length=1, max_length=5000)


class TicketComment(BaseModel):
    id: str
    created_at: str
    author: str
    message: str


class Ticket(BaseModel):
    id: str
    created_at: str
    updated_at: str
    title: str
    description: str
    severity: int
    status: TicketStatus
    device_id: Optional[str] = None
    comments: List[TicketComment] = []


class TicketsPage(BaseModel):
    items: List[Ticket]
    total: int
    limit: int
    offset: int


class TicketCommentsPage(BaseModel):
    items: List[TicketComment]
    total: int
    limit: int
    offset: int


def _comment_from_orm(obj: TicketCommentORM) -> TicketComment:
    return TicketComment(
        id=obj.id,
        created_at=obj.created_at.isoformat(),
        author=obj.author,
        message=obj.message,
    )


def _ticket_from_orm(obj: TicketORM) -> Ticket:
    return Ticket(
        id=obj.id,
        created_at=obj.created_at.isoformat(),
        updated_at=obj.updated_at.isoformat(),
        title=obj.title,
        description=obj.description,
        severity=obj.severity,
        status=obj.status,  # type: ignore[arg-type]
        device_id=obj.device_id,
        comments=[_comment_from_orm(c) for c in (obj.comments or [])],
    )


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)) -> dict:
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "db": "ok"}
    except Exception:
        raise HTTPException(status_code=503, detail="database unavailable")


@app.post("/tickets", response_model=Ticket)
def create_ticket(payload: TicketCreate, db: Session = Depends(get_db)) -> Ticket:
    ticket_id = str(uuid4())
    now = _now_dt()

    obj = TicketORM(
        id=ticket_id,
        created_at=now,
        updated_at=now,
        title=payload.title,
        description=payload.description,
        severity=payload.severity,
        status="open",
        device_id=payload.device_id,
    )

    db.add(obj)
    db.commit()
    db.refresh(obj)
    return _ticket_from_orm(obj)


@app.get("/tickets", response_model=List[Ticket])
def list_tickets(
    status: Optional[TicketStatus] = None,
    device_id: Optional[str] = None,
    severity: Optional[int] = None,
    limit: int = 100,
    offset: int = 0,
    sort: Literal["created_at", "updated_at", "severity"] = "created_at",
    direction: Literal["asc", "desc"] = "desc",
    db: Session = Depends(get_db),
) -> List[Ticket]:
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 500")
    if offset < 0:
        raise HTTPException(status_code=422, detail="offset must be >= 0")
    if severity is not None and (severity < 0 or severity > 3):
        raise HTTPException(status_code=422, detail="severity must be between 0 and 3")

    stmt = select(TicketORM).options(joinedload(TicketORM.comments))

    if status is not None:
        stmt = stmt.where(TicketORM.status == status)
    if device_id is not None:
        stmt = stmt.where(TicketORM.device_id == device_id)
    if severity is not None:
        stmt = stmt.where(TicketORM.severity == severity)

    sort_col = {
        "created_at": TicketORM.created_at,
        "updated_at": TicketORM.updated_at,
        "severity": TicketORM.severity,
    }[sort]

    if direction == "asc":
        stmt = stmt.order_by(sort_col.asc())
    else:
        stmt = stmt.order_by(sort_col.desc())

    stmt = stmt.offset(offset).limit(limit)
    items = db.execute(stmt).unique().scalars().all()
    return [_ticket_from_orm(t) for t in items]


@app.get("/tickets/paged", response_model=TicketsPage)
def list_tickets_paged(
    status: Optional[TicketStatus] = None,
    device_id: Optional[str] = None,
    severity: Optional[int] = None,
    limit: int = 100,
    offset: int = 0,
    sort: Literal["created_at", "updated_at", "severity"] = "created_at",
    direction: Literal["asc", "desc"] = "desc",
    db: Session = Depends(get_db),
) -> TicketsPage:
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 500")
    if offset < 0:
        raise HTTPException(status_code=422, detail="offset must be >= 0")
    if severity is not None and (severity < 0 or severity > 3):
        raise HTTPException(status_code=422, detail="severity must be between 0 and 3")

    filters = []
    if status is not None:
        filters.append(TicketORM.status == status)
    if device_id is not None:
        filters.append(TicketORM.device_id == device_id)
    if severity is not None:
        filters.append(TicketORM.severity == severity)

    total_stmt = select(func.count()).select_from(TicketORM)
    if filters:
        total_stmt = total_stmt.where(*filters)
    total = int(db.execute(total_stmt).scalar_one())

    stmt = select(TicketORM).options(joinedload(TicketORM.comments))
    if filters:
        stmt = stmt.where(*filters)

    sort_col = {
        "created_at": TicketORM.created_at,
        "updated_at": TicketORM.updated_at,
        "severity": TicketORM.severity,
    }[sort]

    if direction == "asc":
        stmt = stmt.order_by(sort_col.asc())
    else:
        stmt = stmt.order_by(sort_col.desc())

    stmt = stmt.offset(offset).limit(limit)
    items = db.execute(stmt).unique().scalars().all()

    return TicketsPage(
        items=[_ticket_from_orm(t) for t in items],
        total=total,
        limit=limit,
        offset=offset,
    )


@app.get("/tickets/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: str, db: Session = Depends(get_db)) -> Ticket:
    stmt = (
        select(TicketORM)
        .options(joinedload(TicketORM.comments))
        .where(TicketORM.id == ticket_id)
        .limit(1)
    )
    obj = db.execute(stmt).unique().scalar_one_or_none()
    if obj is None:
        raise HTTPException(status_code=404, detail="ticket not found")
    return _ticket_from_orm(obj)


@app.patch("/tickets/{ticket_id}", response_model=Ticket)
def update_ticket(ticket_id: str, payload: TicketUpdate, db: Session = Depends(get_db)) -> Ticket:
    stmt = (
        select(TicketORM)
        .options(joinedload(TicketORM.comments))
        .where(TicketORM.id == ticket_id)
        .limit(1)
    )
    obj = db.execute(stmt).unique().scalar_one_or_none()
    if obj is None:
        raise HTTPException(status_code=404, detail="ticket not found")

    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)
    obj.updated_at = _now_dt()

    db.add(obj)
    db.commit()
    db.refresh(obj)
    return _ticket_from_orm(obj)


@app.post("/tickets/{ticket_id}/comments", response_model=TicketComment)
def add_comment(ticket_id: str, payload: TicketCommentCreate, db: Session = Depends(get_db)) -> TicketComment:
    stmt = (
        select(TicketORM)
        .options(joinedload(TicketORM.comments))
        .where(TicketORM.id == ticket_id)
        .limit(1)
    )
    ticket = db.execute(stmt).unique().scalar_one_or_none()
    if ticket is None:
        raise HTTPException(status_code=404, detail="ticket not found")

    comment_obj = TicketCommentORM(
        id=str(uuid4()),
        ticket_id=ticket.id,
        created_at=_now_dt(),
        author=payload.author,
        message=payload.message,
    )

    ticket.updated_at = _now_dt()

    db.add(comment_obj)
    db.add(ticket)
    db.commit()
    db.refresh(comment_obj)
    return _comment_from_orm(comment_obj)


@app.get("/tickets/{ticket_id}/comments/paged", response_model=TicketCommentsPage)
def list_ticket_comments_paged(
    ticket_id: str,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db),
) -> TicketCommentsPage:
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=422, detail="limit must be between 1 and 500")
    if offset < 0:
        raise HTTPException(status_code=422, detail="offset must be >= 0")

    exists_stmt = select(TicketORM.id).where(TicketORM.id == ticket_id).limit(1)
    if db.execute(exists_stmt).scalar_one_or_none() is None:
        raise HTTPException(status_code=404, detail="ticket not found")

    total_stmt = select(func.count()).select_from(TicketCommentORM).where(TicketCommentORM.ticket_id == ticket_id)
    total = int(db.execute(total_stmt).scalar_one())

    stmt = (
        select(TicketCommentORM)
        .where(TicketCommentORM.ticket_id == ticket_id)
        .order_by(TicketCommentORM.created_at.asc())
        .offset(offset)
        .limit(limit)
    )
    items = db.execute(stmt).scalars().all()

    return TicketCommentsPage(
        items=[_comment_from_orm(c) for c in items],
        total=total,
        limit=limit,
        offset=offset,
    )
