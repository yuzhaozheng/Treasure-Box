"""FastAPI application for the product control plane."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from treasure_box import __version__
from treasure_box.core.settings import AppSettings
from treasure_box.runtime.dsh.adapter import DshAgentRuntime

app = FastAPI(title="Treasure-Box", version=__version__)


class CreateSessionRequest(BaseModel):
    """Input for a product-level Agent session."""

    tenant_id: str = Field(min_length=1, max_length=64)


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


@app.post("/v1/sessions")
async def create_session(request: CreateSessionRequest) -> dict[str, str]:
    """Create a logical Agent session in the current process."""

    runtimes = getattr(app.state, "runtimes", None)
    if runtimes is None:
        runtimes = {}
        app.state.runtimes = runtimes
    runtime = runtimes.get(request.tenant_id)
    if runtime is None:
        settings = AppSettings.from_env().for_tenant(request.tenant_id)
        runtime = DshAgentRuntime(settings)
        runtimes[request.tenant_id] = runtime
    session_id = await runtime.create_session(request.tenant_id, str(runtime.settings.workspace))
    return {"session_id": session_id}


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