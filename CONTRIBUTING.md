# Contribuer

Merci de contribuer à iPixel-UI-Manager. L'application cible Windows et communique avec les panneaux LED via Bluetooth LE; vérifie `docs/repo-map.md` et le README avant de modifier ces zones.

## Environnement

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

Pour lancer l'application : `python app.py` (Windows avec les dépendances et le panneau accessibles).

## Tests et vérifications

```powershell
python -m pytest -q
python -m compileall -q app.py analyze_payload.py config_manager.py history_manager.py led_client.py gui assets tests
```

Les tests des gestionnaires de configuration et d'historique doivent garder leurs écritures dans `tmp_path`. N'exécute pas de test ou de commande qui modifie les données locales suivies `config.json` et `history.json`. Les tests BLE et le build PyInstaller doivent être vérifiés sur Windows; ils ne sont pas couverts par les tests unitaires.

## Branches et commits

- Pars d'une branche de travail dédiée : `feat/`, `fix/`, `docs/`, `test/` ou `chore/` selon l'intention.
- Fais des commits petits et cohérents, au format impératif `type(scope): message` sans point final.
- Le modèle de message est disponible dans `.gitmessage.txt`; pour l'utiliser localement : `git config commit.template .gitmessage.txt`.
- Vérifie `git status` et le diff avant commit. N'inclus ni secrets, ni environnement virtuel, ni caches/builds.
- Ne pousse pas une branche sans avoir vérifié les consignes de contribution et le dépôt distant.

## Pull requests

Utilise `.github/pull_request_template.md`. Décris le contexte, les changements et la manière de tester; signale explicitement les limites de validation matérielle ou Windows.
