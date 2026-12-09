# D1-698 · TICTRANSPORT

Sur les 30 annonces de transport, **la composition complète fait moins bien que TWIN aux deux délais**, sans que les petits écarts soient établis. À l'heure nominale puis au premier minuit UTC, elle corrige 2 décisions et en dégrade 4 ; le témoin sans identité en corrige 3 et en dégrade 2. Au délai prudent, une correction et une dégradation côté composition. Les 72,22 % de TWIN à ce délai ne concernent que 30 dates et ne valident pas l'objectif global.

| Variante | Première origine D1 | Délai prudent | Global nominal (1 826 jours) |
|---|---:|---:|---:|
| TWIN | 45,83 % | 72,22 % | 54,521 % |
| Net relatif | 41,67 % | 68,06 % | 54,461 % |
| Net avec compensation, sans identité | 50,00 % | 72,22 % | 54,580 % |
| Net/100 Md$ borné | 44,44 % | 69,44 % | 54,512 % |
| Composition complète | 37,50 % | 70,83 % | 54,402 % |

La composition change trois directions face au net seul, une au délai prudent. Écart nominal sur les 30 annonces −8,33 points (IC trimestriel [−25,84 ; +6,52]) ; écart global nominal −0,119 point (IC mensuel [−0,394 ; +0,106]). Brier légèrement meilleur que TWIN sur annonces (0,246802 contre 0,247769), sans bénéfice directionnel. Contrairement à [H1](../20261209_s3r_exotic_tictransport/REPORT.md), la composition n'est pas un alias exact du net, mais elle ne l'améliore pas de manière convaincante et ne bat pas le témoin sans identité. Ne pas réoptimiser ces dates.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/tictransport_d1.py) · [Lot](../20261209_s3r_exotic_tictransport/corpus.json) · [Métriques et sceau](metrics.json). Deux lectures identiques sans réapprentissage (0,90 et 0,86 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.tictransport_d1 daily698/a daily694/a/selection.json`, puis `b`. [Pilote D1-694](../20261209_s3r_d1_ticrelease/REPORT.md) pour reproduire le sceau. Réserve fermée ; aucun résultat de confirmation.
