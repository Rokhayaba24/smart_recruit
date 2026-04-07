from datetime import datetime
from models import db

class Candidat(db.Model):
    """Modèle pour représenter un candidat."""
    
    __tablename__ = 'candidats'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    bio = db.Column(db.Text, nullable=False)
    diplome = db.Column(db.String(255), nullable=False)
    date_creation = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Relations
    candidatures = db.relationship('Candidature', backref='candidat_main', lazy=True, cascade='all, delete-orphan') # Relation avec les candidatures
    
    def __repr__(self):
        return f'<Candidat {self.nom}>'
