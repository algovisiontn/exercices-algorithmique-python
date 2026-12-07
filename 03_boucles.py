"""
Exercice 03 — Les trois boucles
Notions : Pour, Tant que, Répéter... Jusqu'à

Énoncé
------
1. Avec une boucle Pour : calculer la somme des entiers de 1 à n.
2. Avec une boucle Tant que : afficher la table de multiplication de 7,
   de 7 x 1 jusqu'à 7 x 10.
3. Avec une boucle Répéter : demander un nombre positif. On simule la saisie
   avec une liste de réponses, comme le ferait un utilisateur.

Rappel : la boucle Répéter s'exécute au moins une fois, et on sort quand la
condition de sortie devient vraie. En Python, cela s'écrit avec while True
et un break.
"""


def somme_jusqua(n: int) -> int:
    """Somme des entiers de 1 à n (boucle Pour)."""
    total = 0
    for i in range(1, n + 1):
        total = total + i
    return total


def table_de_7() -> list:
    """Les dix premiers multiples de 7 (boucle Tant que)."""
    resultats = []
    i = 1
    while i <= 10:
        resultats.append(7 * i)
        i = i + 1
    return resultats


def demander_positif(reponses: list) -> int:
    """Reproduit une boucle Répéter sur une liste de réponses simulées."""
    i = 0
    while True:
        valeur = reponses[i]
        i = i + 1
        print(f"  saisie : {valeur}")
        if valeur > 0:
            return valeur


if __name__ == "__main__":
    for n in (5, 10):
        print(f"somme de 1 à {n} = {somme_jusqua(n)}")

    print()

    print("table de 7 :", table_de_7())

    print()

    print("on redemande tant que la saisie n'est pas positive :")
    valeur = demander_positif([-4, 0, 12])
    print(f"valeur acceptée : {valeur}")

# Sortie attendue
# somme de 1 à 5 = 15
# somme de 1 à 10 = 55
#
# table de 7 : [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]
#
# on redemande tant que la saisie n'est pas positive :
#   saisie : -4
#   saisie : 0
#   saisie : 12
# valeur acceptée : 12
