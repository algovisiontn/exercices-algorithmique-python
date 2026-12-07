"""
Exercice 08 — Fonction ou procédure
Notions : valeur de retour, effet sur un paramètre

Énoncé
------
1. Écrire une FONCTION qui calcule le PGCD de deux entiers par l'algorithme
   d'Euclide. Une fonction renvoie une valeur.
2. Écrire une PROCÉDURE qui double chaque élément d'un tableau, sans renvoyer
   de valeur. Une procédure agit sur ce qu'on lui donne.
3. Afficher les deux résultats, et montrer que la fonction ne modifie pas ses
   paramètres alors que la procédure modifie le tableau reçu.

C'est la question de cours la plus fréquente au Bac : savoir où se trouve le
résultat. Dans une fonction, il sort par le return. Dans une procédure, il
reste dans le paramètre ou s'affiche.
"""


def pgcd(a: int, b: int) -> int:
    """Fonction : renvoie le PGCD de a et b (algorithme d'Euclide)."""
    while b != 0:
        reste = a % b
        a = b
        b = reste
    return a


def doubler_tableau(tableau: list) -> None:
    """Procédure : double chaque élément du tableau, sans rien renvoyer."""
    for i in range(len(tableau)):
        tableau[i] = tableau[i] * 2


if __name__ == "__main__":
    print("PGCD de 48 et 18 :", pgcd(48, 18))
    print("PGCD de 17 et 5  :", pgcd(17, 5))
    print("PGCD de 100 et 75 :", pgcd(100, 75))

    print()

    valeurs = [3, 7, 12]
    print("avant la procédure :", valeurs)
    resultat = doubler_tableau(valeurs)
    print("après la procédure :", valeurs)
    print("valeur renvoyée par la procédure :", resultat)

    print()

    a = 48
    b = 18
    pgcd(a, b)
    print("après l'appel de la fonction, a et b valent toujours :", a, "et", b)

# Sortie attendue
# PGCD de 48 et 18 : 6
# PGCD de 17 et 5  : 1
# PGCD de 100 et 75 : 25
#
# avant la procédure : [3, 7, 12]
# après la procédure : [6, 14, 24]
# valeur renvoyée par la procédure : None
#
# après l'appel de la fonction, a et b valent toujours : 48 et 18
