# Cycle 32 · CHORUS : faut-il que les échelles soient d'accord ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/32602856dfab0927d3224cbdb5405f075915527e/research/s3r_exotic/PROTOCOL_32_CHORUS.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. On ajoute six champs au token qui porte les rangs de clôture de 10/20/40 minutes. L'accord entre échelles est comparé à deux témoins de même taille : transformations de chaque rang indépendamment et accord inversé un jour UTC sur deux.

| Année | Ancre | RIFT trié | Rangs entiers | CHORUS | Marginal | Accord alterné |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,82 % | 53,46 % | 53,25 % | 53,62 % | 53,46 % |
| 2018 | 56,66 % | 57,27 % | 57,23 % | 56,91 % | 57,16 % | 57,20 % |
| 2019 | 55,60 % | 56,25 % | 57,19 % | 57,44 % | 57,37 % | 57,21 % |
| 2020 | 56,00 % | 56,06 % | 56,58 % | 56,59 % | 56,56 % | 56,63 % |
| 2021 | 53,63 % | 54,35 % | 53,55 % | 53,43 % | 53,53 % | 53,51 % |
| Regroupé | 55,01 % | 55,50 % | 55,54 % | 55,47 % | 55,59 % | 55,55 % |

**Résultat négatif.** CHORUS est à −0,07 pp contre les rangs seuls (IC95 apparié [−0,25 ; +0,12]), avec gain seulement deux années sur cinq. Les bornes unilatérales corrigées sont négatives face aux trois comparateurs. Le témoin marginal donne le meilleur point descriptif, à seulement +0,05 pp des rangs seuls ; ce contraste n'était pas le test primaire et il n'améliore pas le Brier. L'accord pair à pair n'a pas apporté de signal robuste ici. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : inversion de signe, valeurs nulles, alternance déterministe, intervention future et raccord M1 via PIVOT, parité avec les bras inchangés et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.chorus --out exotic32`. [Métriques et provenance](metrics.json) ; pas d'ouverture de réserve ni de données par cas dans Git.

**Suite :** quitter cette famille d'ablation et tester une syntaxe explicite sur une suite de tokens discrets H1 : suffixes causaux de longueurs croissantes, retour au contexte court si le motif est rare, témoin à contextes permutation-invariants.
