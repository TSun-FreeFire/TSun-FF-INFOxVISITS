import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from next_update import next_update_info

PKT = timezone(timedelta(hours=5))
CONFIG = {
    "next_update": "2027-03-17T09:00:00+05:00",
    "next_update_version": "OB57",
}


def test_config_has_ob57_next_update():
    config = json.loads((ROOT / "config.json").read_text())
    assert config["next_update"] == "2027-03-17T09:00:00+05:00"
    assert config["next_update_version"] == "OB57"


def test_countdown_label_and_daily_decrease():
    info = next_update_info(CONFIG, now=datetime(2026, 12, 20, 23, 38, tzinfo=PKT))
    assert info["days_remaining"] == 86
    assert info["label"] == "In 86 days : OB57 on Wed, Mar 17, 2027, 09:00 AM"

    info = next_update_info(CONFIG, now=datetime(2026, 12, 21, 9, 1, tzinfo=PKT))
    assert info["days_remaining"] == 85
    assert info["label"].startswith("In 85 days : OB57 on ")


def test_countdown_last_day_and_due():
    info = next_update_info(CONFIG, now=datetime(2027, 3, 16, 9, 0, tzinfo=PKT))
    assert info["days_remaining"] == 1
    assert info["label"].startswith("In 1 day : OB57 on ")

    info = next_update_info(CONFIG, now=datetime(2027, 3, 17, 9, 0, tzinfo=PKT))
    assert info["days_remaining"] == 0
    assert info["label"] == "OB57 update is due : Wed, Mar 17, 2027, 09:00 AM"


def test_empty_next_update_is_safe():
    info = next_update_info({"next_update": ""})
    assert info["days_remaining"] is None
    assert info["label"] == ""
