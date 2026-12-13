# H1 : une tête binaire identique ne crée pas un nouveau signal

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches H1 et CUT54 ainsi que les prévisions locales du cycle H1-435 et exécuter `python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Reproduction de l’horloge, mutation des labels hors TRAIN, empreintes et repli contrôlés.

Un décompte binaire avec 4 pseudocomptes positifs et 6 négatifs, même lissage et mêmes contextes, donne la même somme de probabilités que le modèle à dix lettres à **2,22 × 10⁻¹⁶ près**. Additionner les comptes des quatre classes positives avant la normalisation ou après est la même opération. « Ajouter une tête de direction » sans changer le regroupement ou l’information ne change rien ici.

| Bras sur 43 800 origines (43 056 ajustables) | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | — |
| Prix-volume, binaire exactement équivalent | 55,259 % | 0,246344 | 1 621 / 1 826 |
| Prix seul | 55,405 % | 0,246179 | 1 564 / 1 707 |
| Deux signes passés seuls | 55,305 % | 0,245991 | 1 486 / 1 671 |
| Repli hiérarchique du prix-volume vers le prix | 55,264 % | 0,246432 | 1 671 / 1 874 |
| Prix-volume retardé avec repli prix courant | 55,710 % | 0,245887 | 1 351 / 1 353 |

Le repli hiérarchique perd −0,451 pt vs CUT (IC95 mensuel [−0,722 ; −0,184]) et −0,141 vs prix seul [−0,257 ; −0,029]. Le volume aide [le token complet](../20261213_valid_jointletter_loss_ledger/REPORT.md), pas la direction dans cet essai. Le témoin retardé proche du CUT n’est pas un avantage confirmé. Éviter les variations qui ne font que réexprimer la même masse de probabilités ; pour une future tête dédiée, changer l’objectif ou les informations explicitement, en conservant le même seuil. Réserve fermée ; aucun ordre ou sortie par cas publié.
