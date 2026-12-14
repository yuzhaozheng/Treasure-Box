from pathlib import Path

import pytest

from treasure_box.core.settings import AppSettings
from treasure_box.runtime.dsh.adapter import DshAgentRuntime


def test_blank_prompt_is_rejected() -> None:
    settings = AppSettings(dsh_home=Path(".dsh-home"), workspace=Path("workspace"))
    runtime = DshAgentRuntime(settings)
    with pytest.raises(ValueError, match="must not be blank"):
        runtime.run_once("   ")