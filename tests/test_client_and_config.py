"""Tests of the client's commands and subscriptions, the configuration, and MIDI playback."""

import json
import subprocess
import sys
import types
from pathlib import Path

import pytest

import antescofo
from antescofo import AntescofoClient, EventType, util
from antescofo.wip import Event, play_with_midi

ROOT = Path(__file__).parent.parent


class LoggedOSC:
    """Stands for an OSCCommunicator, and sends nothing"""

    def __init__(self):
        self.sent = []
        self.subscribed = []

    def send_raw(self, command, *args):
        self.sent.append((command, *args))

    def subscribe(self, event_type, handler):
        self.subscribed.append(event_type)

    def close(self):
        pass


@pytest.fixture
def client():
    client = AntescofoClient(port=1, receive_port=2)
    client._osc = LoggedOSC()
    client._connected = True
    return client


def test_incoming_osc_port_command_is_the_one_of_the_pd_patch(client):
    client.set_incoming_osc_port(5678)
    ((command, port),) = client._osc.sent
    patch = (ROOT / "antescofo" / "pd_synth_patch.pd").read_text()
    assert f"message {command} {port};" in patch


def test_on_takes_event_types_and_their_names(client):
    for event_type in ("tempo", EventType.TEMPO, "unknown", None):
        client.on(event_type, print)
    assert client._osc.subscribed == [EventType.TEMPO] * 2 + [EventType.UNKNOWN, None]


def test_on_rejects_other_names(client):
    with pytest.raises(ValueError, match="'tmepo'.*event_beatpos, .*tempo"):
        client.on("tmepo", print)
    assert client._osc.subscribed == []


def test_importing_writes_nothing(tmp_path):
    code = (
        "from pathlib import Path; "
        f"Path.home = classmethod(lambda cls: Path({str(tmp_path)!r})); "
        "import antescofo; "
        "assert antescofo.util.CONFIG_FILE.is_relative_to(Path.home())"
    )
    subprocess.run([sys.executable, "-c", code], check=True, cwd=ROOT)
    assert list(tmp_path.iterdir()) == []


@pytest.fixture
def config_file(tmp_path, monkeypatch):
    monkeypatch.setattr(util, "CONFIG_DIR", tmp_path / "config")
    monkeypatch.setattr(util, "CONFIG_FILE", tmp_path / "config" / "config.json")
    monkeypatch.setattr(util, "_cached_config", None)
    return util.CONFIG_FILE


def test_the_first_use_creates_the_config(config_file):
    assert antescofo.get_config_value("pd_listen_port") == 10000
    # the place of the package can change, so it is not saved
    assert json.loads(config_file.read_text())["pd_patch_path"] is None


@pytest.mark.parametrize("configured", ["", None])
def test_the_pd_patch_of_the_package_is_the_default(config_file, configured):
    antescofo.set_config_value("pd_patch_path", configured)
    assert util.get_pd_patch_path() == ROOT / "antescofo" / "pd_synth_patch.pd"
    antescofo.set_config_value("pd_patch_path", "my.pd")
    assert util.get_pd_patch_path() == Path("my.pd")


def test_the_pd_patch_is_package_data():
    tomllib = pytest.importorskip("tomllib")  # python 3.11 and later
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    package_data = config["tool"]["setuptools"].get("package-data", {})
    assert "*.pd" in package_data.get("antescofo", [])


def _midi_log(monkeypatch, score):
    log = []
    port = types.SimpleNamespace(
        send=lambda message: log.append(message), close=lambda: log.append("close")
    )
    mido = types.ModuleType("mido")
    mido.open_output = lambda *args: port
    mido.Message = lambda kind, note=None, **kwargs: (kind, note)
    monkeypatch.setitem(sys.modules, "mido", mido)
    monkeypatch.setattr("antescofo.wip.player.time.sleep", lambda s: log.append(s))
    play_with_midi(score, tempo=60)
    assert log[-2:] == [("control_change", None), "close"]
    return log[:-2]


def test_midi_notes_end_when_the_next_event_starts(monkeypatch):
    score = [Event("NOTE", 1, "C4 60"), Event("NOTE", 2, "0"), Event("NOTE", 1, "D4 62")]
    assert _midi_log(monkeypatch, score) == [
        ("note_on", 60),
        1,
        ("note_off", 60),
        2,
        ("note_on", 62),
        1,
        ("note_off", 62),
    ]


def test_midi_events_without_a_duration_sound_together(monkeypatch):
    score = [
        Event("NOTE", 0, "C4 60"),
        Event("NOTE", 1, "E4 64"),
        Event("NOTE", 1, "G4 67"),
    ]
    log = [item for item in _midi_log(monkeypatch, score) if item]
    assert log[:3] == [("note_on", 60), ("note_on", 64), 1]
    assert sorted(log[3:5]) == [("note_off", 60), ("note_off", 64)]
    assert log[5:] == [("note_on", 67), 1, ("note_off", 67)]
