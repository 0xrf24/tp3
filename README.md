# TP 3 — Héritage et Polymorphisme en Python

Deux exercices de **Programmation Orientée Objet** sur l'**héritage** : une classe de base,
des classes dérivées qui la spécialisent, et un traitement uniforme de tous les objets.

## Objectifs

- Définir une **classe de base** et des **classes dérivées**
- Appeler le constructeur parent avec `super().__init__(...)`
- **Redéfinir** une méthode dans une sous-classe (`salaire_total()`, `afficher()`)
- Exploiter le **polymorphisme** : un même appel, un comportement différent selon le type de l'objet
- Valider les données dans les constructeurs

## Prérequis

- Python **3.8 ou supérieur**
- Aucune bibliothèque externe (uniquement la bibliothèque standard)

## Contenu du dépôt

| Fichier | Thème | Classes |
|---------|-------|---------|
| `employes.py` | Calcul de salaires | `Employe`, `Manager`, `Developpeur` |
| `bibliotheque.py` | Gestion d'une bibliothèque | `Document`, `Livre`, `Magazine`, `Bibliotheque` |
| `tests/` | Tests automatisés | `test_employes.py`, `test_bibliotheque.py` |

Les deux exercices sont indépendants.

## Utilisation

```bash
git clone https://github.com/0xrf24/tp3.git
cd tp3

python employes.py
python bibliotheque.py
```

## Tests

Depuis la racine du projet :

```bash
python -m unittest -v
```

Les tests vérifient les calculs de salaire, les validations, le polymorphisme,
l'affichage des documents et la recherche dans la bibliothèque.

## Exercice 1 — Employés (`employes.py`)

**Hiérarchie :**
```
Employe
 ├── Manager        (salaire de base + prime)
 └── Developpeur    (salaire de base + bonus selon la technologie)
```

- `Employe` : `nom`, `salaire_base`, méthode `salaire_total()` (retourne le salaire de base) et `__str__`
- `Manager` : ajoute une **prime** ; `salaire_total()` = salaire de base + prime
- `Developpeur` : ajoute une **technologie** ; le bonus est de **500 €** pour Python, **300 €** pour les autres
- Validations : nom non vide, salaire et prime non négatifs, technologie non vide

**Résultat attendu :**
```
Alice gagne 2000 €
Bob gagne 3300 €
Charlie gagne 2700 €
```

**Polymorphisme :** la boucle `for personne in employes: print(personne)` fonctionne pour les trois types.
`__str__` appelle `salaire_total()`, qui renvoie la bonne valeur selon la sous-classe.

## Exercice 2 — Bibliothèque (`bibliotheque.py`)

**Hiérarchie :**
```
Document
 ├── Livre      (+ auteur)
 └── Magazine   (+ numéro)

Bibliotheque  ──contient──>  des Document
```

- `Document` : `titre`, `annee`, méthode `afficher()` ; le titre ne peut pas être vide
- `Livre` et `Magazine` : redéfinissent `afficher()` avec leur propre format
- `Bibliotheque` :
  - `ajouter(document)` : refuse tout objet qui n'est pas un `Document` (`TypeError`)
  - `rechercher(titre)` : recherche par titre, **insensible à la casse** ; retourne `None` si introuvable
  - `afficher_tous()` : affiche chaque document avec son propre format

**Résultat attendu :**
```
Livre: 1984 par George Orwell (1949)
Magazine: Science & Vie No. 456 (2023)
Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)

Document trouvé :
Livre: 1984 par George Orwell (1949)
```

## Notions à retenir

| Notion | Idée |
|--------|------|
| Héritage | `class Manager(Employe)` : `Manager` reprend les attributs et méthodes d'`Employe` |
| `super().__init__()` | Initialise la partie héritée avant d'ajouter les attributs propres |
| Redéfinition | Une sous-classe remplace une méthode du parent (`salaire_total`, `afficher`) |
| Polymorphisme | `document.afficher()` ou `personne.salaire_total()` donne le bon résultat sans tester le type |
| Relation « est un » | Un `Manager` est un `Employe` ; un `Livre` est un `Document` |
