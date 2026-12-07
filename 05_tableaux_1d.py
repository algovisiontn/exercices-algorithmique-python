"""
Exercice 05 — Les tableaux à une dimension
Notions : parcours, maximum, moyenne, recherche

Énoncé
------
Soit un tableau de notes entières. Écrire :
1. une fonction qui renvoie le maximum et sa position ;
2. une fonction qui renvoie la moyenne du tableau ;
3. une fonction qui cherche une valeur et renvoie sa position, ou -1 si elle
   est absente.

Attention à la position : en algorithmique tunisien, les tableaux commencent à
l'indice 1, en Python à l'indice 0. Ici, la position renvoyée est celle du
tableau Python, et on affiche la position « algorithmique » en ajoutant 1.
"""


def maximum(tableau: list) -> tuple:
    """Renvoie (valeur maximale, position dans le tableau Python)."""
    valeur_max = tableau[0]
    position = 0
    for i in range(1, len(tableau)):
        if tableau[i] > valeur_max:
            valeur_max = tableau[i]
            position = i
    return valeur_max, position


def moyenne(tableau: list) -> float:
    """Renvoie la moyenne des valeurs."""
    if len(tableau) == 0:
        return 0.0
    total = 0
    for valeur in tableau:
        total = total + valeur
    return total / len(tableau)


def recherche(tableau: list, cible: int) -> int:
    """Renvoie la position de cible, ou -1 si absente."""
    for i in range(len(tableau)):
        if tableau[i] == cible:
            return i
    return -1


if __name__ == "__main__":
    notes = [12, 8, 17, 5, 14, 17, 9]

    valeur, position = maximum(notes)
    print(f"notes : {notes}")
    print(f"maximum : {valeur} à la position {position + 1}")

    print(f"moyenne : {moyenne(notes):.2f}")

    for cible in (17, 5, 20):
        position = recherche(notes, cible)
        if position == -1:
            print(f"{cible} est absent du tableau")
        else:
            print(f"{cible} trouvé à la position {position + 1}")

# Sortie attendue
# notes : [12, 8, 17, 5, 14, 17, 9]
# maximum : 17 à la position 3
# moyenne : 11.71
# 17 trouvé à la position 3
# 5 trouvé à la position 4
# 20 est absent du tableau
