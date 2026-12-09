# D1-715 TRIPLETSTRESS · L'accent du milieu ne rend pas l'alternance prédictive

**52,547 %** pour l'alternance accentuée, contre **53,123 %** si les accents des triplets sont décalés de deux positions et **54,521 %** pour TWIN. Écart vs le décalage : −0,576 point, IC95 % par mois **−2,363 à +1,233** ; pas de gain établi.

| Lecture | J+1 | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Alternance avec accent réel | 52,547 % | 0,248286 | 136 / 168 |
| Alternance et accents décalés | 53,123 % | 0,247797 | 154 / 176 |
| Accent quelconque, non conditionné à l'alternance | 51,648 % | 0,248984 | 144 / 196 |
| Alternance seule | 52,334 % | 0,248295 | 102 / 142 |

**2 720 sur 8 017 alternances** sont accentuées, soit **33,93 %**. Au moins une apparaît sur **80,45 %** des jours. L'accent a donc une couverture suffisante pour ne pas disparaître de la représentation et change 194 directions face aux marges. La définition exige un milieu dont l'amplitude est strictement supérieure aux deux voisines ; on ne connaît l'accent qu'à la fermeture du triplet. Elle ne modifie pas les bougies déjà émises. Contrôles synthétiques d'orientation, de préfixe et d'unité. Les triplets se chevauchent ; on ne les traite pas comme observations indépendantes.

1 826 jours de référence Bitstamp 2017–21, 1 706 ajustés et 120 gardent TWIN. Seuil et embargo inchangés, réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/tripletstress_d1_715.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/tripletstress_d1_715.py daily715/a`.
