# GitHub Actions - Contrôle de Qualité de Code avec Configuration Pre-commit Subteno

Ce dépôt contient un workflow GitHub Actions pour exécuter des vérifications de qualité de code et des tests Odoo automatisés.

## Configuration des Variables d'Environnement et Secrets

### Variables d'Environnement (Environment Variables)

Ces variables doivent être configurées dans le fichier `.config.yml` à la racine du projet ou dans les **Variables** du repository GitHub (Settings > Secrets and variables > Actions > Variables):

| Variable | Description | Valeur d'exemple |
|----------|-------------|------------------|
| `PYTHON_VERSION` | Version de Python à utiliser pour l'environnement | `3.8`, `3.9`, `3.10`, `3.11`, `3.12`|
| `ODOO_VERSION` | Version d'Odoo (format: version + suffixe) | `160`, `170`, `180` |
| `ODOO_HASH` | Hash/référence spécifique de la version Odoo (utilise 'main' par défaut si non défini) | `main` ou hash commit |
| `IS_ENTERPRISE` | Indique si la version Odoo Enterprise est utilisée | `true` ou `false` |
| `PROJECT_NAME` | Nom du projet (utilisé pour les modules et DB) | `mon_projet` |

### Secrets GitHub

Ces secrets doivent être configurés dans les **Secrets** du repository GitHub (Settings > Secrets and variables > Actions > Secrets):

| Secret | Description |
|--------|-------------|
| `PRIVATE_REPO_TOKEN` | Token d'accès personnel GitHub pour accéder aux dépôts privés |
| `SSH_PRIVATE_KEY` | Clé SSH privée pour accéder au serveur de sauvegarde Borg |
| `BORG_PASSPHRASE` | Phrase de passe pour déchiffrer les sauvegardes Borg |

### Variables GitHub

Ces variables doivent être configurées dans les **Variables** du repository GitHub (Settings > Secrets and variables > Actions > Variables):

| Variable | Description | Valeur d'exemple |
|----------|-------------|------------------|
| `COVERAGE_PERCENT` | Pourcentage minimum de couverture de tests requis | `80` (défaut si non défini) |

## Fonctionnalités du Workflow

### Job 1: Vérifications Pre-commit et Code Quality
- Vérifications pre-commit avec configuration Subteno
- Détection des champs Odoo Studio (`x_studio_*`)
- Détection des instructions de debug Python (`pdb.set_trace()`)

### Job 2: Tests Odoo avec Base de Données et Sauvegarde
- Test de connection PostgreSQL
- Installation et initialisation d'Odoo
- Restauration depuis sauvegarde Borg
- Tests de couverture de code (si des tests existent)

## Déclencheurs du Workflow

Le workflow se déclenche automatiquement sur :
- **Pull Requests** : `opened`, `synchronize`, `reopened`
- **Push** : branches `main` et `master`

## Structure des Modules Attendue

```
modules/
├── customer/
│   └── [PROJECT_NAME]_profile/
│       ├── __manifest__.py
│       └── tests/ (optionnel, pour la couverture de tests)
└── extra/
```

## Serveurs de Sauvegarde Supportés

- **Serveur principal** : `borg.subteno-it.net`
- **Serveur MDLB** : `borg.mdlb.subteno.com` (pour les projets: ca, ecox, elto, simplyfeu)
