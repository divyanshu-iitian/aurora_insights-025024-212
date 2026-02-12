import unittest
from api.routes import app  # Adjust the import as necessary

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_homepage(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to Aurora Insights', response.data)

    def test_data_processing_endpoint(self):
        response = self.app.post('/process/data', json={'data': 'some_data'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Data processing successful', response.data)

    def test_visualization_endpoint(self):
        response = self.app.get('/visualize/data')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Data visualization generated', response.data)

    def test_analytics_endpoint(self):
        response = self.app.post('/analyze/data', json={'data': 'some_data'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Analysis successful', response.data)

if __name__ == '__main__':
    unittest.main()