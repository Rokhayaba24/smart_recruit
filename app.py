
from flask import Flask, app
from flask_migrate import Migrate
from flask_marshmallow import Marshmallow
from models import db
from dotenv import load_dotenv
import os


# charger les variables d'environnement à partir du fichier .env
load_dotenv()

migrate = Migrate()
ma = Marshmallow()

def create_app():

    app = Flask(__name__)

    # Configuration de l'application à partir des variables d'environnement
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev_secret')

    # Initialisation des extensions avec l'application
    db.init_app(app)
    migrate.init_app(app, db)
    ma.init_app(app)

    # Importer et enregistrer les blueprints depuis routes
    from routes.candidats import candidats_bp
    from routes.offers import offers_bp
    from routes.applications import applications_bp
    from routes.analyze import analyze_bp

    app.register_blueprint(candidats_bp)
    app.register_blueprint(offers_bp)
    app.register_blueprint(applications_bp)
    app.register_blueprint(analyze_bp)

    with app.app_context():
        db.create_all()

    # gestion des erreurs personnalisée
    from utils.error_handlers import register_error_handlers
    register_error_handlers(app)

    return app


# point d'entrée de l'application
if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)