"""Next game-update countdown, computed from config.json.

config.json stores only the target moment and version, for example:
    "next_update": "2027-03-17T09:00:00+05:00",
    "next_update_version": "OB57"

The day count is derived from that moment on every call, so it
decreases by itself every day; nothing needs editing until OB57 lands.
"""
from datetime import datetime, timezone


def _format_moment(moment):
    return (
        f"{moment:%a, %b} {moment.day}, {moment:%Y}, "
        f"{moment:%I:%M %p}"
    )


def next_update_info(config, now=None):
    """Return version/date/days/label for the configured next update."""
    raw = (config or {}).get("next_update") or ""
    version = (config or {}).get("next_update_version") or ""
    info = {
        "version": version or None,
        "date": raw or None,
        "days_remaining": None,
        "label": "",
    }
    if not raw:
        return info
    try:
        target = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return info
    if target.tzinfo is None:
        target = target.replace(tzinfo=timezone.utc)
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)

    seconds = (target - current).total_seconds()
    days = max(0, int(seconds // 86400))
    info["days_remaining"] = days
    when = _format_moment(target)
    name = f"{version} " if version else ""
    if seconds <= 0:
        info["label"] = f"{name}update is due : {when}".strip()
    elif days == 1:
        info["label"] = f"In 1 day : {name}on {when}".replace("  ", " ")
    else:
        info["label"] = f"In {days} days : {name}on {when}".replace("  ", " ")
    return info
