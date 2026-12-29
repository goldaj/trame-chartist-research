# Transport H1 du rang de gap des pairs

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/099c133de87ed2b5ceac67c5fb9f273ffcb0610f). 60/60 BA parent exactes, 27 nouveaux scores, 87 évaluations/rejeux. 12 SHA, 624 fixtures (528 nouvelles), 276 préfixes (deux grammaires contrôlées à chaque préfixe), deux reprises exactes (31,224 /32,124 s). 1 429 TRAIN et 1 429 MONITOR par actif sur les mois disponibles de 2019. Métriques sélectionnées, les prix et directions restent privés. Réserve fermée.

La variante J1 à 60,080% récente était le témoin retardé de sept barres. Le transfert proposé conserve sept barres, non sept jours physiques. H1 deux pairs (BTC/LTC/ETH) : rang 3/1 ou2/2, rotation et inversion identiques, rendement absolu = MAG-RANK par construction, vérification exacte sur tous les états admissibles. Comparer les têtes sur les mêmes dates, y compris les replis. 

| Actif | LAST | COUNT | GAP-RANK | GAP-LAG7 | b95 retard vs LAST | R/D retard classe0 | R/D retard classe1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56,902 | 55,510 | 55,510 | 55,510 | -2,294 | 24/0 | 0/43 |
| LTC | 53,355 | 53,355 | 52,803 | 53,135 | -0,441 | 0/0 | 0/3 |
| ETH | 55,160 | 54,392 | 54,119 | 54,256 | -2,346 | 35/44 | 37/41 |

## BTC — neuf bras

| Bras | BA | R/D vs LAST | b95 LAST | b95 COUNT | b95 GAP |
|---|---:|---:|---:|---:|---:|
| GAP-RANK | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |
| BODY-RANK | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |
| RETURN-RANK | 54,804 | 53/83 | -3,330 | -1,635 | -1,635 |
| GAP-SHARE | 55,439 | 24/44 | -2,363 | -0,212 | -0,212 |
| GAP-INV-ROT | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |
| GAP-LAG7 | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |
| GAP-MAX | 56,902 | 0/0 | 0,000 | 0,598 | 0,598 |
| GAP-JOINT | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |
| SHARE-LAG7 | 55,510 | 24/43 | -2,294 | 0,000 | 0,000 |

## Conclusion

- BTC GAP-LAG7 **55,510 %**, exactement COUNT, GAP-RANK, BODY-RANK, GAP-INV-ROT, GAP-JOINT et SHARE-LAG7, malgré 165 codes différents entre gap courant et retardé et 366 avec inversion/rotation. Les décisions corrigent 24 baisses et détériorent 43 hausses, aucun autre changement. Borne −2,294 points contre LAST (56,902 %). Les corrections classe0 observées à J1 ne se traduisent pas par une amélioration H1.
- LTC retard 53,135 %, 3 dommages de classe1, aucune réparation ; ETH 54,256 %, 35/37 réparations classe0/1 pour 44/41 dommages. GAP-MAX égale exactement LAST sur les trois actifs. 19/21/17 vecteurs distincts parmi 29 têtes ; 0 états inédits BTC et LTC pour toutes les nouvelles têtes ; 6 occurrences inédites sur les trois têtes GAP-RANK, GAP-SHARE, GAP-INV-ROT d'ETH. 0/27 bornes positives LAST. Aucun transport du gain J1, pas de promotion ni 60 % confirmé.
- Le verrou méthodologique ne compare pas une durée identique en jours, ce n'est pas une réplication temporelle indépendante de J1. Rechercher une information nouvelle plutôt que régler après coup le retard. 

[Code](run.py) · [Métriques sélectionnées](metrics.json) · [Protocole](PROTOCOL.md).
