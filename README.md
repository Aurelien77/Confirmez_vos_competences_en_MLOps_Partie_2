# Scoring Home Credit

Application de scoring de crédit (prédiction du risque de défaut) basée sur un modèle LightGBM.

**Version déployée :** [https://scoring.1dream.art/ui](https://scoring.1dream.art/ui)

---

## Prérequis

- Python 3.11+
- Docker et Docker Compose (recommandé)
- Les fichiers du modèle et des données :
  - `learning_models/modele_lgbm.pkl`
  - `df_home_credit.pkl`

---

## Installation et démarrage

### Option 1 : Avec Docker (recommandé)

1. Cloner le dépôt et se placer à la racine du projet.

2. Lancer l’application :

```bash
docker compose -f devops/docker-compose.yml up --build
```

3. Ouvrir dans le navigateur :

- Interface : http://localhost:8000/ui
- Documentation API : http://localhost:8000/docs

---

### Option 2 : Sans Docker (développement local)

1. Créer et activer un environnement virtuel :

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate
```

2. Installer les dépendances :

```bash
pip install -r api/backend/requirements.txt
```

3. Démarrer l’API :

```bash
uvicorn api.backend.main:app --reload
```

4. Ouvrir dans le navigateur :

- Interface : http://localhost:8000/ui
- Documentation API : http://localhost:8000/docs

---

## Utilisation

1. Créer un compte ou se connecter.
2. Entrer un `client_id` (ex. `100002`) ou des features.
3. Obtenir la probabilité de défaut et le niveau de risque.

---

## Structure du projet

```
.
├── api/
│   ├── backend/          # API FastAPI
│   └── frontend/         # Interface HTML
├── devops/               # Docker et déploiement
├── learning_models/      # Modèle entraîné
└── df_home_credit.pkl    # Données (optionnel)
```

---

## Tests

```bash
pytest api/backend/ -v
```
