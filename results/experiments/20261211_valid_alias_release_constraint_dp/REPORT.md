# VALID — Désambiguïsation multi-échelle, contrôle séquentiel

Les cinq projections GRAM concordent dans **10 160** comparaisons avec une DP gardant seulement les deux derniers bits. Parmi **32 premiers préfixes distincts**, **30 se terminent justement sur une observation fine** et 2 en dehors. À la longueur précédente, la lecture combinée était déjà unique dans 24 cas : c’est alors l’ambiguïté d’une lecture seule qui apparaît et valide la complémentarité, pas une perte d’ambiguïté conjointe. Seuls **8** premiers préfixes partent d’une fibre conjointe réellement multiple. Un préfixe plus long peut redevenir ambigu malgré un préfixe antérieur admissible : 530 tels préfixes, pas 530 séries indépendantes.

Conséquence pour H+1 : conserver deux bras, complémentarité simple et perte conjointe effective, et un contrôle de la phase. Une fermeture déjà enregistrée ne doit pas être réécrite en regardant les nouvelles lettres. Aucun résultat BTC ici.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_alias_release_constraint_dp.js).
