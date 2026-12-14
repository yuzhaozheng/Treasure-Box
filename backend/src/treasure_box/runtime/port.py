"""Agent runtime interface owned by the control plane."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Protocol

from treasure_box.core.events import AgentEvent


class AgentRuntime(Protocol):
    """Runtime interface consumed by orchestration code."""

    async def create_session(self, tenant_id: str, workspace: str) -> str:
        """Create a logical session and return its product session id."""

    def send(self, session_id: str, input: str) -> AsyncIterator[AgentEvent]:
        """Run one input and stream product-level events."""

    def stream(self, session_id: str) -> AsyncIterator[AgentEvent]:
        """Stream events for a session that is already running."""

    def resume(self, session_id: str) -> AsyncIterator[AgentEvent]:
        """Resume a persisted session and stream recovery events."""

    async def cancel(self, session_id: str) -> None:
        """Cancel active work for a session."""

    async def close(self) -> None:
        """Release runtime resources."""