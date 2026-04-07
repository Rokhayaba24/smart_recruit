# SMART_RECRUIT

SMART_RECRUIT est une application web développée avec Flask permettant de gérer le recrutement, les offres d'emploi, les candidats et les candidatures. Elle intègre également une analyse intelligente de la compatibilité entre un candidat et une offre via l'API Gemini.

## Fonctionnalités principales

- Gestion des candidats (ajout, listing)
- Gestion des offres d'emploi (création, listing)
- Gestion des candidatures (postuler à une offre)
- Analyse de compatibilité entre un candidat et une offre (IA)

## Installation

1. Clonez le dépôt et placez-vous dans le dossier :
	```bash
	git clone <repo_url>
	cd SMART_RECRUIT
	```
2. Créez un environnement virtuel et activez-le :
	```bash
	python -m venv venv
	# Sous Windows
	venv\Scripts\activate
	# Sous Linux/Mac
	source venv/bin/activate
	```
3. Installez les dépendances :
	```bash
	pip install -r requirements.txt
	```
4. Configurez les variables d'environnement dans un fichier `.env` :
	```env
	DATABASE_URL=postgresql://user:password@localhost/dbname
	SECRET_KEY=your_secret_key
	GEMINI_API_KEY=your_gemini_api_key
	```
5. Initialisez la base de données :
	```bash
	flask db upgrade
	```
6. Lancez l'application :
	```bash
	flask run
	```

## Structure du projet

```
app.py                # Point d'entrée principal
config.py             # Configuration Flask
models/               # Modèles SQLAlchemy
routes/               # Blueprints Flask (API REST)
schemas/              # Schémas Marshmallow
services/             # Services (IA, etc.)
utils/                # Utilitaires
requirements.txt      # Dépendances Python
```

## Endpoints principaux

### Candidats
- `GET /candidats` : Liste tous les candidats
- `POST /candidates` : Ajoute un candidat

### Offres d'emploi
- `POST /offers` : Crée une offre
- `GET /offers/<offer_id>/candidates` : Liste les candidats pour une offre

### Candidatures
- `POST /apply` : Un candidat postule à une offre

### Analyse IA
- `POST /offers/<offer_id>/analyze-match` : Analyse la compatibilité entre une offre et un candidat (nécessite le champ `bio` dans le body)

## Auteur

Projet développé par ROKHAYA BA