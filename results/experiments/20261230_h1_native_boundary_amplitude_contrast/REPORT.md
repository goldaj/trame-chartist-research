# Amplitude frontale native BTC H1 — transport sans rééchantillonnage

**Verdict : non promu.** [Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/tree/e398532fb44c65e52c41e4ab8f21ebcd0638d483/results/experiments/20261230_h1_native_boundary_amplitude_contrast/), 20/20 BA parent exactes, 16 scores nouveaux, 36 évaluations/rejeux. Tous les huit nouveaux bras, sur deux fenêtres, donnent **exactement LAST**, sans aucune décision changée sur 2 670 heures. Nouvelle représentation, aucune nouvelle décision. Réserve fermée.

| Règle | BA août–sept % | BA nov.–déc. % | Plafond double août–sept % | Plafond double nov.–déc. % |
|---|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — |
| COUNT8 | 55,268 | 57,022 | — | — |
| END-AMP | 54,954 | 57,019 | 55,111 | 57,019 |
| MID-AMP | 54,954 | 57,019 | 55,112 | 57,258 |
| SIGNED-AMP | 54,954 | 57,019 | 55,022 | 57,521 |
| FLUX-AMPMAG | 54,954 | 57,019 | 56,656 | 57,740 |
| AMP-PAIR | 54,954 | 57,019 | 54,954 | 57,081 |
| ROT-AMP | 54,954 | 57,019 | 55,273 | 57,019 |
| LAG-AMP | 54,954 | 57,019 | 54,954 | 57,019 |
| REV-AMP | 54,954 | 57,019 | 55,111 | 57,019 |

Les codes END/rang diffèrent sur 596/1 335 et 574/1 335 ; END/MID sur 779/1 335 et 818/1 335. Les répartitions des cases END-AMP sont 422/260/0/241/412 et 438/245/0/222/430. Tous les nouveaux bras ont soutien double complet 1 335/1 335, donc l'absence de changement ne vient pas d'une absence de support. 0R/0D dans les deux classes et toutes les variantes. Borne de gain LAST 0, COUNT8 −0,632 et −0,157 pp. Le meilleur plafond double, FLUX-AMPMAG 56,656/57,740 %, reste sous 60 %. REV relabel exact 2/2. 16/16 alias LAST, 0/16 bornes positives LAST/COUNT, 0/16 BA ≥60 %. Pas de retuning.

J1 END-AMP 2019 a donné 56,138 %, non confirmé en 2020–21 ; ce transport H1 ne reproduit aucun gain. Le retard de 7 bougies correspond à 7 heures et non 7 jours. Comparaisons descriptives aux CUT 55,308 % H1 et TWIN 56,317 % J1 sans vecteurs exacts appariés.

## Reproduction

16 SHA de données, calendrier et OHLC validés, 4 215 TRAIN, 4 416 CAL, 1 335 TEST × 2 ; 19 683 fixtures ternaires et contre-exemple, symétrie vis-à-vis du miroir, réversion et échelle, 364 contrôles de préfixe. Deux exécutions identiques (7,670 et 7,721 s, une CPU, timeout 60 s). SHA-256 de sortie indentée `b002ec49d20b1e1f19ecfb16ff52c9bb321d149f76d7b58cd59b19826a2e4380`. Code et agrégats publiés, sérialisation différente. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018H1 BTC_H1_2018Q3 BTC_H1_2018Q4 BTC_H1_2019`. Aucun prix ou résultat individuel, aucun ordre, aucune réserve 2022–26.
