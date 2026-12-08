# H1-462 · MINESCAPE : un mot mieux découpé ne donne pas une meilleure direction

Pour lire la séquence des 16 dernières heures, une paire de même signe ou un triplet alterné peut former un bloc gratuit ; une lettre seule coûte un échappement. Rechercher toutes les lectures de coût minimal réduit le nombre moyen d’échappements de 2,35 à 2,08, soit 11,5 % de moins que la lecture gloutonne. Il reste plusieurs lectures optimales dans 67,07 % des fenêtres et un suffixe admissible ouvert dans 67,66 %. L’ordre permuté atteint un coût de 2,05 : l’avantage de coût n’est pas spécifique à l’ordre historique.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| MINESCAPE | 55,561 % | 0,245570 |
| Lecture gloutonne | 55,583 % | 0,245572 |
| Ordre permuté | 55,553 % | 0,245571 |
| Marges simples | 55,579 % | 0,245567 |

Aucun avantage face aux trois témoins. Le contraste à CUT est −0,153 point (IC apparié mensuel [−0,297 ; −0,007]). Le coût est une mesure de la lecture dans ce dictionnaire fixe, pas un score de prévisibilité du prochain token ou de la direction.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/minescape_h1.py), [agrégats](metrics.json). Deux répliques identiques ; exemple non glouton, préfixes immuables dans une fenêtre ancrée, suffixe ouvert et garde vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/minescape_h1.py exotic462/a`. Réserve fermée ; pas de sortie par origine.
