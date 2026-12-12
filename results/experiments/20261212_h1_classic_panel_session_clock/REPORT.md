# H+1 · L’heure UTC n’améliore pas le panel classique

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Rejeu sur les **mêmes 43 800 heures** et **38 999** exemples d’ajustement avant 2017, même cible BTC USD et correction de référence CUT. Le témoin sans indicateur connaît l’âge des dernières clôtures H4 et D1 via l’heure UTC (aucun prix).

| Variante | Précision équilibrée | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|
| CUT | 55,714 % | — |
| Horloge seule | 55,608 % | 530 / 577 |
| Indicateurs H4+D1 | 55,804 % | 431 / 393 |
| Indicateurs + horloge | 55,739 % | 639 / 630 |

Le petit avantage brut du panel ne se reproduit pas avec l’horloge seule. Ajouter l’horloge ne fait pas mieux que les indicateurs seuls : **−0,065 point**, IC 95 % par 61 blocs mensuels **[−0,231 ; +0,103]**. Face à CUT : **+0,024 point** **[−0,137 ; +0,175]**. La fusion bat l’heure seule **[+0,013 ; +0,251]**, mais pas le repère. Le meilleur Brier du lot reste celui des indicateurs seuls. Le simple réétiquetage de l’heure ne modifie aucune décision. Rien n'est promu et le test ne prouve pas l'absence de tout effet d'horloge.

Rejeu depuis les données et le repère épinglés : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Contrôles de préfixe, clôtures et empreintes réussis ; réserve fermée, aucun déploiement.
