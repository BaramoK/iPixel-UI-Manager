# Passation — Alignement du dépôt avec les skills

> Mis à jour : 2026-11-28

## Objectif

Ajouter documentation, tests de caractérisation, règles Cline et gabarits Git au dépôt sans changer le code applicatif.

## État

- Documentation, règles, gabarits GitHub et README ajoutés.
- Tests de caractérisation isolés pour la configuration et l'historique.
- Validation Linux : **9 tests passés** et compilation Python réussie.
- Branche intégrée en fast-forward dans `main`; branche locale `chore/skills-alignment` supprimée.
- Aucun code applicatif ni donnée utilisateur modifié.

## Fichiers concernés

- `tests/` — tests de caractérisation isolés avec chemins temporaires.
- `docs/` — carte, cadrage rétrospectif, journal TDD et cette passation.
- `.clinerules/`, `.github/`, fichiers racine — règles de contribution et modèles.
- `README.md` — commandes de test pour contributeurs.

## Décisions et protections

- Les tests de gestion de configuration/historique redirigent les chemins vers `tmp_path`.
- pytest est une dépendance de développement distincte des dépendances de l'application.
- Le comportement applicatif, le protocole BLE et la contrainte du slot `100` restent inchangés.

## Vérifications effectuées

- `.venv/bin/python -m pytest -q` : 9 tests passés.
- `.venv/bin/python -m compileall -q app.py analyze_payload.py config_manager.py history_manager.py led_client.py gui assets tests` : réussi.
- `git diff --check` : aucune erreur d'espacement.

## Limites et suivi

- Le fonctionnement BLE et le build PyInstaller restent à vérifier sur Windows avec le matériel et les dépendances requis.
- Le cadrage décrit rétrospectivement le produit existant; il ne valide pas de nouvelle fonctionnalité.
