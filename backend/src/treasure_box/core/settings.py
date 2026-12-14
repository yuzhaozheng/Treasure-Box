"""Environment-backed product settings."""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, replace
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[3]
PROJECT_ROOT = BACKEND_ROOT.parent
_TENANT_ID = re.compile(r"^[A-Za-z0-9_-]{1,64}$")


def _env_text(name: str, default: str) -> str:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else default


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    path = Path(value).expanduser() if value and value.strip() else default
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def _env_positive_int(name: str, default: int) -> int:
    raw = os.environ.get(name, str(default)).strip()
    value = int(raw)
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def _env_patches() -> tuple[Path, ...]:
    raw = os.environ.get("DSH_PATCHES", "").strip()
    if not raw:
        return ()
    patches = []
    for item in raw.split(os.pathsep):
        value = item.strip()
        if not value:
            continue
        path = Path(value).expanduser()
        if not path.is_absolute():
            path = PROJECT_ROOT / path
        patches.append(path.resolve())
    return tuple(patches)


@dataclass(frozen=True)
class AppSettings:
    """Settings shared by the API and Agent workers."""

    dsh_home: Path
    workspace: Path
    profile: str = "sdk"
    provider: str = "deepseek-official"
    model: str = "deepseek-v4-flash"
    max_tokens: int = 49_152
    api_key: str | None = None
    patches: tuple[Path, ...] = ()
    api_host: str = "127.0.0.1"
    api_port: int = 8000

    @classmethod
    def from_env(cls) -> "AppSettings":
        raw_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
        port = int(_env_text("DSH_API_PORT", "8000"))
        if not 1 <= port <= 65535:
            raise ValueError("DSH_API_PORT must be between 1 and 65535")
        default_tenant_root = PROJECT_ROOT / "var" / "tenants" / "local"
        return cls(
            dsh_home=_env_path("DSH_HOME", default_tenant_root / "dsh-home"),
            workspace=_env_path("DSH_WORKSPACE", default_tenant_root / "workspace"),
            profile=_env_text("DSH_PROFILE", "sdk"),
            provider=_env_text("DSH_PROVIDER", "deepseek-official"),
            model=_env_text("DSH_MODEL", "deepseek-v4-flash"),
            max_tokens=_env_positive_int("DSH_MAX_TOKENS", 49_152),
            api_key=raw_key or None,
            patches=_env_patches(),
            api_host=_env_text("DSH_API_HOST", "127.0.0.1"),
            api_port=port,
        )

    def for_tenant(self, tenant_id: str) -> "AppSettings":
        """Return settings isolated under one tenant runtime directory."""

        if not _TENANT_ID.fullmatch(tenant_id):
            raise ValueError("tenant_id must match [A-Za-z0-9_-]{1,64}")
        root = PROJECT_ROOT / "var" / "tenants" / tenant_id
        return replace(
            self,
            dsh_home=(root / "dsh-home").resolve(),
            workspace=(root / "workspace").resolve(),
        )

    def ensure_directories(self) -> None:
        """Create the local DSH home and workspace when absent."""

        self.dsh_home.mkdir(parents=True, exist_ok=True)
        self.workspace.mkdir(parents=True, exist_ok=True)