"""
Exercice 12 — La recherche dichotomique
Notions : fenêtre de recherche, invariant, boucle Tant que

Énoncé
------
Soit un tableau TRIÉ par ordre croissant. Écrire une fonction qui cherche une
valeur en divisant l'intervalle de recherche par deux à chaque étape, et qui
renvoie la position trouvée ou -1.

1. Afficher à chaque tour les bornes gauche et droite, et le milieu.
2. Compter le nombre de comparaisons.
3. Comparer avec une recherche simple sur le même tableau.

L'idée à retenir : gauche est le premier indice qui peut encore contenir la
valeur, droite est le dernier. La boucle continue tant que cette fenêtre n'est
pas vide, c'est-à-dire tant que gauche <= droite.
"""


def recherche_dichotomique(tableau: list, cible: int) -> tuple:
    """Renvoie (position, nombre de comparaisons)."""
    gauche = 0
    droite = len(tableau) - 1
    comparaisons = 0

    while gauche <= droite:
        milieu = (gauche + droite) // 2
        comparaisons = comparaisons + 1
        print(f"  gauche={gauche} droite={droite} milieu={milieu} valeur={tableau[milieu]}")

        if tableau[milieu] == cible:
            return milieu, comparaisons
        elif tableau[milieu] < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1

    return -1, comparaisons


def recherche_simple(tableau: list, cible: int) -> tuple:
    """Recherche élément par élément, pour comparaison."""
    comparaisons = 0
    for i in range(len(tableau)):
        comparaisons = comparaisons + 1
        if tableau[i] == cible:
            return i, comparaisons
    return -1, comparaisons


if __name__ == "__main__":
    tableau = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    print("tableau trié :", tableau)
    print()

    for cible in (23, 91, 4):
        print(f"recherche de {cible} :")
        position, comparaisons = recherche_dichotomique(tableau, cible)
        if position == -1:
            print(f"  absent, en {comparaisons} comparaisons")
        else:
            print(f"  trouvé à la position {position}, en {comparaisons} comparaisons")
        print()

    print("même recherche, élément par élément :")
    for cible in (23, 91, 4):
        position, comparaisons = recherche_simple(tableau, cible)
        print(f"  {cible} : position {position}, {comparaisons} comparaisons")

# Sortie attendue
# tableau trié : [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
#
# recherche de 23 :
#   gauche=0 droite=9 milieu=4 valeur=16
#   gauche=5 droite=9 milieu=7 valeur=56
#   gauche=5 droite=6 milieu=5 valeur=23
#   trouvé à la position 5, en 3 comparaisons
#
# recherche de 91 :
#   gauche=0 droite=9 milieu=4 valeur=16
#   gauche=5 droite=9 milieu=7 valeur=56
#   gauche=8 droite=9 milieu=8 valeur=72
#   gauche=9 droite=9 milieu=9 valeur=91
#   trouvé à la position 9, en 4 comparaisons
#
# recherche de 4 :
#   gauche=0 droite=9 milieu=4 valeur=16
#   gauche=0 droite=3 milieu=1 valeur=5
#   gauche=0 droite=0 milieu=0 valeur=2
#   absent, en 3 comparaisons
#
# même recherche, élément par élément :
#   23 : position 5, 6 comparaisons
#   91 : position 9, 10 comparaisons
#   4 : position -1, 10 comparaisons
