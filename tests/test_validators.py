"""Tests para validadores"""
import unittest
from backend.app.utils import ValidationError, validar_edad, validar_genero, validar_puntaje_htks, validar_evaluacion


class TestValidadores(unittest.TestCase):
    """Tests para funciones de validación"""
    
    def test_validar_edad_correcta(self):
        """Test validación de edad correcta"""
        self.assertEqual(validar_edad(3), 3)
        self.assertEqual(validar_edad(0), 0)
        self.assertEqual(validar_edad(6), 6)
    
    def test_validar_edad_incorrecta(self):
        """Test validación de edad incorrecta"""
        with self.assertRaises(ValidationError):
            validar_edad(-1)
        
        with self.assertRaises(ValidationError):
            validar_edad(7)
        
        with self.assertRaises(ValidationError):
            validar_edad("abc")
    
    def test_validar_genero_correcto(self):
        """Test validación de género correcto"""
        self.assertEqual(validar_genero("Masculino"), "Masculino")
        self.assertEqual(validar_genero("Femenino"), "Femenino")
    
    def test_validar_genero_incorrecto(self):
        """Test validación de género incorrecto"""
        with self.assertRaises(ValidationError):
            validar_genero("Otro")
    
    def test_validar_puntaje_correcto(self):
        """Test validación de puntaje correcto"""
        self.assertEqual(validar_puntaje_htks(20), 20)
        self.assertEqual(validar_puntaje_htks(0), 0)
        self.assertEqual(validar_puntaje_htks(40), 40)
    
    def test_validar_puntaje_incorrecto(self):
        """Test validación de puntaje incorrecto"""
        with self.assertRaises(ValidationError):
            validar_puntaje_htks(-5)
        
        with self.assertRaises(ValidationError):
            validar_puntaje_htks(50)
    
    def test_validar_evaluacion_completa(self):
        """Test validación de evaluación completa"""
        data = {
            'edad': 4,
            'genero': 'Masculino',
            'gestacion': '8-9 meses',
            'nivel_socioeconomico': 'Medio',
            'puntaje_htks': 25
        }
        self.assertTrue(validar_evaluacion(data))
    
    def test_validar_evaluacion_incompleta(self):
        """Test validación de evaluación incompleta"""
        data = {
            'edad': 10,  # Edad inválida
            'genero': 'Masculino',
            'gestacion': '8-9 meses',
            'nivel_socioeconomico': 'Medio',
            'puntaje_htks': 25
        }
        with self.assertRaises(ValidationError):
            validar_evaluacion(data)


if __name__ == '__main__':
    unittest.main()
