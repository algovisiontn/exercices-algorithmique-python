"""
Exercice 06 — Les tableaux à deux dimensions
Notions : matrices, parcours ligne par ligne, transposée

Énoncé
------
Soit une matrice de 3 lignes et 4 colonnes.
1. Écrire une fonction qui renvoie la somme de chaque ligne.
2. Écrire une fonction qui renvoie la somme de chaque colonne.
3. Écrire une fonction qui renvoie la transposée de la matrice (4 lignes et
   3 colonnes).

Règle utile : la boucle extérieure parcourt les lignes, la boucle intérieure
parcourt les colonnes. Pour la transposée, on inverse : T[j][i] = M[i][j].
"""


def sommes_lignes(matrice: list) -> list:
    """Somme de chaque ligne."""
    resultats = []
    for ligne in matrice:
        total = 0
        for valeur in ligne:
            total = total + valeur
        resultats.append(total)
    return resultats


def sommes_colonnes(matrice: list) -> list:
    """Somme de chaque colonne."""
    nb_lignes = len(matrice)
    nb_colonnes = len(matrice[0])
    resultats = []
    for j in range(nb_colonnes):
        total = 0
        for i in range(nb_lignes):
            total = total + matrice[i][j]
        resultats.append(total)
    return resultats


def transposee(matrice: list) -> list:
    """Renvoie la transposée de la matrice."""
    nb_lignes = len(matrice)
    nb_colonnes = len(matrice[0])
    resultat = []
    for j in range(nb_colonnes):
        nouvelle_ligne = []
        for i in range(nb_lignes):
            nouvelle_ligne.append(matrice[i][j])
        resultat.append(nouvelle_ligne)
    return resultat


if __name__ == "__main__":
    m = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
    ]

    print("matrice :")
    for ligne in m:
        print("  ", ligne)

    print("sommes des lignes   :", sommes_lignes(m))
    print("sommes des colonnes :", sommes_colonnes(m))

    print("transposée :")
    for ligne in transposee(m):
        print("  ", ligne)

# Sortie attendue
# matrice :
#    [1, 2, 3, 4]
#    [5, 6, 7, 8]
#    [9, 10, 11, 12]
# sommes des lignes   : [10, 26, 42]
# sommes des colonnes : [15, 18, 21, 24]
# transposée :
#    [1, 5, 9]
#    [2, 6, 10]
#    [3, 7, 11]
#    [4, 8, 12]
