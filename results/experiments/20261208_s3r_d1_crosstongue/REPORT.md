# D1-428 CROSSTONGUE
Le désaccord de direction entre BTC/USD et BTC/EUR délimite les clauses. [Protocole](PROTOCOL.md) gelé avant calcul (`c7ae30e`), un jour de garde, 1 826 origines / 1 706 ajustables. Dans 887 fenêtres (52,0 %), aucun désaccord ; seulement 291 (17,1 %) ont une clause close. Les rotations ont 7,73 frontières en moyenne contre 0,72 en vrai. Elles préservent les marges, mais pas la durée ni la fréquence des clauses, donc ne suffisent pas à isoler l'ordre.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Frontières véritables | 51,952 % | 0,248304 |
| Frontières déphasées | 52,834 % | 0,248302 |
| Nombre de désaccords et marges | 52,470 % | 0,247979 |
| Marges seules | 52,444 % | 0,247988 |
| TWIN | 54,521 % | 0,247736 |

323 décisions modifiées. Écart face à TWIN −2,569 points (IC mensuel apparié 95 % [−4,574 ; −0,639]). Les écarts aux trois témoins recoupent zéro. Pas d'avantage à interpréter comme un effet de l'euro ; les deux séries viennent de la même place et le pilote ne mesure aucune prime d'arbitrage. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/crosstongue_d1.py) et [métriques](metrics.json), données BTC/EUR issues du cache EUROVIEW. Fixtures : marges fixes et âge changé, fragment non fermé, futur et trou. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.crosstongue_d1 daily428/a
```
