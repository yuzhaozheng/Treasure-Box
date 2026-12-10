"""Environment-backed product settings."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _env_text(name: str, default: str) -> str:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else default


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    path = Path(value).expanduser() if value and value.strip() else default
    if not path.is_absolute():
        path = PROJECT_ROOT / path
    return path.resolve()


def _env_max_tokens() -> int:
    raw = os.environ.get("DSH_MAX_TOKENS", "49152").strip()
    value = int(raw)
    if value <= 0:
        raise ValueError("DSH_MAX_TOKENS must be positive")
    return value


def _env_patches() -> tuple[Path, ...]:
    raw = os.environ.get("DSH_PATCHES", "").strip()
    if not raw:
        return ()
    patches = []
    for item in raw.split(os.pathsep):
        if not item.strip():
            continue
        path = Path(item.strip()).expanduser()
        if not path.is_absolute():
            path = PROJECT_ROOT / path
        patches.append(path.resolve())
    return tuple(patches)


@dataclass(frozen=True)
class AppSettings:
    """Settings shared by the API and Agent worker."""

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
        port_raw = os.environ.get("DSH_API_PORT", "8000").strip()
        port = int(port_raw)
        if not 1 <= port <= 65535:
            raise ValueError("DSH_API_PORT must be between 1 and 65535")
        return cls(
            dsh_home=_env_path("DSH_HOME", PROJECT_ROOT / ".dsh-home"),
            workspace=_env_path("DSH_WORKSPACE", PROJECT_ROOT / "workspace"),
            profile=_env_text("DSH_PROFILE", "sdk"),
            model=_env_text("DSH_MODEL", "deepseek-v4-flash"),
            max_tokens=_env_max_tokens(),
            api_key=raw_key or None,
            patches=_env_patches(),
            api_host=_env_text("DSH_API_HOST", "127.0.0.1"),
            api_port=port,
        )

    def ensure_directories(self) -> None:
        """Create the local DSH home and workspace when absent."""

        self.dsh_home.mkdir(parents=True, exist_ok=True)
        self.workspace.mkdir(parents=True, exist_ok=True)