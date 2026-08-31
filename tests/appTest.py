import unittest

from app.app import app


class AppTest(unittest.TestCase):

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_print_health_check(self):
        response = self.app.get('/health-check')
        self.assertEqual(response.status_code, 200)
        self.assertIn("Hello, I'm Alive!", response.data.decode())

    def test_print_hello_success(self):
        response = self.app.get('/hello?name=Gustavo')
        self.assertEqual(response.status_code, 200)
        self.assertIn("Hello, Gustavo!", response.data.decode())

    def test_print_hello_error(self):
        response = self.app.get('/hello')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Nome não informado", response.data.decode())
