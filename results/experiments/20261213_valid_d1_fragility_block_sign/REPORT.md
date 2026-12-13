# VALID · L’avantage de fragilité ne résiste pas aux blocs

[Protocole](PROTOCOL.md) gelé avant rejeu. Sur 1 096 journées, delta observé **+0,427 point**. Parmi les 2 048 inversions possibles des écarts sur les **11 trimestres non nuls**, 527 donnent un delta au moins aussi élevé (**25,7 %**). Cette comparaison permute par trimestre et ne pose pas la même question que le [placebo de changements appariés](../20261213_valid_d1_fragility_switch_placebo/REPORT.md), où 3,88 % des tirages étaient meilleurs ou égaux : ce dernier disperse les interventions au sein de chaque année.

Omission de l'année 2019 : **−0,101 point** ; omission de 2020 : +0,948 ; omission de 2021 : +0,425. Les calculs recalent les deux rappels sur les journées conservées.

**Décision :** garder le candidat exploratoire et ne plus retoucher ses seuils sur ce lot. L'effet agrégé est dépendant de 2019 ; il est insuffisant face à cette contre-épreuve par blocs et sa confiance générale n'est pas établie. Ces contre-épreuves ne créent pas un test prospectif et l'échangeabilité des signes trimestriels n'est qu'une hypothèse de diagnostic. Aucun prix, cas individuel ni période réservée publiés. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py` depuis une copie configurée avec les sources épinglées.
