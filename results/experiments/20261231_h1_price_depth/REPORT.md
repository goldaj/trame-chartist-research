# H+1 — profondeur historique du prix

[Protocole](PROTOCOL.md) épinglé `1bb9ed5865c7533d07647ed079c954a3bc87da50`; [code](run.py), [agrégats](metrics.json). 16 SHA, 364 préfixes, 1024 fixtures (456/691/609 distinctions de code vs témoin). Deux reprises CPU1 21,330/21,657 s, JSON brut identique SHA256 `97719a4af5ac4f454d58fb97e3a1c4d7279ad7203680603dd3e51f4197a1c3ec`. Parité exacte des 148 agrégats parent. 12 nouveaux scores, 160 évaluations/rejeux, sans accès réserve.

**Résultat légèrement meilleur en estimation brute, pas confirmé.** DEPTH-RANGE 55,326 % puis 57,288 % contre LAST 54,954/57,019 et COUNT8 55,268/57,022. Les deux fenêtres réparent chacune 14 non-hausses et endommagent 8 puis 10 hausses. Les bornes relatives à LAST −0,065/−0,218 pp et COUNT8 −0,507/−0,230 pp ne sont pas positives. Le témoin décalé reproduit LAST. Le cap rétrospectif sous double soutien atteint 56,237/57,916 %, inférieur à 60 % même avec sélection parfaite par ces seules cellules. Corps et corps décalé exacts LAST ; différence fourchette-corps modestement positive puis légèrement négative. 8/12 alias LAST, 0/12 borne positive LAST ou COUNT, 0 BA/cap≥60. Pas de promotion. Point utile : une représentation différente peut désormais changer des décisions dans les deux fenêtres sans avoir assez de précision ni de capacité. Ne pas augmenter le nombre d'intervalles après avoir vu les scores.

## 2019AugSep

| Bras | BA % | R/D | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| DEPTH-RANGE | 55.326 | 14/8 | -0.065 | -0.507 | 56.237 | 1335/1335 |
| LAG-DEPTH-RANGE | 54.954 | 0/0 | 0.000 | -0.632 | 55.657 | 1335/1335 |
| DEPTH-BODY | 54.954 | 0/0 | 0.000 | -0.632 | 55.611 | 1327/1335 |
| LAG-DEPTH-BODY | 54.954 | 0/0 | 0.000 | -0.632 | 54.954 | 1327/1335 |
| DEPTH-TAIL-ONLY | 55.097 | 7/5 | -0.252 | -0.676 | 55.097 | 1334/1335 |
| LAG-DEPTH-TAIL-ONLY | 54.954 | 0/0 | 0.000 | -0.632 | 55.883 | 1334/1335 |

## 2019NovDec

| Bras | BA % | R/D | Borne LAST pp | Borne COUNT pp | Cap double % | Soutien double |
|---|---:|---:|---:|---:|---:|---:|
| DEPTH-RANGE | 57.288 | 14/10 | -0.218 | -0.230 | 57.916 | 1335/1335 |
| LAG-DEPTH-RANGE | 57.019 | 0/0 | 0.000 | -0.157 | 57.270 | 1335/1335 |
| DEPTH-BODY | 57.019 | 0/0 | 0.000 | -0.157 | 57.019 | 1325/1335 |
| LAG-DEPTH-BODY | 57.019 | 0/0 | 0.000 | -0.157 | 57.019 | 1325/1335 |
| DEPTH-TAIL-ONLY | 57.017 | 11/11 | -0.635 | -0.667 | 57.332 | 1335/1335 |
| LAG-DEPTH-TAIL-ONLY | 57.019 | 0/0 | 0.000 | -0.157 | 57.579 | 1335/1335 |

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <2018H1> <2018Q3> <2018Q4> <2019>` ; archives JSON mensuelles dont SHA vérifiées dans le code. Les fichiers sources et sorties unitaires ne sont pas publiés. CUT descriptif sans vecteurs exacts. Aucun score hors échantillon indépendant ni rentabilité.
