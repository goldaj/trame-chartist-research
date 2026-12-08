# H1-516 KURTOSISFOLD
Le corps le plus grand d'un mot de deux heures arrive-t-il avant ou après, et comment cette asymétrie se combine-t-elle avec la direction du mot ? [Protocole](PROTOCOL.md) gelé avant calcul (`dbbd1fd`). Poids signé de puissance quatre, pas une kurtosis statistique. 43 800 origines, 43 056 ajustables. 20,21 % des paires dépassent 0,75 d'asymétrie absolue ; la puissance change 348 directions par rapport au produit linéaire. Le déphasage change tous les mots ajustables, sans évacuer leurs marges.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Puissance 4 signée | 55,657 % | 0,245602 |
| Poids linéaire | 55,631 % | 0,245596 |
| Puissance 4 déphasée | 55,664 % | 0,245610 |
| Marges seules | 55,662 % | 0,245614 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,057 point, IC mensuel 95 % [−0,163 ; +0,050]. L'accentuation des fortes asymétries n'aide ni face aux marges ni face au déphasage. Aucun objectif atteint, réserve hors essai.

[Code](../../../research/token_grammar/kurtosisfold_h1.py), [métriques](metrics.json). Fixtures : marges fixes et alignement changé, échelle et suffixe. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.kurtosisfold_h1 exotic516/a
```
