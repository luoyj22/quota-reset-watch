"""Read only fresh weekly Codex usage from the active thread. Python 3.9+."""
import json
import os
import time
import uuid
from pathlib import Path
from datetime import datetime, timezone


def weekly(event, now):
    data = event.get("payload") or {}
    if event.get("type") != "event_msg" or data.get("type") != "token_count":
        return None
    limits = data.get("rate_limits") or {}
    if limits.get("limit_id") != "codex":
        return None
    stamp = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
    if stamp.tzinfo is None or not 0 <= now - stamp.timestamp() <= 900:
        return None
    for key in ("primary", "secondary"):
        w = limits.get(key) or {}
        if w.get("window_minutes") != 10080:
            continue
        used, end = w.get("used_percent"), w.get("resets_at")
        if type(used) not in (float, int) or not 0 <= used <= 100:
            continue
        if type(end) not in (float, int) or not 0 < end - now <= 604800:
            continue
        return {"remaining_percent": round(100 - used, 2),
                "reset_utc": datetime.fromtimestamp(end, timezone.utc).isoformat(),
                "seconds_left": int(end - now)}


def read_current():
    root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    tid = str(uuid.UUID(os.environ["CODEX_THREAD_ID"]))
    files = list((root / "sessions").rglob("rollout-*-" + tid + ".jsonl"))
    if len(files) != 1:
        return None
    with files[0].open("rb") as f:
        f.seek(max(0, f.seek(0, 2) - 8388608))
        lines = f.read().splitlines()
    now = time.time()
    for line in reversed(lines):
        if b'"rate_limits"' not in line or b'"token_count"' not in line:
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "event_msg" and event["payload"].get("type") == "token_count" and (event["payload"].get("rate_limits") or {}).get("limit_id") == "codex":
            return weekly(event, now)


if __name__ == "__main__":
    try:
        result = read_current()
    except (OSError, KeyError, ValueError, TypeError, AttributeError, OverflowError):
        result = None
    print(json.dumps(result or {"status": "unavailable"}))
