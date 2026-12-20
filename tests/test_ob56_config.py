import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OB56_KEY = "bytes([52, 62, 33, 63, 68, 77, 70, 42, 52, 85, 43, 58, 84, 36, 46, 52])"
OB56_IV = "bytes([116, 114, 117, 49, 42, 101, 78, 33, 116, 73, 67, 46, 98, 125, 106, 126])"
OLD_KEY = "bytes([89, 103, 38, 116"
OLD_IV = "bytes([54, 111, 121, 90"
WRONG_KEY = "bytes([101, 116, 33, 120"
WRONG_IV = "bytes([84, 76, 82, 118"


def test_config_is_ob56():
    config = json.loads((ROOT / "config.json").read_text())
    assert config["RELEASEVERSION"] == "OB56"


def test_byte_uses_ob56_key_everywhere():
    source = (ROOT / "byte.py").read_text()
    assert source.count(OB56_KEY) == 4
    assert source.count(OB56_IV) == 4
    assert OLD_KEY not in source
    assert OLD_IV not in source
    assert WRONG_KEY not in source
    assert WRONG_IV not in source


def test_app_defaults_ob56():
    source = (ROOT / "app.py").read_text()
    assert '"OB54"' not in source
    assert "ggpolarbear" not in source


def test_ob56_round_trip_and_import():
    import sys
    sys.path.insert(0, str(ROOT))
    import byte
    plain = "08aabbcc1801"
    assert byte.decrypt_api(byte.encrypt_api(plain)) == plain
