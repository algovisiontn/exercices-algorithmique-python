"""
Exercice 10 — Les fichiers texte
Notions : écrire, relire, compter les lignes et les mots, calculer

Énoncé
------
1. Écrire une procédure qui écrit une liste de lignes dans un fichier texte.
2. Écrire une fonction qui compte les lignes d'un fichier.
3. Écrire une fonction qui compte les mots d'un fichier.
4. Écrire une fonction qui lit des nombres (un par ligne) et renvoie leur
   moyenne.

Le fichier créé par l'exercice s'appelle notes.txt et se trouve dans le même
dossier que le script. Il est supprimé à la fin de l'exécution.
"""

import os

NOM_FICHIER = "notes.txt"


def ecrire_lignes(nom_fichier: str, lignes: list) -> None:
    """Procédure : écrit chaque ligne dans le fichier."""
    with open(nom_fichier, "w", encoding="utf-8") as fichier:
        for ligne in lignes:
            fichier.write(ligne + "\n")


def compter_lignes(nom_fichier: str) -> int:
    """Nombre de lignes du fichier."""
    total = 0
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        for _ in fichier:
            total = total + 1
    return total


def compter_mots(nom_fichier: str) -> int:
    """Nombre de mots du fichier."""
    total = 0
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            total = total + len(ligne.split())
    return total


def moyenne_des_nombres(nom_fichier: str) -> float:
    """Moyenne des nombres écrits un par ligne."""
    total = 0
    nombre = 0
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            texte = ligne.strip()
            if texte != "":
                total = total + float(texte)
                nombre = nombre + 1
    if nombre == 0:
        return 0.0
    return total / nombre


if __name__ == "__main__":
    ecrire_lignes(NOM_FICHIER, ["12", "15", "9", "17.5"])

    print("contenu du fichier :")
    with open(NOM_FICHIER, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            print("  ", ligne.strip())

    print()
    print("lignes :", compter_lignes(NOM_FICHIER))
    print("mots   :", compter_mots(NOM_FICHIER))
    print(f"moyenne : {moyenne_des_nombres(NOM_FICHIER):.2f}")

    os.remove(NOM_FICHIER)
    print()
    print("fichier supprimé :", not os.path.exists(NOM_FICHIER))

# Sortie attendue
# contenu du fichier :
#    12
#    15
#    9
#    17.5
#
# lignes : 4
# mots   : 4
# moyenne : 13.38
#
# fichier supprimé : True
