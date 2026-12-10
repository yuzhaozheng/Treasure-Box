"""Thin adapter around the official DeepSeek Harness Python SDK."""

from __future__ import annotations

import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Iterator

from treasure_box.config import AppSettings


@dataclass(frozen=True)
class DshRunResult:
    """Product-level result returned by one Agent run."""

    session_id: str
    final_response: str
    finish_reason: str | None


class DshAgentRuntime:
    """Own one product-level DSH runtime integration.

    The adapter keeps SDK-specific configuration in one place so product code
    does not depend directly on DSH wire events or package internals.
    """

    def __init__(self, settings: AppSettings) -> None:
        self.settings = settings

    @contextmanager
    def open(self) -> Iterator[object]:
        """Open a DSH SDK runtime for one bounded use."""

        from deepseek_harness import DeepSeekHarness

        self.settings.ensure_directories()
        kwargs = {
            "dsh_home": str(self.settings.dsh_home),
            "cwd": str(self.settings.workspace),
            "profile": self.settings.profile,
            "provider": self.settings.provider,
            "model": self.settings.model,
            "max_tokens": self.settings.max_tokens,
        }
        if self.settings.api_key is not None:
            kwargs["api_key"] = self.settings.api_key
        if self.settings.patches:
            kwargs["patches"] = tuple(str(path) for path in self.settings.patches)

        with DeepSeekHarness(**kwargs) as harness:
            yield harness

    def run(self, prompt: str, session_id: str | None = None) -> DshRunResult:
        """Run a prompt to completion and translate the SDK result."""

        text = prompt.strip()
        if not text:
            raise ValueError("prompt must not be blank")
        resolved_session_id = session_id or f"session-{uuid.uuid4().hex}"
        with self.open() as harness:
            result = harness.run(text, session_id=resolved_session_id)
        return DshRunResult(
            session_id=resolved_session_id,
            final_response=result.final_response,
            finish_reason=getattr(result, "finish_reason", None),
        )