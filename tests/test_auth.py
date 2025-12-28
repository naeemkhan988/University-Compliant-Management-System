import unittest
from app import app
from models import User

class AuthTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    def test_login_page(self):
        response = self.client.get('/login')
        self.assertEqual(response.status_code, 200)

    def test_register_user(self):
        response = self.client.post('/register', data={
            'email': 'test@example.com',
            'password': 'Test123',
            'confirm_password': 'Test123'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()