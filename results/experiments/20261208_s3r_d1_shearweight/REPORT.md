# D1-438 SHEARWEIGHT
Chaque bougie a deux coordonnées, corps et mèche nette rapportés à son amplitude. L'aire orientée de chaque liaison horaire mesure leur rotation conjointe. [Protocole](PROTOCOL.md) gelé avant calcul (`c6c4c23`). 1 826 origines / 1 706 ajustables, garde deux heures. Le signe du lacet moyen change dans 842 fenêtres (49,36 %) après déphasage de la mèche.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Orientation corps–mèches | 52,919 % | 0,247884 |
| Mèches déphasées | 53,003 % | 0,247900 |
| Somme symétrique sans orientation | 52,910 % | 0,247998 |
| Marges seules | 53,063 % | 0,247923 |
| TWIN | 54,521 % | 0,247736 |

110 décisions changées. Écart −1,602 point face à TWIN, IC mensuel 95 % [−2,940 ; −0,362], contraste aux témoins recoupant zéro. Aucun gain directionnel, objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/shearweight_d1.py), [métriques](metrics.json). Fixtures : inversion du lacet, déphasage à marges fixes, causalité. Avant lecture du marché, correction du test d'échelle pour comparer séparément des tableaux de dimensions différentes ; deux exécutions CPU complètes ensuite, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.shearweight_d1 daily438/a
```
