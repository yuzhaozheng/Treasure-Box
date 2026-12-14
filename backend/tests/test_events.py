from treasure_box.core.events import AgentEvent, EventType


def test_event_round_trip() -> None:
    event = AgentEvent(
        seq=1,
        session_id="session-1",
        type=EventType.DONE,
        payload={"final_response": "ok"},
    )
    payload = event.model_dump(mode="json")
    assert payload["type"] == "done"
    assert payload["session_id"] == "session-1"
    assert payload["payload"]["final_response"] == "ok"