# H1-509 LOTSPLIT
Le nombre d'échanges et leur taille moyenne pourraient ponctuer différemment la courbe. [Protocole](PROTOCOL.md) gelé avant calcul (`573dd5b`) : sur Binance Spot, compte les heures où les transactions nombreuses précèdent une forte taille moyenne, et l'inverse. 43 800 origines de CUT, 37 674 fenêtres admissibles, 36 639 ajustables. Les deux transitions représentent 28,80 % et 29,35 % des paires admissibles ; la concurrence au même instant vaut 30,94 % contre 27,06 % après déphasage. Le mot change dans 68,68 % des cas. Le volume/compte est une moyenne, pas une distribution de tailles ou une catégorie d'intervenants.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Nombre et taille, ordre réel | 55,659 % | 0,245626 |
| Taille déphasée | 55,673 % | 0,245626 |
| Volume au lieu du nombre | 55,682 % | 0,245624 |
| Marges seules | 55,686 % | 0,245624 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,056 point, IC mensuel 95 % [−0,150 ; +0,036]. Pas d'avantage de l'ordre sur témoins, ni d'amélioration directionnelle, malgré 523 décisions modifiées. Objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/lotsplit_h1.py), [métriques et empreintes](metrics.json). Fixtures volume constant à géométrie des échanges différente, changement d'échelle, trou et mutation future. Deux exécutions CPU, fichiers de résultat et prévisions locales identiques octet pour octet. Données et prédictions par origine non publiées.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.lotsplit_h1 exotic509/a
```
