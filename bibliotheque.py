class Document:
    """Classe de base pour un document de bibliothèque."""

    def __init__(self, titre, annee):
        if not titre:
            raise ValueError("Le titre ne peut pas être vide.")
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")


class Livre(Document):
    """Document de type livre."""

    def __init__(self, titre, annee, auteur):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")


class Magazine(Document):
    """Document de type magazine."""

    def __init__(self, titre, annee, numero):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")


class Bibliotheque:
    """Gère une collection de documents et permet la recherche par titre."""

    def __init__(self):
        self.documents = []

    def ajouter(self, document):
        if not isinstance(document, Document):
            raise TypeError("Seuls les objets Document peuvent être ajoutés.")
        self.documents.append(document)

    def rechercher(self, titre):
        """Retourne le document dont le titre correspond (insensible à la casse)."""
        for document in self.documents:
            if document.titre.casefold() == titre.casefold():
                return document
        return None

    def afficher_tous(self):
        for document in self.documents:
            document.afficher()


if __name__ == "__main__":
    bibliotheque = Bibliotheque()
    bibliotheque.ajouter(Livre("1984", 1949, "George Orwell"))
    bibliotheque.ajouter(Magazine("Science & Vie", 2023, 456))
    bibliotheque.ajouter(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))

    bibliotheque.afficher_tous()

    resultat = bibliotheque.rechercher("1984")
    if resultat:
        print("\nDocument trouvé :")
        resultat.afficher()
    else:
        print("\nDocument introuvable.")
