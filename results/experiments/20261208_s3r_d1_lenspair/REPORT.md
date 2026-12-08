# D1-429 LENSPAIR
Comparer la pente dans chaque bloc de quatre heures à la pente reliant les moyennes des blocs. [Protocole](PROTOCOL.md) gelé avant calcul (`d1118b5`), garde deux heures, 1 826 origines / 1 706 ajustables. Les pentes s'opposent dans 35,56 % des paires (39,98 % après déphasage) et dans les trois paires à la fois sur 72 fenêtres. Le mot change dans toutes les fenêtres ajustées après rotation ; une partie de la différence est continue et ne signifie pas que tous les signes changent.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| Pentes bien alignées | 53,987 % | 0,247795 |
| Rotation de la pente locale | 54,478 % | 0,247546 |
| Pente locale du bloc précédent | 54,334 % | 0,247750 |
| Marges seules | 54,156 % | 0,247747 |
| TWIN | 54,521 % | 0,247736 |

52 décisions modifiées. Écart face à TWIN −0,534 point, IC mensuel 95 % [−1,151 ; +0,053]. Le Brier légèrement meilleur de la rotation n'établit pas de pouvoir directionnel. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/lenspair_d1.py) et [métriques](metrics.json). Fixtures : trois oppositions sur un escalier, mêmes marges avec un autre alignement, échelle et suffixe. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.lenspair_d1 daily429/a
```
