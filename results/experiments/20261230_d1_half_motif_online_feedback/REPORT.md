# J+1 · retour du vrai token sur les motifs ordinaux de demi-fenêtres

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json) · [Parent statique](../20261230_d1_ordinal_half_motif_recurrence/REPORT.md).

**Conclusion négative pour le seuil de 60 %.** Le feedback du vrai label après chaque clôture répare une grande partie de la dégradation causée par la mise à jour initiale TRAIN+CAL d'AGREE, mais ne dépasse pas un LAST comparable. 60/60 BA parent identiques, 120 nouveaux scores, 180 avec rejeux. 12/90 modes actualisés à borne positive sur leur propre gel ; 0/90 positives ensemble sur LAST et COUNT8 statiques. Seul COUNT8 gel TRAIN+CAL 2015 est positif sur les deux (56,571 %, donc sans feedback). Aucun des 120 scores ≥60 %. 

## BA sur les mêmes cibles (%)
Chaque cellule : **FROZEN-TC / EXPAND / ROLL180 / DELAY7** ; référentiels statiques du parent conservés à côté dans les agrégats.

| Fenêtre | n | LAST | COUNT8 | AGREE | SIGNAGREE | JOINT |
|---|---:|---|---|---|---|---|
| 2015 | 365 | 44,059 / 43,310 / 55,941 / 55,941 | 56,571 / 56,721 / 53,880 / 51,735 | 44,873 / 48,831 / 56,473 / 56,739 | 50,092 / 49,824 / 51,671 / 52,850 | 48,362 / 49,527 / 53,034 / 53,100 |
| 2016 | 366 | 46,932 / 51,026 / 50,952 / 50,641 | 55,256 / 55,256 / 50,888 / 50,989 | 52,692 / 51,832 / 49,432 / 49,277 | 49,927 / 49,286 / 47,344 / 47,985 | 51,896 / 50,147 / 49,121 / 48,324 |
| 2017 | 365 | 46,597 / 48,317 / 49,270 / 49,731 | 49,180 / 49,379 / 54,264 / 52,897 | 50,058 / 50,058 / 47,932 / 49,530 | 51,681 / 51,834 / 46,626 / 46,027 | 50,195 / 49,088 / 51,635 / 50,053 |
| 2018 | 365 | 44,368 / 50,140 / 52,053 / 52,053 | 50,620 / 53,218 / 51,051 / 51,900 | 48,151 / 48,151 / 51,026 / 50,715 | 50,994 / 50,188 / 50,740 / 50,182 | 46,318 / 44,400 / 51,089 / 52,206 |
| 2019 | 365 | 51,005 / 51,005 / 49,575 / 49,525 | 50,506 / 50,506 / 47,166 / 45,836 | 47,818 / 50,491 / 48,843 / 46,932 | 48,047 / 47,947 / 53,232 / 53,465 | 48,494 / 48,843 / 51,151 / 48,924 |
| 2020–21 | 731 | 57,362 / 57,362 / 57,362 / 57,362 | 53,069 / 53,069 / 51,953 / 51,347 | 44,722 / 55,468 / 53,222 / 52,468 | 56,549 / 56,549 / 53,100 / 53,624 | 51,515 / 51,672 / 53,578 / 54,004 |

### Mécanisme observable sur 2020–21
- AGREE gel TRAIN+CAL 44,722 % versus parent TRAIN seul 51,377 %. EXPAND améliore à **55,468 %**, borne appariée sur son propre gel +6,121 points, mais sous LAST **57,362 %** (borne −4,349 points) et sans borne positive contre COUNT8 52,992 % (−0,716). Sur le LAST comparable, 19 réparations / 37 dégradations ; classe 0 18R/3D, classe 1 1R/34D. Support 731/731 ; la couverture ne suffit pas.
- AGREE ROLL180 53,222 % et DELAY7 52,468 % : amélioration du gel propre, non des deux témoins. Le témoin retardé est meilleur que la mise à jour immédiate sur certains anciens plis (2015 AGREE ROLL180 56,473 % et DELAY7 56,739 %), donc pas de gain directionnel stable.
- SIGNAGREE 56,549 % en FROZEN-TC et EXPAND, directions exactement identiques ; aucun bénéfice du retour des labels. Sous LAST, borne −3,012 points. JOINT EXPAND 51,672 %, ROLL180 53,578 %, DELAY7 54,004 %, toutes bornes négatives versus gel et LAST. Le signal complexe n'est pas sauvé par un historique plus court.
- LAST reste 57,362 % pour les quatre modes récents. L'amélioration apparente d'AGREE au fil du test n'établit donc pas une meilleure prévision du prochain token que ce témoin. Il ne faut pas sélectionner la fenêtre de mise à jour a posteriori.

## Reproductibilité
6 561 motifs exhaustifs, 116 préfixes des features, 120 coupes de préfixe et 120 perturbations du label présent/futur (invariantes), parité 60/60. Deux exécutions V8, 14.168 et 14.186 s, agrégats identiques FNV-1a 64 `79f9d563b58fd01`. Les labels sont injectés après leur observation : le dernier index admissible est d−1 (DELAY7 : d−7). 

`node run.js /chemin/vers/csv-BTC-tronque-lignes-1-3654.csv`

Uniquement le [CSV historique épinglé](https://github.com/goldaj/trame-chartist-research/blob/17f987a290a2470940c07cc83e5f6fa05072f56a/research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv), lignes 1–3654. Aucun accès à la réserve 2022–26, aucun prix, poids ni résultat individuel publié. Pas de comparaison par origine à TWIN/CUT faute de vecteur apparié. Étude exploratoire, aucun modèle promu.
