"""
Exercice 09 — Les enregistrements
Notions : champs regroupés, liste d'enregistrements, tri

Énoncé
------
Un élève est décrit par un nom et une liste de notes. Écrire :
1. un type d'enregistrement pour représenter un élève ;
2. une fonction qui calcule sa moyenne ;
3. une procédure qui affiche la liste des élèves triée par moyenne décroissante ;
4. une fonction qui renvoie le nom du meilleur élève.

En algorithmique, un enregistrement regroupe des champs de types différents
sous un seul nom. En Python, on utilise une classe simple ou un dataclass.
"""

from dataclasses import dataclass, field


@dataclass
class Eleve:
    nom: str
    notes: list = field(default_factory=list)

    def moyenne(self) -> float:
        """Moyenne des notes de l'élève."""
        if len(self.notes) == 0:
            return 0.0
        total = 0
        for note in self.notes:
            total = total + note
        return total / len(self.notes)


def trier_par_moyenne(eleves: list) -> None:
    """Procédure : trie la liste sur place, de la meilleure à la moins bonne."""
    for i in range(1, len(eleves)):
        courant = eleves[i]
        j = i - 1
        while j >= 0 and eleves[j].moyenne() < courant.moyenne():
            eleves[j + 1] = eleves[j]
            j = j - 1
        eleves[j + 1] = courant


def meilleur(eleves: list) -> str:
    """Renvoie le nom de l'élève qui a la meilleure moyenne."""
    meilleur_eleve = eleves[0]
    for eleve in eleves[1:]:
        if eleve.moyenne() > meilleur_eleve.moyenne():
            meilleur_eleve = eleve
    return meilleur_eleve.nom


if __name__ == "__main__":
    eleves = [
        Eleve("Amine", [12, 15, 9]),
        Eleve("Sarra", [17, 16, 18]),
        Eleve("Yassine", [8, 11, 13]),
        Eleve("Nour", [14, 14, 15]),
    ]

    print("moyennes :")
    for eleve in eleves:
        print(f"  {eleve.nom:<10} {eleve.moyenne():.2f}")

    print()
    trier_par_moyenne(eleves)
    print("classement :")
    for position, eleve in enumerate(eleves, start=1):
        print(f"  {position}. {eleve.nom:<10} {eleve.moyenne():.2f}")

    print()
    print("meilleur élève :", meilleur(eleves))

# Sortie attendue
# moyennes :
#   Amine      12.00
#   Sarra      17.00
#   Yassine    10.67
#   Nour       14.33
#
# classement :
#   1. Sarra      17.00
#   2. Nour       14.33
#   3. Amine      12.00
#   4. Yassine    10.67
#
# meilleur élève : Sarra
