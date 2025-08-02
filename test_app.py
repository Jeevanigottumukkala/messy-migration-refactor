import unittest
import json
from app import app

class UserApiTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_check(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_create_user_missing_fields(self):
        response = self.client.post('/users', data=json.dumps({"name": "Test"}), content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_create_and_get_user(self):
        # Create user
        user_data = {"name": "Test", "email": "test@example.com", "password": "pass"}
        response = self.client.post('/users', data=json.dumps(user_data), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        user_id = response.get_json().get('user_id')
        # Get user
        response = self.client.get(f'/user/{user_id}')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['name'], "Test")

    def test_login(self):
        # Create user
        user_data = {"name": "LoginUser", "email": "login@example.com", "password": "loginpass"}
        self.client.post('/users', data=json.dumps(user_data), content_type='application/json')
        # Login
        login_data = {"email": "login@example.com", "password": "loginpass"}
        response = self.client.post('/login', data=json.dumps(login_data), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['status'], "success")

if __name__ == '__main__':
    unittest.main()
