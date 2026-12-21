#!/usr/bin/env python3
"""PreToolUse safety guard: prevent direct pushes to main or force pushes."""

import json
import re
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0

    cmd = ""
    tool_call = payload.get("toolCall", {})
    args = tool_call.get("args", {})
    if isinstance(args, dict):
        cmd = str(args.get("CommandLine", ""))

    # Block force push
    if re.search(r"\bgit\s+push\b[^\n]*(\s--force\b|\s-f\b|\s--force-with-lease\b)", cmd):
        print(json.dumps({
            "decision": "deny",
            "reason": "Force push is blocked by workspace safety policy (.agents/hooks.json)."
        }))
        return 0

    # Block direct push to main
    if re.search(r"\bgit\s+push\b[^\n]*\bmain\b", cmd) and not re.search(r":\s*\S+", cmd):
        print(json.dumps({
            "decision": "deny",
            "reason": "Direct push to 'main' is blocked by workspace safety policy. Push a feature branch and open a Pull Request instead."
        }))
        return 0

    print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
