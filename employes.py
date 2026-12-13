class Employe:
    """Classe de base représentant un employé."""

    def __init__(self, nom, salaire_base):
        if not nom:
            raise ValueError("Le nom ne peut pas être vide.")
        if salaire_base < 0:
            raise ValueError("Le salaire de base ne peut pas être négatif.")

        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        """Retourne le salaire de base."""
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total():g} €"


class Manager(Employe):
    """Employé spécialisé qui reçoit une prime."""

    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        if prime < 0:
            raise ValueError("La prime ne peut pas être négative.")
        self.prime = prime

    def salaire_total(self):
        return self.salaire_base + self.prime


class Developpeur(Employe):
    """Employé spécialisé avec un bonus selon sa technologie."""

    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        if not technologie:
            raise ValueError("La technologie ne peut pas être vide.")
        self.technologie = technologie

    def salaire_total(self):
        bonus = 500 if self.technologie.lower() == "python" else 300
        return self.salaire_base + bonus


if __name__ == "__main__":
    employes = [
        Employe("Alice", 2000),
        Manager("Bob", 2500, 800),
        Developpeur("Charlie", 2200, "Python"),
    ]

    for personne in employes:
        print(personne)
