from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "weather_dashboard"))

from main import load_api_key


def test_load_api_key_returns_placeholder_when_env_is_missing(monkeypatch):
    monkeypatch.delenv("OPENWEATHER_API_KEY", raising=False)
    monkeypatch.setattr("main.DOTENV_PATH", Path("does-not-exist"))
    assert load_api_key() == "replace_with_your_real_openweather_api_key"
