from backend.app.models.database import db


class FuncionesEjecutivas(db.Model):
    """Modelo para funciones ejecutivas"""
    __tablename__ = 'funciones_ejecutivas'

    id = db.Column(db.Integer, primary_key=True)
    evaluacion_id = db.Column(db.Integer, db.ForeignKey('evaluacion_htks.id'), nullable=False)

    inhibicion = db.Column(db.String(50), nullable=False)       # "Baja", "Media", "Alta"
    flexibilidad = db.Column(db.String(50), nullable=False)     # "Baja", "Media", "Alta"
    memoria_trabajo = db.Column(db.String(50), nullable=False)  # "Muy baja", "Media", "Muy alta"

    # Relación inversa
    evaluacion = db.relationship("EvaluacionHTKS", back_populates="funciones_ejecutivas")

    def __repr__(self):
        return f'<FuncionesEjecutivas {self.id} - Eval {self.evaluacion_id}>'
