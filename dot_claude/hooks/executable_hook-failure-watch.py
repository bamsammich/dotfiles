#!/usr/bin/env python3
"""Stop hook: report hooks that failed without blocking anything.

Claude Code records a non-blocking hook failure only in the session
transcript, so a plugin hook can fail on every call for weeks unseen. This
hook reads the tail of the current transcript, collects failed hook runs, and
shows each distinct failure to the user once per session as a systemMessage.

Exit codes 0 and 2 are not failures: 2 is a hook blocking on purpose.
"""

import json
import os
import sys

TAIL_BYTES = 8 * 1024 * 1024
STATE_DIR = os.path.join(
    os.environ.get("CLAUDE_CONFIG_DIR", os.path.expanduser("~/.claude")),
    "state",
    "hook-failure-watch",
)
FAILURE_TYPES = {"hook_non_blocking_error", "async_hook_response"}


def read_tail(path):
    with open(path, "rb") as fh:
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
        fh.seek(max(0, size - TAIL_BYTES))
        data = fh.read().decode("utf-8", errors="ignore")
    if size > TAIL_BYTES:
        data = data.split("\n", 1)[-1]
    return data.splitlines()


def failures(lines):
    found = {}
    for line in lines:
        if '"attachment"' not in line:
            continue
        try:
            att = json.loads(line).get("attachment") or {}
        except ValueError:
            continue
        if att.get("type") not in FAILURE_TYPES:
            continue
        code = str(att.get("exitCode", "0"))
        if code in ("0", "2", "None"):
            continue
        detail = (att.get("stderr") or att.get("stdout") or "").strip()
        detail = detail.removeprefix("Failed with non-blocking status code:").strip()
        first = detail.splitlines()[0][:160] if detail else f"exit {code}"
        hook = att.get("hookEvent") or att.get("hookName") or "hook"
        key = f"{hook}: {first}"
        found[key] = found.get(key, 0) + 1
    return found


def main():
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return
    transcript = payload.get("transcript_path")
    session = payload.get("session_id") or "unknown"
    if not transcript or not os.path.isfile(transcript):
        return

    found = failures(read_tail(transcript))
    if not found:
        return

    os.makedirs(STATE_DIR, exist_ok=True)
    state_path = os.path.join(STATE_DIR, f"{session}.json")
    try:
        with open(state_path) as fh:
            reported = set(json.load(fh))
    except (OSError, ValueError):
        reported = set()

    new = {k: n for k, n in found.items() if k not in reported}
    if not new:
        return

    lines = [f"- {k} ({n}x)" for k, n in sorted(new.items())]
    message = "Hooks are failing silently in this session:\n" + "\n".join(lines)
    print(json.dumps({"systemMessage": message}))

    with open(state_path, "w") as fh:
        json.dump(sorted(reported | set(new)), fh)


if __name__ == "__main__":
    main()
