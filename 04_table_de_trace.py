"""
Exercice 04 — La table de trace
Notions : état des variables, ordre d'exécution

Énoncé
------
On donne l'algorithme suivant :

    i <- 1
    s <- 0
    Tant que i <= 4 faire
        s <- s + i * 2
        i <- i + 1
    FinTantQue
    Ecrire(s)

1. Remplir la table de trace, une ligne par tour de boucle.
2. Écrire un programme qui rejoue l'algorithme et affiche la table de trace.
3. Donner la valeur affichée à la fin.

C'est l'exercice type du Bac : la question n'est pas d'écrire la boucle, mais
de savoir ce que contient chaque variable à chaque étape.
"""


def trace() -> list:
    """Rejoue l'algorithme et renvoie la table de trace."""
    lignes = []
    i = 1
    s = 0
    lignes.append(("initialisation", i, s))

    while i <= 4:
        s = s + i * 2
        lignes.append((f"tour {i} : s <- s + {i} * 2", i, s))
        i = i + 1
        lignes.append((f"tour {i - 1} : i <- i + 1", i, s))

    return lignes


if __name__ == "__main__":
    print(f"{'étape':<26}{'i':>4}{'s':>6}")
    print("-" * 36)
    for etape, i, s in trace():
        print(f"{etape:<26}{i:>4}{s:>6}")

    # Valeur finale
    i = 1
    s = 0
    while i <= 4:
        s = s + i * 2
        i = i + 1
    print()
    print(f"valeur affichée à la fin : {s}")

# Sortie attendue
# étape                        i     s
# ------------------------------------
# initialisation               1     0
# tour 1 : s <- s + 1 * 2      1     2
# tour 1 : i <- i + 1          2     2
# tour 2 : s <- s + 2 * 2      2     6
# tour 2 : i <- i + 1          3     6
# tour 3 : s <- s + 3 * 2      3    12
# tour 3 : i <- i + 1          4    12
# tour 4 : s <- s + 4 * 2      4    20
# tour 4 : i <- i + 1          5    20
#
# valeur affichée à la fin : 20
