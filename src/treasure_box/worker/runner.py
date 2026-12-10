"""Command-line entrypoint for one synchronous Agent run."""

from __future__ import annotations

import argparse

from treasure_box.agent_runtime import DshAgentRuntime
from treasure_box.config import AppSettings


def main() -> None:
    """Run one prompt through the configured DSH SDK runtime."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt")
    parser.add_argument("--session-id")
    args = parser.parse_args()

    runtime = DshAgentRuntime(AppSettings.from_env())
    result = runtime.run(args.prompt, session_id=args.session_id)
    print(result.final_response)


if __name__ == "__main__":
    main()