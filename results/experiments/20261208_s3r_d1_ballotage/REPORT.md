# D1-427 BALLOTAGE
Faire voter les 32 mots historiques les plus proches du token actuel, avec un décodeur non bayésien. [Protocole](PROTOCOL.md) gelé avant calcul (`e9621aa`). 1 826 origines / 1 706 ajustables, garde deux heures. Un premier voisin identique apparaît pour 26 mots ordonnés (1,52 %) contre 1 669 mots triés par moitié (97,83 %). À géométrie ordonnée, le premier voisin diffère en moyenne sur 2,00 des 16 lettres ; 2,02 avec les rotations. L'ordre change 609 décisions par rapport au tri, pas seulement la couverture du vocabulaire.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| 32 voisins, ordre vrai | 51,259 % | 0,250393 |
| 32 voisins, phases tournantes | 52,573 % | 0,248925 |
| 32 voisins, tri par moitié | 51,106 % | 0,251044 |
| Résidu uniforme | 53,226 % | 0,248209 |
| TWIN | 54,521 % | 0,247736 |

Écart face à TWIN −3,262 points (IC mensuel apparié 95 % [−5,589 ; −0,534]). Les écarts aux trois témoins recoupent zéro. Même un quasi-voisin parfait sur les marges n'est pas un bon correcteur dans ce test. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/ballotage_d1.py) et [métriques](metrics.json). Fixtures : même histogramme et voisin différent, ex æquo réglé par date, causalité des traits et des labels. Deux exécutions CPU, fichiers agrégés et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ballotage_d1 daily427/a
```
