# D1-816 · NEUTRALHINGE

**Traiter une minute échangée de forme neutre comme ponctuation ne suffit pas à sauver l’entraînement ancien.** Le pivot autorise une transition entre deux lettres voisines à condition que sa seule voie signée soit commune aux deux lettres. On exige au moins un tel pivot dans la boucle avant de fermer sur un saut diagonal direct. L’absence d’échange ne devient pas une ponctuation. Sur la fixture minimale, inverser le signe du pivot, le doubler ou le remplacer par une absence empêche la fermeture.

| Règle | TRAIN 2015–16 (711 j) | TRAIN 2013–16 (1 441 j) | MONITOR (1 826 j) |
|---|---:|---:|---:|
| Pivot concordant, M1 | 1 | 3 (0,21 %) | 208 (11,39 %) |
| Pivot concordant, M5 | 6 | 17 (1,18 %) | 20 (1,10 %) |
| Pivot dont le signe est ignoré, M1 | 3 | 10 (0,69 %) | 354 (19,39 %) |
| Pivot de signe opposé, M1 | 2 | 6 (0,42 %) | 161 (8,82 %) |
| GRAYCHORD sans pivot, M1 | 5 | 12 (0,83 %) | 716 (39,21 %) |

Aucun bras n’atteint les 40 fermetures TRAIN prérequises. Les 1 826 prédictions restent donc exactement celles de **TWIN (54,521 %)** : ce n’est pas un score acquis par la grammaire. Le test exigeait un pivot pour isoler sa contribution ; il ne mesure pas combien de fermetures seraient récupérées si on l’autorisait simplement sans l’exiger. Le mécanisme est nouveau mais n’entre pas au registre des grammaires ajustées. Davantage d’historique ne compense pas une syntaxe dont presque aucun exemple ancien ne ferme.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/neutralhinge_d1_816.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques, métriques et archive privée comparées octet pour octet. Réserve 2022–26 fermée. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/neutralhinge_d1_816.py /tmp/trame-neutralhinge
```
