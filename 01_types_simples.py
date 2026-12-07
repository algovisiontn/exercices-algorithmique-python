"""
Exercice 01 — Les types simples
Notions : entier, réel, chaîne de caractères, booléen

Énoncé
------
1. Écrire une fonction qui convertit une température donnée en degrés Celsius
   vers les degrés Fahrenheit.
       F = C * 9 / 5 + 32
2. Écrire une fonction qui dit si un entier est pair, et qui renvoie un booléen.
3. Afficher le résultat des deux fonctions pour quelques valeurs, en indiquant
   le type de chaque résultat.

Rappel : en algorithmique, un entier et un réel ne s'écrivent pas de la même
façon. En Python, 7 / 2 donne un réel (3.5) alors que 7 // 2 donne un entier (3).
"""


def celsius_vers_fahrenheit(celsius: float) -> float:
    """Renvoie la température en Fahrenheit."""
    return celsius * 9 / 5 + 32


def est_pair(n: int) -> bool:
    """Renvoie True si n est pair, False sinon."""
    return n % 2 == 0


if __name__ == "__main__":
    # 1. Conversion de températures
    for c in (0, 37, 100):
        f = celsius_vers_fahrenheit(c)
        print(f"{c} °C = {f} °F")

    print()

    # 2. Le booléen
    for n in (4, 7, 0, -3):
        print(f"{n} est pair : {est_pair(n)}")

    print()

    # 3. Les types
    print("type de 37 :", type(37).__name__)
    print("type de 37.0 :", type(37.0).__name__)
    print("type de '37' :", type("37").__name__)
    print("type de True :", type(True).__name__)
    print("7 / 2 =", 7 / 2, " type :", type(7 / 2).__name__)
    print("7 // 2 =", 7 // 2, " type :", type(7 // 2).__name__)

# Sortie attendue
# 0 °C = 32.0 °F
# 37 °C = 98.6 °F
# 100 °C = 212.0 °F
#
# 4 est pair : True
# 7 est pair : False
# 0 est pair : True
# -3 est pair : False
#
# type de 37 : int
# type de 37.0 : float
# type de '37' : str
# type de True : bool
# 7 / 2 = 3.5  type : float
# 7 // 2 = 3  type : int
