"""
Exercice 11 — Le tri par insertion
Notions : décalages, comparaisons, comptage

Énoncé
------
1. Écrire une procédure qui trie un tableau par insertion, en place.
2. Compter le nombre de comparaisons et le nombre de décalages.
3. Afficher le tableau après chaque insertion pour voir la partie déjà triée
   grandir.

Principe : on prend l'élément d'indice i, et on le fait remonter vers la
gauche tant que l'élément précédent est plus grand. La partie gauche du
tableau est triée à chaque étape.
"""


def tri_insertion(tableau: list) -> tuple:
    """Trie le tableau en place et renvoie (comparaisons, décalages)."""
    comparaisons = 0
    decalages = 0

    for i in range(1, len(tableau)):
        courant = tableau[i]
        j = i - 1
        while j >= 0:
            comparaisons = comparaisons + 1
            if tableau[j] > courant:
                tableau[j + 1] = tableau[j]
                decalages = decalages + 1
                j = j - 1
            else:
                break
        tableau[j + 1] = courant
        print(f"  après l'insertion de {courant} : {tableau}")

    return comparaisons, decalages


if __name__ == "__main__":
    tableau = [9, 3, 7, 1, 8]
    print("tableau de départ :", tableau)
    print("étapes :")

    comparaisons, decalages = tri_insertion(tableau)

    print()
    print("tableau trié :", tableau)
    print("comparaisons :", comparaisons)
    print("décalages    :", decalages)

# Sortie attendue
# tableau de départ : [9, 3, 7, 1, 8]
# étapes :
#   après l'insertion de 3 : [3, 9, 7, 1, 8]
#   après l'insertion de 7 : [3, 7, 9, 1, 8]
#   après l'insertion de 1 : [1, 3, 7, 9, 8]
#   après l'insertion de 8 : [1, 3, 7, 8, 9]
#
# tableau trié : [1, 3, 7, 8, 9]
# comparaisons : 8
# décalages    : 6
