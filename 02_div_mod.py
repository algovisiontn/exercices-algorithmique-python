"""
Exercice 02 — DIV et MOD
Notions : division entière, reste, extraction de chiffres

Énoncé
------
1. Écrire une fonction qui reçoit un nombre entier de trois chiffres et affiche
   séparément ses centaines, ses dizaines et ses unités, en utilisant seulement
   DIV et MOD (en Python : // et %).
2. Écrire une fonction qui convertit un nombre de secondes en heures, minutes
   et secondes.
3. Écrire une fonction qui dit si un nombre est divisible par 3, sans utiliser
   de division décimale.

Rappel : a DIV b donne le quotient entier, a MOD b donne le reste.
17 DIV 5 = 3 et 17 MOD 5 = 2.
"""


def decomposer(n: int) -> tuple:
    """Renvoie (centaines, dizaines, unites) d'un nombre de 3 chiffres."""
    centaines = n // 100
    dizaines = (n // 10) % 10
    unites = n % 10
    return centaines, dizaines, unites


def convertir_secondes(total: int) -> tuple:
    """Renvoie (heures, minutes, secondes)."""
    heures = total // 3600
    minutes = (total % 3600) // 60
    secondes = total % 60
    return heures, minutes, secondes


def divisible_par_3(n: int) -> bool:
    """Vrai si le reste de la division par 3 vaut 0."""
    return n % 3 == 0


if __name__ == "__main__":
    for n in (472, 903, 100):
        c, d, u = decomposer(n)
        print(f"{n} : centaines = {c}, dizaines = {d}, unités = {u}")

    print()

    for total in (3725, 60, 86399):
        h, m, s = convertir_secondes(total)
        print(f"{total} s = {h} h {m} min {s} s")

    print()

    for n in (12, 25, 99):
        print(f"{n} divisible par 3 : {divisible_par_3(n)}")

# Sortie attendue
# 472 : centaines = 4, dizaines = 7, unités = 2
# 903 : centaines = 9, dizaines = 0, unités = 3
# 100 : centaines = 1, dizaines = 0, unités = 0
#
# 3725 s = 1 h 2 min 5 s
# 60 s = 0 h 1 min 0 s
# 86399 s = 23 h 59 min 59 s
#
# 12 divisible par 3 : True
# 25 divisible par 3 : False
# 99 divisible par 3 : True
