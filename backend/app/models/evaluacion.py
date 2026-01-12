from backend.app.models.database import db


class EvaluacionHTKS(db.Model):
    """Modelo para evaluaciones HTKS"""
    __tablename__ = 'evaluacion_htks'

    id = db.Column(db.Integer, primary_key=True)
    edad = db.Column(db.Integer, nullable=False)  # años: 0-6
    genero = db.Column(db.String(10), nullable=False)  # 'Masculino', 'Femenino'
    gestacion = db.Column(db.String(20), nullable=False)  # '<8 meses', '8-9 meses'
    nivel_socioeconomico = db.Column(db.String(50), nullable=False)  # Bajo, Medio, Alto
    puntaje_htks = db.Column(db.Integer, nullable=False)  # puntaje obtenido

    # Relación uno-a-uno con Funciones Ejecutivas
    funciones_ejecutivas = db.relationship(
        "FuncionesEjecutivas",
        back_populates="evaluacion",
        uselist=False,
        cascade="all, delete-orphan"
    )

    # Relación uno-a-muchos con Interacciones
    interacciones = db.relationship(
        "Interaccion",
        back_populates="evaluacion",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f'<EvaluacionHTKS {self.id} - Edad {self.edad}>'
