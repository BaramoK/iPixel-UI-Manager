# Cadrage du projet : iPixel-UI-Manager

> Cadrage rétrospectif fondé sur le dépôt et son README (état observé le 2026-11-28).
> Les décisions héritées décrivent le produit existant; ce document n'est pas une
> validation de nouvelles fonctionnalités.

## 1. Objectif (ce qu'on veut faire)

Fournir une application de bureau Windows qui contrôle des panneaux LED compatibles
pypixelcolor par Bluetooth LE. L'application permet notamment d'envoyer des images et
du texte, gérer les réglages et les slots et rejouer l'historique local.

## 2. Non-objectifs (ce qu'on ne fait pas)

- Cette tâche d'alignement ne modifie ni le comportement applicatif ni le protocole BLE.
- Ce dépôt n'est pas une application mobile ou un service hébergé.
- Le slot `100` n'est pas un slot de contenu utilisateur : il est réservé au contournement de sortie du mode horloge.

## 3. Utilisateurs cibles

| Utilisateur | Besoin principal | Contexte d'usage |
| --- | --- | --- |
| Utilisateur de panneau LED compatible | Envoyer et gérer du contenu sur son panneau | Application desktop sous Windows, connexion Bluetooth LE |
| Contributeur | Installer, tester et construire l'application | Environnement de développement Python |

## 4. Critères de succès

- [x] Le dépôt documente les points d'entrée, dépendances et commandes de vérification.
- [x] Les gestionnaires de configuration et d'historique sont couverts par des tests isolés.
- [x] Les règles Cline et les gabarits de contribution sont versionnés.
- [x] Les tests et la compilation Python passent sur l'environnement Linux de validation.
- [ ] Le fonctionnement BLE et le build Windows sont vérifiés sur Windows avec un panneau compatible.

## 5. Périmètre

**Inclus (itération actuelle)**

- Documentation d'orientation, cadrage rétrospectif et passation.
- Tests de caractérisation de `config_manager.py` et `history_manager.py`.
- Règles Cline, consignes de contribution et gabarits GitHub/Git.
- Mise à jour du README pour expliquer l'exécution des tests.

**Exclu (reporté)**

- Changement de code applicatif, de dépendances runtime ou du protocole BLE.
- Déploiement, CI, publication, commit et push.
- Tests d'interface graphique, tests matériels BLE et build Windows sur cette machine Linux.

## 6. Contraintes

- **Délai** : non spécifié.
- **Budget** : non spécifié.
- **Techniques** : application Python existante, Tkinter, `pypixelcolor`, `tkinterdnd2`, Pillow; environnement utilisateur cible Windows 10/11.
- **Non-fonctionnelles** : les tests ne doivent modifier aucune donnée utilisateur réelle; pas de modification applicative dans l'itération présente.

## 7. Moyens techniques (comment le dépôt fonctionne)

### Stack

| Couche | Choix | Justification | Alternatives écartées |
| --- | --- | --- | --- |
| Langage / interface | Python et Tkinter | Stack déjà utilisée par l'application desktop | Pas de remplacement envisagé |
| Communication panneau | `pypixelcolor` (BLE via bleak) | Couche de protocole existante | Pas de protocole alternatif dans ce travail |
| Stockage | Fichiers JSON locaux | Configuration et historique existants | Base de données hors périmètre |
| Tests | pytest, tests de caractérisation | Dépendance ajoutée seulement à l'environnement de développement | Pas d'introduction à `requirements.txt` runtime |

### Architecture

Application desktop modulaire : `app.py` démarre l'interface, `gui/` contient les onglets,
`led_client.py` encapsule la communication avec pypixelcolor, et les gestionnaires
séparés assurent la persistance JSON.

### Dépendances externes

- `pypixelcolor`, `bleak`, `tkinterdnd2`, Pillow et PyInstaller (dépendances produit/build indiquées dans le dépôt).
- pytest pour les tests de développement; pas une dépendance runtime.

### Outillage et CI

- Environnement virtuel Python `.venv`; tests par `python -m pytest -q`.
- Vérification syntaxique par `python -m compileall`.
- Aucune configuration CI ni linter n'a été relevé dans l'état observé du dépôt.

### Hébergement et déploiement

- Application desktop, build Windows par PyInstaller selon README et `.spec`.
- Distribution effective et procédure de publication non vérifiées dans cette tâche.

## 8. Risques

| Risque | Impact | Probabilité | Mitigation |
| --- | --- | --- | --- |
| Dépendances natives/ BLE non disponibles sur Linux | Moyen | Élevée | Limiter la validation locale à tests isolés et compileall; faire le test matériel sous Windows |
| Tests touchant config/historique de l'utilisateur | Élevé | Faible | Rediriger les chemins dans `tmp_path` et ne pas lancer l'application pendant les tests |
| Slot réservé utilisé comme contenu utilisateur | Élevé | Faible | Conserver l'avertissement et les contraintes du README |

## 9. Questions ouvertes

- Les commandes ci-dessus et la validation du README doivent-elles être étendues à une CI Windows ? (Aucune CI n'est présente dans l'état inspecté.)
- Le brief décrit un produit existant; toute évolution fonctionnelle future demande une validation distincte de son périmètre.

## 10. Validation

- [ ] Cadrage rétrospectif relu et validé par le demandeur.
