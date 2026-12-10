"""FastAPI application for the product control plane."""

from __future__ import annotations

from fastapi import FastAPI

from treasure_box import __version__
from treasure_box.config import AppSettings

app = FastAPI(title="Treasure-Box", version=__version__)


@app.get("/healthz")
def healthz() -> dict[str, object]:
    """Report process health without starting an Agent runtime."""

    settings = AppSettings.from_env()
    return {
        "status": "ok",
        "version": __version__,
        "dsh_profile": settings.profile,
        "dsh_home": str(settings.dsh_home),
        "workspace": str(settings.workspace),
    }


def main() -> None:
    """Run the API server."""

    import uvicorn

    settings = AppSettings.from_env()
    uvicorn.run(
        "treasure_box.api.app:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=False,
    )