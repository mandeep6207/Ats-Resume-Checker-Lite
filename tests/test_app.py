"""Integration tests for Flask application"""
import unittest
from app import app


class TestFlaskAPI(unittest.TestCase):
    """Test cases for Flask API endpoints"""
    
    def setUp(self):
        """Set up test client"""
        self.app = app
        self.client = self.app.test_client()
    
    def test_index_route(self):
        """Test main index route"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Smart Resume Score Analyzer', response.data)
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = self.client.get('/api/health')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'ok')
    
    def test_analyze_empty_input(self):
        """Test analyze endpoint with empty input"""
        response = self.client.post('/api/analyze', data={'resume_text': ''})
        self.assertEqual(response.status_code, 400)
    
    def test_analyze_short_input(self):
        """Test analyze endpoint with too short input"""
        response = self.client.post('/api/analyze', data={'resume_text': 'short'})
        self.assertEqual(response.status_code, 400)
    
    def test_analyze_valid_input(self):
        """Test analyze endpoint with valid input"""
        response = self.client.post('/api/analyze', data={
            'resume_text': 'Education: BS Computer Science. Skills: Python, SQL. Experience: Senior Developer'
        })
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn('score', data)
        self.assertIn('sections', data)
    
    def test_404_error(self):
        """Test 404 error handling"""
        response = self.client.get('/nonexistent')
        self.assertEqual(response.status_code, 404)
    
    def test_security_headers(self):
        """Test security headers in response"""
        response = self.client.get('/api/health')
        self.assertIn('X-Content-Type-Options', response.headers)
        self.assertEqual(response.headers['X-Content-Type-Options'], 'nosniff')


if __name__ == '__main__':
    unittest.main()
