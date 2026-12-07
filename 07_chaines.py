"""
Exercice 07 — Les chaînes de caractères
Notions : parcours d'une chaîne, comparaison, comptage

Énoncé
------
1. Écrire une fonction qui dit si une chaîne est un palindrome, sans tenir
   compte des espaces ni des majuscules.
2. Écrire une fonction qui compte les voyelles d'une chaîne.
3. Écrire une fonction qui renvoie la chaîne écrite à l'envers.

Rappel : une chaîne est une suite de caractères. On accède au caractère i
avec chaine[i], et la longueur avec len(chaine). En Python, les indices
commencent à 0.
"""

VOYELLES = "aeiouy"


def est_palindrome(texte: str) -> bool:
    """Vrai si le texte se lit pareil dans les deux sens."""
    propre = ""
    for caractere in texte.lower():
        if caractere != " ":
            propre = propre + caractere

    i = 0
    j = len(propre) - 1
    while i < j:
        if propre[i] != propre[j]:
            return False
        i = i + 1
        j = j - 1
    return True


def compter_voyelles(texte: str) -> int:
    """Nombre de voyelles, sans tenir compte de la casse."""
    total = 0
    for caractere in texte.lower():
        if caractere in VOYELLES:
            total = total + 1
    return total


def inverser(texte: str) -> str:
    """Renvoie la chaîne à l'envers."""
    resultat = ""
    for i in range(len(texte) - 1, -1, -1):
        resultat = resultat + texte[i]
    return resultat


if __name__ == "__main__":
    for texte in ("radar", "Elu par cette crapule", "algorithmique"):
        print(f"« {texte} » palindrome : {est_palindrome(texte)}")

    print()

    for texte in ("algorithmique", "Python", "Bac Informatique"):
        print(f"« {texte} » : {compter_voyelles(texte)} voyelles")

    print()

    print("inversé :", inverser("algorithmique"))

# Sortie attendue
# « radar » palindrome : True
# « Elu par cette crapule » palindrome : True
# « algorithmique » palindrome : False
#
# « algorithmique » : 6 voyelles
# « Python » : 2 voyelles
# « Bac Informatique » : 7 voyelles
#
# inversé : euqitmhtirogla
