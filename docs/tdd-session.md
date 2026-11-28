# Journal TDD — tests de caractérisation

> Session du 2026-11-28. Périmètre : tests sans modification du code applicatif.

## Comportements à caractériser

1. `config_manager.load_config` retourne des valeurs par défaut indépendantes si le fichier manque ou est invalide.
2. `config_manager.load_config` fusionne la configuration persistée aux valeurs par défaut.
3. `config_manager.save_config` écrit du JSON UTF-8 relisible.
4. `history_manager.load_history` gère un fichier absent/invalide et limite la liste à `MAX_ENTRIES`.
5. `history_manager.update_entry` met à jour une entrée en gardant ID, timestamp et position.
6. `history_manager.remove_entry` enlève l'entrée et son asset associé.

## Cycle et résultats

- État : tests écrits puis exécutés; 9 tests passent.
- Nature : tests de caractérisation de comportements existants; pas d'implémentation applicative prévue, donc aucun cycle rouge-vert sur le code produit.
- Environnement : pytest installé dans `.venv`, aucune dépendance runtime changée.
- Isolation : chemins temporaires `tmp_path`; aucun accès aux fichiers réels `config.json` et `history.json`.
- Suite de tests : `.venv/bin/python -m pytest -q`.

## Décisions

- Aucun test n'est artificiellement rendu rouge : la tâche est de documenter le comportement existant sans changer l'application.
- Les tests de `history_manager` substituent également le répertoire d'assets avant d'appeler les opérations d'historique.
