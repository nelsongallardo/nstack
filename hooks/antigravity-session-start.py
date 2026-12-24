#!/usr/bin/env python3
"""SessionStart hook for Antigravity: injects core.md as a systemMessage step."""
import json
import os
import pathlib


def main() -> None:
    root = pathlib.Path(os.environ.get("PLUGIN_ROOT") or pathlib.Path(__file__).resolve().parent.parent)
    core_path = root / "core.md"
    if not core_path.is_file():
        return
    core = core_path.read_text(encoding="utf-8")
    print(json.dumps({
        "injectSteps": [
            {"systemMessage": {"systemMessage": core}}
        ]
    }))


if __name__ == "__main__":
    main()
