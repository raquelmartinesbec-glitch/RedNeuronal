"""Tests para modelos de datos"""
import unittest
from backend.app import create_app
from backend.app.models import db, EvaluacionHTKS, FuncionesEjecutivas, User


class TestModelos(unittest.TestCase):
    """Tests para los modelos de la base de datos"""
    
    def setUp(self):
        """Configurar ambiente de testing"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()
    
    def tearDown(self):
        """Limpiar después de cada test"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()
    
    def test_crear_evaluacion(self):
        """Test crear evaluación HTKS"""
        evaluacion = EvaluacionHTKS(
            edad=4,
            genero="Masculino",
            gestacion="8-9 meses",
            nivel_socioeconomico="Medio",
            puntaje_htks=25
        )
        db.session.add(evaluacion)
        db.session.commit()
        
        self.assertIsNotNone(evaluacion.id)
        self.assertEqual(evaluacion.edad, 4)
        self.assertEqual(evaluacion.puntaje_htks, 25)
    
    def test_crear_funciones_ejecutivas(self):
        """Test crear funciones ejecutivas asociadas"""
        evaluacion = EvaluacionHTKS(
            edad=5,
            genero="Femenino",
            gestacion="8-9 meses",
            nivel_socioeconomico="Alto",
            puntaje_htks=30
        )
        db.session.add(evaluacion)
        db.session.commit()
        
        fe = FuncionesEjecutivas(
            evaluacion_id=evaluacion.id,
            inhibicion="Alta",
            flexibilidad="Media",
            memoria_trabajo="Muy alta"
        )
        db.session.add(fe)
        db.session.commit()
        
        self.assertEqual(evaluacion.funciones_ejecutivas.inhibicion, "Alta")
        self.assertEqual(fe.evaluacion.puntaje_htks, 30)
    
    def test_crear_usuario(self):
        """Test crear usuario y verificar password"""
        user = User(username="test_user")
        user.set_password("test_password")
        db.session.add(user)
        db.session.commit()
        
        self.assertTrue(user.check_password("test_password"))
        self.assertFalse(user.check_password("wrong_password"))
    
    def test_eliminar_evaluacion_cascada(self):
        """Test eliminación en cascada"""
        evaluacion = EvaluacionHTKS(
            edad=3,
            genero="Masculino",
            gestacion="<8 meses",
            nivel_socioeconomico="Bajo",
            puntaje_htks=15
        )
        db.session.add(evaluacion)
        db.session.commit()
        
        fe = FuncionesEjecutivas(
            evaluacion_id=evaluacion.id,
            inhibicion="Baja",
            flexibilidad="Baja",
            memoria_trabajo="Media"
        )
        db.session.add(fe)
        db.session.commit()
        
        eval_id = evaluacion.id
        db.session.delete(evaluacion)
        db.session.commit()
        
        # Verificar que la función ejecutiva también fue eliminada
        fe_eliminada = FuncionesEjecutivas.query.filter_by(evaluacion_id=eval_id).first()
        self.assertIsNone(fe_eliminada)


if __name__ == '__main__':
    unittest.main()
