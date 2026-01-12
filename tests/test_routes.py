"""Tests para rutas de la aplicación"""
import unittest
from backend.app import create_app
from backend.app.models import db, User


class TestRutas(unittest.TestCase):
    """Tests para rutas de la aplicación"""
    
    def setUp(self):
        """Configurar ambiente de testing"""
        self.app = create_app()
        self.app.config['TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.app.config['WTF_CSRF_ENABLED'] = False
        self.client = self.app.test_client()
        
        with self.app.app_context():
            db.create_all()
            # Crear usuario de prueba
            user = User(username="test")
            user.set_password("test")
            db.session.add(user)
            db.session.commit()
    
    def tearDown(self):
        """Limpiar después de cada test"""
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
    
    def login(self):
        """Helper para hacer login"""
        return self.client.post('/login', data={
            'username': 'test',
            'password': 'test'
        }, follow_redirects=True)
    
    def test_login_exitoso(self):
        """Test login exitoso"""
        response = self.login()
        self.assertEqual(response.status_code, 200)
    
    def test_login_fallido(self):
        """Test login fallido"""
        response = self.client.post('/login', data={
            'username': 'wrong',
            'password': 'wrong'
        })
        self.assertIn(b'incorrectos', response.data)
    
    def test_acceso_index_sin_login(self):
        """Test acceso a index sin autenticación"""
        response = self.client.get('/')
        # Debe redirigir al login
        self.assertEqual(response.status_code, 302)
    
    def test_acceso_index_con_login(self):
        """Test acceso a index con autenticación"""
        self.login()
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_logout(self):
        """Test cerrar sesión"""
        self.login()
        response = self.client.get('/logout', follow_redirects=True)
        self.assertEqual(response.status_code, 200)


if __name__ == '__main__':
    unittest.main()
