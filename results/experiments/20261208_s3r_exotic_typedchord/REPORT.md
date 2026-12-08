# H1-519 TYPEDCHORD
Quand les extrémités d'une triade ont un signe commun, son centre peut répéter, contredire ou rester neutre. [Protocole](PROTOCOL.md) gelé avant calcul (`5386219`), 43 800 origines, 43 056 ajustables. 47,74 % des triades activent ce parent. Déphaser les centres change 26 096 résumés (60,61 %) avec les mêmes marges, et détailler le type du centre change 255 décisions par rapport au parent seul.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| Centre typé | 55,636 % | 0,245571 |
| Centres déphasés | 55,614 % | 0,245558 |
| Parent seul | 55,592 % | 0,245572 |
| Marges seules | 55,584 % | 0,245571 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,078 point, IC mensuel 95 % [−0,209 ; +0,062]. Tous les autres contrastes recoupent également zéro. Le contrôle de rotation garde quatre champs ajoutés et conserve les marges, le témoin parent est volontairement plus petit. Signatures effectivement distinctes, aucun avantage de direction établi. Objectif 60 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/typedchord_h1.py), [métriques](metrics.json). Fixtures : trois types, centre déphasé à marges fixes et causalité. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.typedchord_h1 exotic519/a
```
