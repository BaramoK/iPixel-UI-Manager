# Carte du dépôt — iPixel-UI-Manager

> Carte du dépôt, en français. À lire au début d'une nouvelle tâche et à
> actualiser lorsque l'arborescence ou les commandes changent.
> Dernière mise à jour : 2026-11-28.

## Objectif

Application de bureau Windows pour contrôler des panneaux LED compatibles
pypixelcolor par Bluetooth Low Energy, avec interface Tkinter, envoi d'images
et de texte et persistance locale.

## Arborescence

- `app.py`, `led_client.py` — démarrage, orchestration BLE et interface avec pypixelcolor.
- `gui/` — fenêtre principale et onglets Tkinter (image, texte, réglages, historique).
- `config_manager.py`, `history_manager.py` — persistance JSON et assets locaux.
- `assets/` — icône et outils associés.
- `tests/` — tests unitaires de caractérisation des gestionnaires JSON.
- `docs/` — cadrage, carte, journal TDD et passation.
- `.clinerules/` — instructions Cline propres au dépôt.
- `.github/` — gabarits d'issues et de pull requests.

## Points d'entrée

- Lancer l'application : `python app.py` (Windows, environnement avec dépendances).
- Lancer les tests : `.venv/bin/python -m pytest -q` (Unix) ou `.venv\Scripts\python -m pytest -q` (Windows).
- Créer l'exécutable : `pyinstaller --clean --noconfirm iPixel-UI-Manager.spec` (build Windows).
- Syntaxe Python : `python -m compileall -q app.py analyze_payload.py config_manager.py history_manager.py led_client.py gui assets tests`.

## Conventions

- Python ; modules et fonctions en `snake_case` ; tests dans `tests/test_*.py`.
- Les tests des gestionnaires substituent les chemins JSON par `tmp_path`; ne jamais écrire dans les données réelles du dépôt.
- Branches courtes par intention, préfixes `feat/`, `fix/`, `chore/`, `docs/`, `test/`.
- Commits impératifs selon `type(scope): message` ; voir `.gitmessage.txt` et `CONTRIBUTING.md`.
- Les changements de comportement doivent conserver les contraintes consignées dans le README (notamment slot réservé `100`).

## Dépendances clés

- `pypixelcolor` — protocole et commandes pour les panneaux LED.
- `bleak` — transport Bluetooth LE utilisé par pypixelcolor.
- `tkinterdnd2` et Tkinter — interface de bureau et glisser-déposer Windows.
- `Pillow` — aperçu et traitement des images.
- `pytest` — tests; à installer dans l'environnement de développement (non inclus dans `requirements.txt` de l'application).
- PyInstaller — création de l'exécutable Windows.

## Zones à éviter

- `config.json` et `history.json` — données locales persistantes; les tests doivent utiliser des fichiers temporaires.
- `history_assets/`, `build/`, `dist/`, `.venv/`, `__pycache__/` — données ou sorties générées.
- Ne pas modifier les paramètres de protocole BLE sans tests matériels adaptés et documentation de la contrainte.
