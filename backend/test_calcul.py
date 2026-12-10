
import unittest

from calcul import calculer_discriminant, resoudre_equation


class TestCalcul(unittest.TestCase):

    def test_discriminant(self):
        self.assertEqual(calculer_discriminant(1, -3, 2), 1)

    def test_deux_solutions(self):
        resultat = resoudre_equation(1, -3, 2)
        self.assertEqual(resultat["delta"], 1)
        self.assertEqual(resultat["solutions"], [2.0, 1.0])

    def test_une_solution(self):
        resultat = resoudre_equation(1, 2, 1)
        self.assertEqual(resultat["delta"], 0)
        self.assertEqual(resultat["solutions"], [-1.0])

    def test_aucune_solution(self):
        resultat = resoudre_equation(1, 1, 1)
        self.assertEqual(resultat["delta"], -3)
        self.assertEqual(resultat["solutions"], [])

    def test_a_nul(self):
        with self.assertRaises(ValueError):
            resoudre_equation(0, 2, 1)

    def test_coefficient_invalide(self):
        with self.assertRaises(ValueError):
            resoudre_equation("abc", 2, 1)

    def test_coefficient_decimal(self):
        with self.assertRaises(ValueError):
            resoudre_equation(1.5, 2, 1)


if __name__ == "__main__":
    unittest.main()
