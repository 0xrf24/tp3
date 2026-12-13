"""Tests de l'exercice 2 : bibliothèque."""
import io
import unittest
from contextlib import redirect_stdout

from bibliotheque import Bibliotheque, Document, Livre, Magazine


def capturer(fonction):
    """Retourne le texte affiché par la fonction."""
    sortie = io.StringIO()
    with redirect_stdout(sortie):
        fonction()
    return sortie.getvalue()


class TestDocuments(unittest.TestCase):
    def test_afficher_document(self):
        document = Document("Guide", 2020)
        self.assertEqual(capturer(document.afficher), "Guide (2020)\n")

    def test_afficher_livre(self):
        livre = Livre("1984", 1949, "George Orwell")
        self.assertEqual(
            capturer(livre.afficher), "Livre: 1984 par George Orwell (1949)\n"
        )

    def test_afficher_magazine(self):
        magazine = Magazine("Science & Vie", 2023, 456)
        self.assertEqual(
            capturer(magazine.afficher),
            "Magazine: Science & Vie No. 456 (2023)\n",
        )

    def test_titre_vide(self):
        with self.assertRaises(ValueError):
            Document("", 2020)


class TestBibliotheque(unittest.TestCase):
    def setUp(self):
        self.bibliotheque = Bibliotheque()
        self.livre = Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry")
        self.magazine = Magazine("Science & Vie", 2023, 456)
        self.bibliotheque.ajouter(self.livre)
        self.bibliotheque.ajouter(self.magazine)

    def test_ajouter(self):
        self.assertEqual(self.bibliotheque.documents, [self.livre, self.magazine])

    def test_ajouter_objet_invalide(self):
        with self.assertRaises(TypeError):
            self.bibliotheque.ajouter("pas un document")

    def test_rechercher_sans_tenir_compte_de_la_casse(self):
        self.assertIs(self.bibliotheque.rechercher("le petit PRINCE"), self.livre)

    def test_rechercher_introuvable(self):
        self.assertIsNone(self.bibliotheque.rechercher("Inconnu"))

    def test_afficher_tous(self):
        self.assertEqual(
            capturer(self.bibliotheque.afficher_tous),
            "Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)\n"
            "Magazine: Science & Vie No. 456 (2023)\n",
        )


if __name__ == "__main__":
    unittest.main()
