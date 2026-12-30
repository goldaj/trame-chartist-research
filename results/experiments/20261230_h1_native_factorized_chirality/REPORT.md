# Transport H1 natif du triplet ordinal et de sa factorisation

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json) · [Grammaire J1](../20261230_d1_ordinal_triplet_chirality/REPORT.md) · [Factorisation J1](../20261230_d1_conditional_factorized_chirality/REPORT.md).

**Conclusion négative**, indépendante au sens d'une autre fréquence et d'autres fenêtres d'évaluation natives (non indépendantes au sens statistique de tous les résultats de prix). 4/4 BA des témoins parents reproduites, 32 nouveaux scores (16 grammaires, 16 décodages factorisés), total 36. 30/32 alias exacts de LAST, 0/32 bornes positives LAST ou COUNT8, 0/32 ≥60 %. Toutes les variantes factorisées ont le support intégral 1335/1335 dans les deux fenêtres ; les changements de probabilité ne modifient **aucune des 2670 décisions** par variante.

| Bras | Août–sept 2019 BA % | Nov–déc 2019 BA % | Borne diff. LAST (points), Août–sept | Borne diff. LAST, Nov–déc |
|---|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — |
| COUNT8 | 55,268 | 57,022 | — | — |
| PARITY | 54,954 | 57,019 | 0,000 | 0,000 |
| MID | 54,954 | 57,019 | 0,000 | 0,000 |
| MONO | 54,954 | 57,019 | 0,000 | 0,000 |
| COUPLE | 54,954 | 57,019 | 0,000 | 0,000 |
| JOINT | 54,855 | 57,207 | -0,722 | -0,414 |
| PARITY-ROT | 54,954 | 57,019 | 0,000 | 0,000 |
| PARITY-REV | 54,954 | 57,019 | 0,000 | 0,000 |
| PARITY-LAG7 | 54,954 | 57,019 | 0,000 | 0,000 |
| SINGLE | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD2 | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD3 | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD4 | 54,954 | 57,019 | 0,000 | 0,000 |
| HALF2 | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD2-ROT | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD2-REV | 54,954 | 57,019 | 0,000 | 0,000 |
| ADD2-LAG | 54,954 | 57,019 | 0,000 | 0,000 |

## Diagnostic

- LAST 54,954 puis 57,019 %, COUNT8 55,268 puis 57,022 %. JOINT seul change la décision : 28 modifications (14 réparations de classe 0, 14 dégradations de classe 1) puis 29 (16R0/13D1). BA 54,855 puis 57,207 %, borne diff. LAST −0,722 puis −0,414 point ; diff. COUNT8 −1,001 puis −0,422. Le gain ponctuel n'est pas robuste.
- JOINT distingue 1307 puis 1306 codes de PARITY (alphabets de tailles différentes), 1335/1335 cellules d'origine en support TRAIN et TRAIN/CAL dans les deux fenêtres, plafond soutenu 55,952 puis 57,550 %. Le support et le plafond n'autorisent pas 60 % ici ; les autres codes primitifs n'atteignent pas ce plafond.
- Toutes les variantes factorisées ont exactement les décisions LAST et support intégral. En novembre–décembre leur NLL équilibrée varie (SINGLE 0,682748, ADD2 0,684014, HALF2 0,683533, ADD2-LAG 0,686723). Ces écarts de probabilité ne fournissent aucune correction utile au seuil fixé. La permutation REV est un alias et SINGLE reproduit PARITY.

## Contrôles

16 SHA des fichiers annuels/mensuels vérifiés, 78 125 fixtures ordinales (calcul des inversions indépendant), 364 préfixes recalculés, TRAIN 4215, CAL 4416, 1335 cibles par TEST. Deux exécutions mono-CPU, 4,733 et 4,307 s, comparées octet pour octet ; SHA-256 `b476a99a957f5f6826f024f49a08fb9e322ee97d77c3bdc7a866b9bdc4c0ef7c`. Comparaisons entières exactes pour la factorisation. Aucun prix ou vecteur de prédictions publié.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018S1 BTC_H1_2018T3 BTC_H1_2018T4 BTC_H1_2019
```

Arguments : répertoires qualifiés des mois Bitstamp natifs déjà disponibles, vérifiés SHA. Aucune nouvelle donnée, réserve 2022–26 fermée. Comparaison aux témoins appariés faute de vecteur CUT par origine ; aucun ordre, PnL ou conclusion de rentabilité. Famille non retenue ; ne pas retuner sur ces deux fenêtres.
