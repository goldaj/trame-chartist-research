# Deux retards plausibles cessent de l’être à des instants distincts

[Protocole](PROTOCOL.md) · [Code](check.py). Le segment ferme à la deuxième contradiction de chacun des retards fixes 0 et 1. Le témoin mobile ne compte une contradiction que si les deux échouent à la même étape.

- Sur 4 096 couples synthétiques de six observations, **2 704 ferment** avec les retards fixes (66,02 %), dont **1 200** que le témoin mobile ne ferme pas. Le témoin ferme 1 504 fois (36,72 %), jamais avant le candidat.
- Le premier retard éliminé est le 0 dans 992 cas et le 1 dans 992, simultanéité dans 720. Il y a donc une lettre d’ordre en plus du temps de fermeture, et pas de biais pour l’un des deux retards dans cette fixture symétrique.
- Exemple : A = 000001, B = 000011 ou 000110. Autant de 1 par source et même amorce ; le premier B ne ferme pas, le second ferme à la cinquième observation. Autre séparation : A = 010101, B = 000000. Un retard mobile explique chaque pas, aucun retard fixe n’explique le segment avec une seule contradiction admise. Une lacune réinitialise ce dernier exemple et supprime la clôture.

Le comparateur batch sur préfixes donne le même premier instant ; les sorties en ligne du préfixe court sont inchangées. Avant marché, choisir deux sources dont les heures sont qualifiées, comparer les deux lectures avec un témoin d’âge et de cadence appris uniquement sur TRAIN, et tester séparément la lettre « retard expiré » à frontières constantes. La différence de cadence ci-dessus interdit d’attribuer un éventuel gain au seul ordre. Aucun score, aucune réserve.
