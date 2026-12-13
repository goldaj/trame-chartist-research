# GRAM — À budget constant, conserver les symboles proches de la jonction

Sur **65 536** paires de blocs de quatre symboles typés, on garde les comptes d’orphelins et un budget fixe de types. Un verdict n’est certifié que si toutes les paires ayant le même résumé conduisent au même verdict.

| Types retenus par bord | Proches de la jonction | Éloignés, même budget |
|---:|---:|---:|
| 0 | 61 824 (94,34 %) | 61 824 (94,34 %) |
| 1 | 64 480 (98,39 %) | 62 432 (95,26 %) |
| 2 | 65 408 (99,80 %) | 64 064 (97,75 %) |
| 4 | 65 536 (100 %) | 65 536 (100 %) |

**Attention au déséquilibre.** Il n’y a que **224** clôtures complètes : un symbole près de la jonction certifie 64/224 (28,57 %), comme le témoin ; deux en certifient 208/224 (92,86 %), également comme le témoin. Les gains portent donc sur la distinction entre conflits et fragments encore ouverts, **pas** sur une augmentation des clôtures certaines. Déclarer conflit dans les cas indéterminés cause encore 448 erreurs avec un symbole proche, 48 avec deux ; 1 248 et 528 avec le témoin correspondant. Garder « indéterminé » plutôt que forcer un verdict.

[Protocole préalable](PROTOCOL.md) · [Code](check.py). Deux exécutions identiques, couverture monotone et exactitude du plafond vérifiées. Ces pourcentages dépendent des blocs de longueur quatre et de la distribution uniforme, pas d’une grammaire de prix. Pour transférer : évaluer la proportion de motifs utiles certifiés par état, et pas seulement le taux global, avec durées et supports gelés. Aucun score de BTC, donnée de marché ou réserve lue.
