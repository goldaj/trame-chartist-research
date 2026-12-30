# Transport natif H1 des demi-motifs ordinaux

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json) · [Grammaire J1](../20261230_d1_ordinal_half_motif_recurrence/REPORT.md).

**Conclusion négative.** La récurrence ordinale des demi-fenêtres ne conduit pas à une prévision utile à l'heure suivante. 4/4 BA témoins parent reproduites, 16 nouveaux scores, 20 total. 14/16 alias exacts de LAST et 0/16 bornes positives LAST ou COUNT8, 0/16 scores à 60 %. Les 16 bras sont en support complet TRAIN et CAL sur les deux fenêtres. REV est exactement AGREE, conformément à l'invariance de renversement simultané.

| Bras | Août–sept 2019 BA % | Nov–déc 2019 BA % | Borne diff. LAST (points), Août–sept | Borne diff. LAST, Nov–déc |
|---|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — |
| COUNT8 | 55,268 | 57,022 | — | — |
| AGREE | 54,954 | 57,019 | 0,000 | 0,000 |
| TIE | 54,954 | 57,019 | 0,000 | 0,000 |
| TERMINAL | 54,954 | 57,019 | 0,000 | 0,000 |
| SIGNAGREE | 54,954 | 57,019 | 0,000 | 0,000 |
| JOINT | 54,739 | 56,202 | -0,966 | -1,422 |
| ROT | 54,954 | 57,019 | 0,000 | 0,000 |
| REV | 54,954 | 57,019 | 0,000 | 0,000 |
| LAG7 | 54,954 | 57,019 | 0,000 | 0,000 |

## Diagnostic

- TIE, TERMINAL et SIGNAGREE changent de très nombreux codes par rapport à AGREE (respectivement 1120, 1006 et 673 sur 1335 en novembre–décembre) mais ne changent aucune direction par rapport à LAST. Leurs plafonds libres et dual sont exactement LAST. 
- JOINT distingue 1261 puis 1252 codes d'AGREE (alphabets de tailles différentes), support 1335/1335 dans les deux fenêtres, plafonds dual 55,694 puis 57,243 %, maximum du lot. Réalisé 54,739 puis 56,202 % sous LAST 54,954 puis 57,019 %, bornes −0,966 et −1,422 points. Récent 11R22D : classe 0 4R12D, classe 1 7R10D. Pas de compensation solide entre périodes.
- ROT et LAG7 sont également des alias de LAST, contrôles sans nouveau signal ; ROT ancien a une capacité rétrospective 55,408 %, mais pas une nouvelle décision. Le support complet ne résout donc pas le plafond. La famille a échoué en J1 et H1 ; ne pas retuner les seuils ou les tailles des fenêtres à partir de ces résultats.

## Reproductibilité

16 SHA, calendrier strict et segments, TRAIN 4215, CAL 4416, TEST 1335 chacun ; 6 561 mots ternaires, contrôles invariance affine croissante, échange/renversement, égalités et produits de différences, 364 préfixes recalculés. Deux exécutions mono-CPU, 2,267 et 2,511 s, sorties byte à byte égales SHA-256 `12287955024f8b6cd53a639f1fb1ee3794f5280dd20e4a241316854a1a75aed1`.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018S1 BTC_H1_2018T3 BTC_H1_2018T4 BTC_H1_2019
```

Arguments : archives déjà qualifiées Bitstamp USD, empreintes vérifiées. Aucune nouvelle source ni prix brut, poids ou résultat individuel. CUT par origine indisponible : témoins appariés locaux. DEV seulement, réserve 2022–26 fermée. Pas d'ordre, PnL ou conclusion financière.
