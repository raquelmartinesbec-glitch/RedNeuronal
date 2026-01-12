from backend.app.models.database import db


class Interaccion(db.Model):
    """Modelo para interacciones y métricas"""
    __tablename__ = 'interaccion'

    id = db.Column(db.Integer, primary_key=True)
    evaluacion_id = db.Column(db.Integer, db.ForeignKey('evaluacion_htks.id'), nullable=False)

    # Datos principales para análisis
    puntaje_htks = db.Column(db.Integer)
    inhibicion = db.Column(db.String(50))
    flexibilidad = db.Column(db.String(50))
    memoria_trabajo = db.Column(db.String(50))
    nivel_socioeconomico = db.Column(db.String(50))
    edad = db.Column(db.Integer)

    # Métricas calculadas / correlaciones
    correlacion_htks_memoria = db.Column(db.Float)
    correlacion_htks_flexibilidad = db.Column(db.Float)

    # Relación inversa
    evaluacion = db.relationship("EvaluacionHTKS", back_populates="interacciones")

    def __repr__(self):
        return f'<Interaccion {self.id} - Eval {self.evaluacion_id}>'
