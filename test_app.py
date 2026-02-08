#!/usr/bin/env python3
"""
Test suite for ST7 Calculator App
"""

import unittest
from app import add_numbers, app

class TestCalculator(unittest.TestCase):
    """Test cases for calculator functionality."""
    
    def setUp(self):
        """Set up test client."""
        self.app = app.test_client()
        self.app.testing = True
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        result = add_numbers(5, 3)
        self.assertEqual(result, 8.0)
    
    def test_add_negative_numbers(self):
        """Test addition of negative numbers."""
        result = add_numbers(-5, -3)
        self.assertEqual(result, -8.0)
    
    def test_add_mixed_numbers(self):
        """Test addition of positive and negative numbers."""
        result = add_numbers(10, -3)
        self.assertEqual(result, 7.0)
    
    def test_add_decimals(self):
        """Test addition of decimal numbers."""
        result = add_numbers(3.5, 2.7)
        self.assertAlmostEqual(result, 6.2, places=1)
    
    def test_add_zero(self):
        """Test addition with zero."""
        result = add_numbers(5, 0)
        self.assertEqual(result, 5.0)
    
    def test_home_page(self):
        """Test home page loads."""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'ST7 Calculator', response.data)
    
    def test_health_endpoint(self):
        """Test health check endpoint."""
        response = self.app.get('/health')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'healthy', response.data)
    
    def test_form_submission(self):
        """Test form submission."""
        response = self.app.post('/', data={'num1': '10', 'num2': '20'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'30', response.data)

if __name__ == '__main__':
    unittest.main()
