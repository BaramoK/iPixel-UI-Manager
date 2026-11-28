"""Tests de caractérisation pour la persistance de configuration."""

import json

import config_manager


def test_load_config_returns_copy_of_defaults_when_file_is_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(config_manager, "CONFIG_PATH", str(tmp_path / "missing.json"))

    first = config_manager.load_config()
    second = config_manager.load_config()

    assert first == config_manager.DEFAULT_CONFIG
    assert first is not config_manager.DEFAULT_CONFIG
    assert second is not first


def test_load_config_merges_saved_values_with_defaults(tmp_path, monkeypatch):
    path = tmp_path / "config.json"
    path.write_text(json.dumps({"mac_address": "AA:BB", "custom": True}), encoding="utf-8")
    monkeypatch.setattr(config_manager, "CONFIG_PATH", str(path))

    config = config_manager.load_config()

    assert config["mac_address"] == "AA:BB"
    assert config["custom"] is True
    assert config["brightness"] == config_manager.DEFAULT_CONFIG["brightness"]


def test_load_config_returns_defaults_for_invalid_json(tmp_path, monkeypatch):
    path = tmp_path / "config.json"
    path.write_text("{invalid", encoding="utf-8")
    monkeypatch.setattr(config_manager, "CONFIG_PATH", str(path))

    assert config_manager.load_config() == config_manager.DEFAULT_CONFIG


def test_save_config_writes_unicode_json_and_can_be_loaded(tmp_path, monkeypatch):
    path = tmp_path / "config.json"
    monkeypatch.setattr(config_manager, "CONFIG_PATH", str(path))
    config = {"last_text": "Bonjour 🌟", "brightness": 42}

    config_manager.save_config(config)

    assert "🌟" in path.read_text(encoding="utf-8")
    assert config_manager.load_config()["last_text"] == "Bonjour 🌟"
    assert config_manager.load_config()["brightness"] == 42
