from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.application.exceptions.metrics_exceptions import MetricsNotFoundError
from src.application.exceptions.ticket_exceptions import (
    InvalidTicketIdError,
    TicketNotFoundError,
)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(InvalidTicketIdError)
    async def invalid_ticket_id_handler(
        _request: Request, exc: InvalidTicketIdError
    ) -> JSONResponse:
        return JSONResponse(status_code=400, content={"detail": str(exc)})

    @app.exception_handler(TicketNotFoundError)
    async def ticket_not_found_handler(
        _request: Request, exc: TicketNotFoundError
    ) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})

    @app.exception_handler(MetricsNotFoundError)
    async def metrics_not_found_handler(
        _request: Request, exc: MetricsNotFoundError
    ) -> JSONResponse:
        return JSONResponse(status_code=404, content={"detail": str(exc)})
