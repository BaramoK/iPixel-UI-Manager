"""Tests de caractérisation de l'historique et de ses fichiers associés."""

import json

import history_manager


def test_load_history_returns_empty_list_when_file_is_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(history_manager, "HISTORY_PATH", str(tmp_path / "missing.json"))

    assert history_manager.load_history() == []


def test_load_history_returns_empty_list_for_invalid_json(tmp_path, monkeypatch):
    path = tmp_path / "history.json"
    path.write_text("{invalid", encoding="utf-8")
    monkeypatch.setattr(history_manager, "HISTORY_PATH", str(path))

    assert history_manager.load_history() == []


def test_load_history_keeps_only_the_most_recent_entries(tmp_path, monkeypatch):
    path = tmp_path / "history.json"
    entries = [{"id": str(index)} for index in range(6)]
    path.write_text(json.dumps(entries), encoding="utf-8")
    monkeypatch.setattr(history_manager, "HISTORY_PATH", str(path))
    monkeypatch.setattr(history_manager, "MAX_ENTRIES", 3)

    assert history_manager.load_history() == entries[-3:]


def test_update_entry_preserves_identity_timestamp_and_list_position(tmp_path, monkeypatch):
    history_path = tmp_path / "history.json"
    assets_dir = tmp_path / "history_assets"
    monkeypatch.setattr(history_manager, "HISTORY_PATH", str(history_path))
    monkeypatch.setattr(history_manager, "ASSETS_DIR", str(assets_dir))

    first = history_manager.add_entry("text", "first", {"text": "one"})
    middle = history_manager.add_entry("text", "middle", {"text": "old"})
    last = history_manager.add_entry("text", "last", {"text": "three"})
    original_timestamp = middle["timestamp"]

    updated = history_manager.update_entry(
        middle["id"], "text", "updated", {"text": "new"}, status="queued"
    )

    entries = history_manager.load_history()
    assert updated["id"] == middle["id"]
    assert updated["timestamp"] == original_timestamp
    assert updated["label"] == "updated"
    assert updated["status"] == "queued"
    assert [entry["id"] for entry in entries] == [first["id"], middle["id"], last["id"]]
    assert entries[1]["data"] == {"text": "new"}


def test_remove_entry_deletes_entry_and_associated_asset(tmp_path, monkeypatch):
    history_path = tmp_path / "history.json"
    assets_dir = tmp_path / "history_assets"
    assets_dir.mkdir()
    asset = assets_dir / "image.gif"
    asset.write_bytes(b"GIF89a")
    monkeypatch.setattr(history_manager, "HISTORY_PATH", str(history_path))
    monkeypatch.setattr(history_manager, "ASSETS_DIR", str(assets_dir))
    history_manager.save_history([
        {"id": "remove-me", "data": {"stored_path": str(asset)}}
    ])

    assert history_manager.remove_entry("remove-me") is True
    assert not asset.exists()
    assert history_manager.load_history() == []
    assert history_manager.remove_entry("remove-me") is False
