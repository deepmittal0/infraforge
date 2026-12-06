import unittest
from drift import compare
class TestDrift(unittest.TestCase):
    def test_missing(self): self.assertEqual(compare({"web":3},{"web":2})[0]["delta"],-1)
    def test_extra(self): self.assertEqual(compare({},{"web":2})[0]["delta"],2)
    def test_equal(self): self.assertEqual(compare({"web":2},{"web":2})[0]["delta"],0)
    def test_empty(self): self.assertEqual(compare({},{}),[])
    def test_removed(self): self.assertEqual(compare({"web":2},{})[0]["delta"],-2)
    def test_invalid(self):
        with self.assertRaises(ValueError): compare({"web":-1},{})
