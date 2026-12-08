# Parcours de révision en quatre semaines

Comment utiliser les douze fichiers de ce dépôt, dans l'ordre, sans sauter d'étape.

Ce dépôt contient douze exercices corrigés, un par notion du programme tunisien (2TI, 3SI, 4SI, 4Sc). Chaque fichier contient l'énoncé, la correction complète et un exemple d'exécution qui affiche le résultat attendu. Tout est en Python 3.8 ou plus récent, sans bibliothèque externe.

Un exercice par jour, vingt minutes, dans cet ordre. Le parcours est conçu pour qu'aucune notion n'arrive avant celle qui la prépare.

## Semaine 1 — les bases

- `01_types_simples.py` : entier, réel, chaîne, booléen, et surtout les conversions. La moitié des erreurs de débutant vient d'une conversion oubliée.
- `02_div_mod.py` : DIV et MOD. Chiffres d'un nombre, conversion de durées. C'est la notion la plus rentable du programme.
- `03_boucles.py` : Pour, Tant que, Répéter. Savoir laquelle choisir avant de savoir l'écrire.

## Semaine 2 — suivre l'état

- `04_table_de_trace.py` : la table de trace. Une ligne par itération, une colonne par valeur qui change. C'est aussi une question d'examen à part entière.
- `05_tableaux_1d.py` : maximum, moyenne, recherche. Le parcours complet d'un tableau, avec l'indice et la valeur.
- `06_tableaux_2d.py` : sommes par ligne, transposée. Deux indices, deux boucles, et l'ordre des boucles qui change tout.

## Semaine 3 — les données composées

- `07_chaines.py` : palindrome, comptage de voyelles. Parcourir une chaîne caractère par caractère.
- `08_fonctions_procedures.py` : la différence entre une valeur de retour et un effet sur un paramètre. C'est la question de cours la plus posée.
- `09_enregistrements.py` : regrouper des champs, trier par moyenne. La structure qui prépare les fichiers.

## Semaine 4 — les algorithmes du programme

- `10_fichiers.py` : écrire, relire, compter, calculer. Toujours dans cet ordre : on ne relit pas un fichier qu'on n'a pas écrit.
- `11_tri_insertion.py` : le tri par insertion, avec comptage des comparaisons et des décalages.
- `12_recherche_dichotomique.py` : la fenêtre de recherche et l'invariant. À faire en dernier, parce qu'il suppose le tri et les tableaux.

## Comment travailler un fichier
1. Exécute-le d'abord, pour voir la sortie attendue.

2. Ferme la correction. Réécris l'algorithme à partir du seul énoncé.

3. Compare. La différence entre ta version et la correction est la leçon, pas l'exercice.

4. Note la notion en une phrase dans un cahier, avec la date.

## Ce que ce dépôt n'est pas
Ce n'est pas une bibliothèque à importer : chaque fichier est autonome et s'exécute seul. Ce n'est pas non plus un cours : les leçons écrites, avec les exercices du Bac et les fiches à imprimer, sont sur le blog. Les vidéos, expliquées pas à pas en derja, sont sur la chaîne. Tous les liens sont dans le README.

Contenu pédagogique original d'AlgoVisionTN.
