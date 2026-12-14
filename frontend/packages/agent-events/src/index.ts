export type AgentEventType =
  | "session_started"
  | "assistant_delta"
  | "tool_call"
  | "tool_result"
  | "approval_required"
  | "usage"
  | "runtime_notification"
  | "done"
  | "error";

export type AgentEvent = {
  seq: number;
  session_id: string;
  type: AgentEventType;
  timestamp: string;
  payload: Record<string, unknown>;
};

export function parseAgentEvent(value: unknown): AgentEvent {
  if (typeof value !== "object" || value === null) throw new Error("event must be an object");
  const event = value as Partial<AgentEvent>;
  if (typeof event.seq !== "number" || event.seq < 1) throw new Error("invalid seq");
  if (typeof event.session_id !== "string" || !event.session_id) throw new Error("invalid session_id");
  if (typeof event.type !== "string") throw new Error("invalid type");
  if (typeof event.timestamp !== "string") throw new Error("invalid timestamp");
  if (typeof event.payload !== "object" || event.payload === null) throw new Error("invalid payload");
  return event as AgentEvent;
}