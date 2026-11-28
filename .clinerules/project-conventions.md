# Conventions du dépôt iPixel-UI-Manager

- Lis `docs/repo-map.md` en premier; consulte `docs/project-brief.md` pour les contraintes du produit.
- Ne modifie pas le comportement applicatif sauf demande explicite. Préserve l'usage Windows, les dépendances existantes et la contrainte du slot `100` réservé au mécanisme de sortie du mode horloge.
- Pour `config_manager.py` et `history_manager.py`, les tests doivent substituer les chemins de fichiers et d'assets par `tmp_path`. Ne lance pas d'opération qui modifie `config.json`, `history.json` ou `history_assets/` réels.
- Lance `.venv/bin/python -m pytest -q` (ou `.venv\Scripts\python -m pytest -q` sous Windows) et `python -m compileall -q app.py analyze_payload.py config_manager.py history_manager.py led_client.py gui assets tests` avant de conclure; les tests d'intégration BLE nécessitent le matériel et Windows.
- Respecte les branches de courte durée et les commits `type(scope): message` documentés dans `CONTRIBUTING.md`. N'effectue aucun push sans instruction explicite.
- Mets à jour la documentation pertinente lorsqu'une commande ou une convention change; garde `docs/repo-map.md` concis.
