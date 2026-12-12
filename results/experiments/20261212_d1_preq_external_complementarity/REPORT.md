# D1 : les taux apportent des corrections nouvelles, mais le vote ne les sélectionne pas

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). TWIN, labels, seuil et jours alignés exactement, **705 jours** avec bras externes sur 1 826. Les bras du [pilote SCE](../20261212_d1_sce_nominal_real_pair/REPORT.md) sont exactement reproduits ; repli TWIN ailleurs. Même marché et même historique de cibles : ce n'est pas une validation indépendante.

| Ajout au petit pool de prix, bras pris isolément | Réparations inédites | Dégradations inédites | Plafond sans aucune dégradation |
|---|---:|---:|---:|
| Nominal + âges (témoin) | 30 | 37 | 59,852 % |
| Nominal moins SCE + âges | 83 | 96 | 62,531 % |
| TIPS 10 ans + âges | 16 | 19 | 59,258 % |
| Union des deux bras réels | 99 | 114 | 63,480 % |

**Conclusion.** Trois candidats de prix seuls : oracle **58,309 %**. Ajouter les deux bras macro donne **168** erreurs corrigibles et **226** bonnes réponses potentiellement perdues. Le seuil 60 % devient franchissable *sur le papier*, mais un arbitre omniscient n’est pas un modèle. Le vote de trois sur cinq change 13 directions et obtient **54,461 %**, sous TWIN **54,521 %**. Les bras externes offrent bien des options que les prix seuls n'offraient pas, sans prouver qu’on sait choisir les bonnes. La couverture de 705 jours exige ensuite un relais ou du repli, pas une interpolation.

Prochain pas distinct : vérifier la quantité de désaccords externes déjà résolus à chaque date puis tester un seuil préspécifié contre le placebo au même nombre de bascules. Audit et ajustement limités à avant 2022, aucun ordre, aucun cas individuel publié. Pour reproduire : mêmes sources publiques et paquet privé recomposé à partir du pool préquentiel, empreinte vérifiée par le code.
