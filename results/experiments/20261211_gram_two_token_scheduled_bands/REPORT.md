# GRAM · Les deux derniers tokens choisissent la prochaine coupe

Les quatre lettres valent −2, −1, +1, +2. **Avant de lire la première lettre du nouveau token**, choisir les deux seuils de la somme : deux tokens positifs → seuils −2/+4 ; deux négatifs → −4/+2 ; signes opposés → −3/+3 ; mémoire initiale ou signe nul → −4/+4. Figer jusqu'à la clôture : première atteinte après au moins deux lettres, ou limite de six. Aucun changement de coupe passée. Deux historiques qui partagent le même dernier signe, (+,+) et (−,+), produisent une première clôture à deux ou aucune en quatre pour le même suffixe −1,−1,+1,+1. Ce n'est pas une règle d'après le dernier token seul.

## Contrôle synthétique

65 536 mots de huit lettres : toutes les clôtures reproduites à l'identique sur chaque préfixe. Bornes différentes de la coupe à seuil fixe sur 45 142 mots et de l'alternance fixe sur 43 686 mots. Attention : au démarrage à froid, la règle large représente 96,42 % des tokens fermés. Dans un flux IID de 40 000 lettres, graine 4719, après retrait des 128 premiers tokens, elle représente **9,33 %**, et les quatre coupes sont utilisées. Les différences à froid ne quantifient pas l'effet de la mémoire dans un flux établi.

## Avant le rejeu marché

Flux continu par segment de bougies UTC consécutives, pas de réinitialisation à chaque prévision. Échauffement après démarrage ou lacune, sans façonner le passé en fonction de la prévision. Comparer à seuil fixe, coupe à nombre de lettres fixe, dernière lettre/token seul, et choix sans mémoire qui tire les mêmes seuils selon leurs fréquences mesurées uniquement en TRAIN. Utiliser uniquement les tokens déjà clos au temps de coupure ; même grille H+1/J+1 et mêmes modèles simples. Rapporter couverture commune, durée, fréquences de règles, changement des décisions, sans sélectionner la meilleure configuration sur MONITOR. Aucune donnée boursière jouée dans ce test synthétique.

[Code](../../../research/trame_parallel/gram_two_token_scheduled_bands.py) · [Métriques](metrics.json). Deux exécutions identiques.
