# GRAM · Apprendre sur le passé quand changer la prochaine règle de coupe

[Continuation de revisite/échappée](../20261211_gram_switch_revisit_escape/REPORT.md). Les deux grammaires restent inchangées. État de quatre valeurs connu à l'ouverture : signe positif ou non du dernier token et efficacité (absolu net/masse) en hausse ou non entre les deux derniers. **Seize politiques gelables** assignent une règle aux quatre états. Elles parcourent le flux une à une : changer une coupe modifie les entrées de la prochaine décision. On ne peut donc pas composer après coup les meilleures prédictions de deux grammaires déjà exécutées.

## Double contrôle synthétique

32 000 lettres et sélection avant l'évaluation. Contrôle positif : direction créée à partir d'une politique connue avec bruit de retournement, uniquement pour vérifier que le processus retrouve une règle implantée. Politique 11 retrouvée, 79,68 % équilibrés sur le **lot synthétique**, 59,95 % échappée fixe et 72,14 % revisite fixe. Contrôle négatif : avec labels aléatoires, un gagnant existe toujours dans TRAIN mais il ne fait que 50,19 % plus tard. Aucun score de BTC, et le 79,68 % n'est pas comparable à l'objectif réel.

Sur 80 tests de préfixe, aucune coupe passée ne change. Pas de doublon parmi les 16 vecteurs de directions synthétiques (ne pas déduire 16 grammaires canoniques évaluées sur le marché).

## Rejeu prévu

Rejouer intégralement chaque politique, sans connaître l'issue à l'ouverture du token, sur les mêmes segments et entrées t−3 h/t−2 jours. Apprendre chaque décodeur sur ce qui précède un bloc TRAIN interne, comparer sur 2014/2015/2016 avec embargo 20 unités, choisir par moyenne des blocs puis identifiant à égalité. Geler la politique, réentraîner sa tête sur le TRAIN autorisé seulement, tester une fois sur MONITOR comme étude exploratoire. Contrôles : deux règles fixes, ancienne règle d'efficacité, meilleur choix fixe sélectionné de la même façon, et sélection avec étiquettes permutées par blocs. Même grille et mêmes restrictions. [Code](../../../research/trame_parallel/gram_learned_causal_cut_policy.py) · [Métriques](metrics.json). Deux replays identiques.
