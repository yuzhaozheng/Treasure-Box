"""DeepSeek Harness SDK adapter.

All SDK-specific behavior lives in this module. Product code depends on the
AgentRuntime protocol and the stable AgentEvent contract instead.
"""

from __future__ import annotations

import asyncio
import threading
import uuid
from collections.abc import AsyncIterator, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from treasure_box.core.events import AgentEvent, EventType
from treasure_box.core.settings import AppSettings


@dataclass(frozen=True)
class DshRunResult:
    """Synchronous result from one bounded Agent run."""

    session_id: str
    final_response: str
    finish_reason: str | None


@dataclass(frozen=True)
class _SessionSpec:
    tenant_id: str
    workspace: Path
    dsh_home: Path


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_jsonable(item) for item in value]
    return repr(value)


class DshAgentRuntime:
    """Runtime adapter around deepseek-harness-sdk."""

    def __init__(self, settings: AppSettings) -> None:
        self.settings = settings
        self._sessions: dict[str, _SessionSpec] = {}

    @contextmanager
    def _open(self, workspace: Path, dsh_home: Path) -> Iterator[Any]:
        from deepseek_harness import DeepSeekHarness

        dsh_home.mkdir(parents=True, exist_ok=True)
        workspace.mkdir(parents=True, exist_ok=True)
        kwargs: dict[str, Any] = {
            "dsh_home": str(dsh_home),
            "cwd": str(workspace),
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

    async def create_session(self, tenant_id: str, workspace: str) -> str:
        """Create a logical session mapped to an isolated workspace."""

        if not tenant_id.strip():
            raise ValueError("tenant_id must not be blank")
        session_id = f"session-{uuid.uuid4().hex}"
        root = Path(workspace).resolve()
        self._sessions[session_id] = _SessionSpec(
            tenant_id=tenant_id,
            workspace=root,
            dsh_home=self.settings.dsh_home,
        )
        return session_id

    async def _send(self, session_id: str, input: str) -> AsyncIterator[AgentEvent]:
        text = input.strip()
        if not text:
            raise ValueError("input must not be blank")
        spec = self._sessions.get(session_id)
        if spec is None:
            spec = _SessionSpec(
                tenant_id="local",
                workspace=self.settings.workspace,
                dsh_home=self.settings.dsh_home,
            )
            self._sessions[session_id] = spec

        loop = asyncio.get_running_loop()
        queue: asyncio.Queue[AgentEvent] = asyncio.Queue()
        seq = 0

        def emit(event_type: EventType, payload: dict[str, Any]) -> None:
            nonlocal seq
            seq += 1
            event = AgentEvent(
                seq=seq,
                session_id=session_id,
                type=event_type,
                payload=payload,
            )
            loop.call_soon_threadsafe(queue.put_nowait, event)

        def on_notification(notification: Any) -> None:
            emit(
                EventType.RUNTIME_NOTIFICATION,
                {
                    "method": str(getattr(notification, "method", "runtime_notification")),
                    "data": _jsonable(getattr(notification, "payload", None)),
                },
            )

        def worker() -> None:
            try:
                with self._open(spec.workspace, spec.dsh_home) as harness:
                    result = harness.run(
                        text,
                        session_id=session_id,
                        on_notification=on_notification,
                    )
                emit(
                    EventType.DONE,
                    {
                        "final_response": result.final_response,
                        "finish_reason": getattr(result, "finish_reason", None),
                    },
                )
            except BaseException as error:
                emit(
                    EventType.ERROR,
                    {
                        "error": type(error).__name__,
                        "message": str(error),
                    },
                )

        thread = threading.Thread(target=worker, name=f"dsh-{session_id}", daemon=True)
        thread.start()
        try:
            while True:
                event = await queue.get()
                yield event
                if event.type in (EventType.DONE, EventType.ERROR):
                    break
        finally:
            await asyncio.to_thread(thread.join)

    def send(self, session_id: str, input: str) -> AsyncIterator[AgentEvent]:
        """Run one input through DSH and stream normalized events."""

        return self._send(session_id, input)

    async def _unsupported_stream(self, session_id: str) -> AsyncIterator[AgentEvent]:
        if False:
            yield AgentEvent(seq=1, session_id=session_id, type=EventType.ERROR)
        raise NotImplementedError("live session streaming is not implemented yet")

    def stream(self, session_id: str) -> AsyncIterator[AgentEvent]:
        """Return the future live-session event stream."""

        return self._unsupported_stream(session_id)

    def resume(self, session_id: str) -> AsyncIterator[AgentEvent]:
        """Return the future persisted-session recovery stream."""

        return self._unsupported_stream(session_id)

    async def cancel(self, session_id: str) -> None:
        """Cancel is reserved until process-level runtime control is implemented."""

        raise NotImplementedError("runtime cancellation is not implemented yet")

    async def close(self) -> None:
        """Drop session mappings owned by this adapter."""

        self._sessions.clear()

    def run_once(self, prompt: str, session_id: str | None = None) -> DshRunResult:
        """Run one prompt synchronously for CLI and smoke tests."""

        text = prompt.strip()
        if not text:
            raise ValueError("prompt must not be blank")
        resolved_session_id = session_id or f"session-{uuid.uuid4().hex}"
        self.settings.ensure_directories()
        with self._open(self.settings.workspace, self.settings.dsh_home) as harness:
            result = harness.run(text, session_id=resolved_session_id)
        return DshRunResult(
            session_id=resolved_session_id,
            final_response=result.final_response,
            finish_reason=getattr(result, "finish_reason", None),
        )