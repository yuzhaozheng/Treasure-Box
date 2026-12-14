"""Command-line entrypoint for one synchronous Agent run."""

from __future__ import annotations

import argparse

from treasure_box.core.settings import AppSettings
from treasure_box.runtime.dsh.adapter import DshAgentRuntime


def main() -> None:
    """Run one prompt through the configured DSH runtime."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt")
    parser.add_argument("--session-id")
    args = parser.parse_args()

    runtime = DshAgentRuntime(AppSettings.from_env())
    result = runtime.run_once(args.prompt, session_id=args.session_id)
    print(result.final_response)


if __name__ == "__main__":
    main()