"""Tests de l'exercice 1 : employés."""
import unittest

from employes import Developpeur, Employe, Manager


class TestEmploye(unittest.TestCase):
    def test_salaire_total(self):
        self.assertEqual(Employe("Alice", 2000).salaire_total(), 2000)

    def test_affichage(self):
        self.assertEqual(str(Employe("Alice", 2000)), "Alice gagne 2000 €")

    def test_nom_vide(self):
        with self.assertRaises(ValueError):
            Employe("", 2000)

    def test_salaire_negatif(self):
        with self.assertRaises(ValueError):
            Employe("Alice", -1)


class TestManager(unittest.TestCase):
    def test_salaire_avec_prime(self):
        self.assertEqual(Manager("Bob", 2500, 800).salaire_total(), 3300)

    def test_prime_negative(self):
        with self.assertRaises(ValueError):
            Manager("Bob", 2500, -1)


class TestDeveloppeur(unittest.TestCase):
    def test_bonus_python_sans_tenir_compte_de_la_casse(self):
        for technologie in ("Python", "python", "PYTHON"):
            with self.subTest(technologie=technologie):
                dev = Developpeur("Charlie", 2200, technologie)
                self.assertEqual(dev.salaire_total(), 2700)

    def test_bonus_autre_technologie(self):
        self.assertEqual(Developpeur("Dina", 2200, "Java").salaire_total(), 2500)

    def test_technologie_vide(self):
        with self.assertRaises(ValueError):
            Developpeur("Charlie", 2200, "")


class TestPolymorphisme(unittest.TestCase):
    def test_meme_appel_resultats_differents(self):
        employes = [
            Employe("Alice", 2000),
            Manager("Bob", 2500, 800),
            Developpeur("Charlie", 2200, "Python"),
        ]
        self.assertEqual(
            [str(e) for e in employes],
            ["Alice gagne 2000 €", "Bob gagne 3300 €", "Charlie gagne 2700 €"],
        )


if __name__ == "__main__":
    unittest.main()
