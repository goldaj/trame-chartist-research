# GRAM · La coupe des médianes unanimes est exactement un motif fixe

L’unanimité locale opposée testée dans H1-1057 et D1-957 ne peut fermer **qu’en position 7**. Pour 5 à 19 signes, un calcul exact sur les quatre derniers signes donne une somme minimale négative uniquement à longueur 7 ; une énumération indépendante vérifie 5 à 18. Pour toute longueur n≥20, chacun des ⌊n/5⌋ blocs disjoints apporte au moins +1, et les n mod 5 signes restants coûtent au plus 4 : la somme ne peut pas être négative. Même borne en présence de zéros.

À longueur 7, le vote local strictement positif exige trois « + » ou davantage dans chaque fenêtre de cinq, mais le vote global négatif n’en tolère que trois et impose quatre « − ». Les trois « + » doivent donc être dans l’intersection des trois fenêtres. Le **seul motif** est `--+++--`, ou son inverse `++---++`. Les 697 et 23 clôtures marché sont à interpréter comme occurrences ancrées de ce motif, pas comme un découpage adaptatif à longueurs variables. Le registre conserve la définition testée ; son décompte canonique doit être vérifié contre les anciens motifs avant toute éventuelle correction.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_medianminor_length.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun fit.
