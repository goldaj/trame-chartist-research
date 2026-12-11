# VALID · Découpage causal avec témoins à fréquence de règles comparable

[GRAM](../20261211_gram_two_token_scheduled_bands/REPORT.md). Implémentation indépendante : balayer des sommes cumulées par blocs, comparer au parseur événementiel sur 20 000 lettres synthétiques, et vérifier 144 comparaisons de préfixe sur six politiques. Aucun déplacement de coupe déjà fermée. Deux exécutions identiques.

Sur la seconde moitié (flux IID synthétique), les deux tokens donnent 2 589 clôtures. Le témoin sans mémoire tirant les seuils selon les fréquences de la première moitié en donne 2 595, mais seulement **1 172 clôtures communes** (Jaccard 29,21 %). Le témoin au dernier token seul : 2 607 clôtures dont 1 405 communes (Jaccard 37,06 %). Le seuil statique, l'alternance fixe et les blocs de quatre positions donnent aussi des frontières distinctes. Le choix n'est pas réductible au nombre de coupes, ni à l'information du dernier token seul.

Préspécifier la même grille, un échauffement commun, et ne comparer que les tokens clos avant la coupure de disponibilité. Le témoin sans mémoire ne lit aucune étiquette et ne réestime pas ses fréquences hors TRAIN. Les différences de segmentation au hasard ne sont pas un signal directionnel.

[Code](../../../research/trame_parallel/valid_two_token_scheduled_bands.py) · [Métriques](metrics.json).
