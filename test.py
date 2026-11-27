import unittest
from app import app

class Test(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_response(self):
        self.assertEqual(self.client.get('/').status_code, 200)

    def test_add(self):
        response = self.client.post('/', data={"num1": 1, "num2": 1,"operation": "+"})
        response_text = response.data.decode()
        self.assertIn('2', response_text)

    def test_zero(self):
        response = self.client.post('/', data={"num1": 1, "num2": 0, "operation": "/"})
        response_text = response.data.decode()
        self.assertIn('Делить на ноль нельзя', response_text)