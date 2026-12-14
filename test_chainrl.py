# test_chainrl.py
"""
Tests for ChainRL module.
"""

import unittest
from chainrl import ChainRL

class TestChainRL(unittest.TestCase):
    """Test cases for ChainRL class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainRL()
        self.assertIsInstance(instance, ChainRL)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainRL()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
