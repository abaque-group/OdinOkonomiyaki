# test_odinokonomiyaki.py
"""
Tests for OdinOkonomiyaki module.
"""

import unittest
from odinokonomiyaki import OdinOkonomiyaki

class TestOdinOkonomiyaki(unittest.TestCase):
    """Test cases for OdinOkonomiyaki class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OdinOkonomiyaki()
        self.assertIsInstance(instance, OdinOkonomiyaki)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OdinOkonomiyaki()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
