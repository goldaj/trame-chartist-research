# D1-370 · BRIDGEWORD : un retour confirmé à faible volume n’améliore pas la direction

Pour distinguer un changement durable d’un écart d’une heure, la grammaire émet un signe seulement après avoir observé les trois lettres du motif. Le filtre de volume conserve 1 637 des 6 765 motifs bruts (24,2 %), dans 912 des 1 706 fenêtres ajustables. Les 903 fins de fenêtre dont les deux derniers signes sont différents restent marquées comme ambiguës, sans tirer de conclusion d’une bougie suivante.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Motifs à faible volume central | 52,470 % | 0,247678 |
| Motifs sans filtre de volume | 53,402 % | 0,247736 |
| Filtre avec volumes permutés | 53,487 % | 0,247680 |
| Marges simples | 53,232 % | 0,247641 |

Le filtre modifie 291 décisions et perd −2,051 points contre TWIN (IC apparié mensuel [−3,833 ; −0,443]). Il ne fait pas mieux que les motifs sans filtre ni que les volumes permutés. Le Brier légèrement meilleur que TWIN ne résiste pas aux marges simples et ne démontre aucun gain de direction.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/bridgeword_d1.py), [agrégats](metrics.json). Deux répliques identiques ; délai de confirmation, séparation et garde testés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bridgeword_d1.py daily370/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
