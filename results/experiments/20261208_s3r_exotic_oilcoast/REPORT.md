# H1-514 OILCOAST
Croiser la surprise du différentiel Brent–WTI avec les ratios corps et mèches de Bitcoin. [Protocole](PROTOCOL.md) gelé avant calcul (`118e8f1`) ; observation au moins 10 jours derrière l'origine, export rétrospectif non équivalent à un millésime de publication. 43 800 origines, 43 777 admissibles, 42 361 ajustables, **1 203 cotations conjointes** (les répétitions horaires n'en sont pas de nouvelles). La surprise diffère du témoin retardé dans 15 484 heures ajustables (36,55 %). L'interaction déplace 134 décisions par rapport à l'additif.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Interaction contemporaine après garde | 55,567 % | 0,245606 |
| Interaction retardée d'une séance | 55,555 % | 0,245605 |
| Additif | 55,553 % | 0,245604 |
| OHLC seul | 55,582 % | 0,245610 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,147 point, IC mensuel 95 % [−0,270 ; −0,031], et aucune attribution propre de l'interaction au-delà des témoins. 60 % non atteint, aucun accès réserve.

[Code](../../../research/token_grammar/oilcoast_h1.py), [métriques et empreintes](metrics.json). Fixtures : prix de signe contraire, porte temporelle, retard, invariance au suffixe. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet ; aucun prix ou prévision individuelle publié.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.oilcoast_h1 exotic514/a
```
