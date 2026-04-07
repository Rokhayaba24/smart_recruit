from app import db
from datetime import datetime
from models import db


class OffreEmploi(db.Model):
    """Modèle pour représenter une offre d'emploi."""
    __tablename__ = 'offres_emploi'
    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date_publication = db.Column(db.DateTime, default=datetime.utcnow)
    salaire = db.Column(db.Float, nullable=True)
    competences = db.Column(db.JSON, nullable=False)  # Stocker les compétences requises sous forme de liste JSON
    candidatures = db.relationship('Candidature', backref='offre_emploi_ref', lazy=True)
    def __repr__(self):
        return f'<OffreEmploi {self.titre} - ID {self.id}>'
