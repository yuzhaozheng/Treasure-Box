"""Stable product-level Agent events."""

from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class EventType(str, Enum):
    """Event types exposed by the control plane."""

    SESSION_STARTED = "session_started"
    ASSISTANT_DELTA = "assistant_delta"
    TOOL_CALL = "tool_call"
    TOOL_RESULT = "tool_result"
    APPROVAL_REQUIRED = "approval_required"
    USAGE = "usage"
    RUNTIME_NOTIFICATION = "runtime_notification"
    DONE = "done"
    ERROR = "error"


class AgentEvent(BaseModel):
    """Event envelope shared by backend and frontend."""

    seq: int = Field(ge=1)
    session_id: str = Field(min_length=1)
    type: EventType
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    payload: dict[str, Any] = Field(default_factory=dict)