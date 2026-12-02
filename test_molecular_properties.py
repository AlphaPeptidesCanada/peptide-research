import unittest
from molecular_properties import composition, average_mass

class ReferenceMassTests(unittest.TestCase):
    def test_reference_formulas(self):
        self.assertAlmostEqual(average_mass("C62H98N16O22"), 1419.556, places=3)
        self.assertAlmostEqual(average_mass("C14H22CuN6O4"), 401.914, places=3)
        self.assertAlmostEqual(average_mass("C38H68N10O14"), 889.018, places=3)
    def test_copper_symbol(self):
        self.assertEqual(composition("CuH2O"), {"Cu": 1, "H": 2, "O": 1})
    def test_invalid_formulas(self):
        for formula in ("", "C0", "NaCl", "C2H5+", "Cu(OH)2", "C2H4.H2O"):
            with self.subTest(formula=formula):
                with self.assertRaises(ValueError):
                    average_mass(formula)

if __name__ == "__main__":
    unittest.main()
