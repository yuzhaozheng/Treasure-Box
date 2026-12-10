from pathlib import Path

import pytest

from treasure_box.agent_runtime import DshAgentRuntime
from treasure_box.config import AppSettings


def test_blank_prompt_is_rejected() -> None:
    settings = AppSettings(dsh_home=Path(".dsh-home"), workspace=Path("workspace"))
    runtime = DshAgentRuntime(settings)
    with pytest.raises(ValueError, match="must not be blank"):
        runtime.run("   ")