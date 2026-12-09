# H1-914 · WORLDFACTOR

**Factoriser le contexte multi-marchés rattrape presque toute la perte causée par les gros tuples, sans faire mieux que BTC seul.** Sur les mêmes 8 670 transitions que WORLDSUFFIX, un suffixe à neuf signes devient deux tables plus petites : chacune ajoute le dernier signe d’un marché au suffixe propre de trois signes. Les tables recombinent leurs écarts au modèle propre et réduisent le poids des cas peu vus.

| Décodeur du prochain signe (bits par symbole) | BTC/USD | ETH/BTC | PAXG/USDT |
|---|---:|---:|---:|
| Trois signes propres | **1,00353** | **1,02334** | **1,29084** |
| Suffixe mondial à neuf signes | 1,01847 | 1,03641 | 1,31117 |
| Facteurs, poids fixes | 1,00591 | 1,02499 | 1,29805 |
| Facteurs, poids ajustés au nombre d’exemples | 1,00542 | 1,02463 | 1,29412 |
| Facteurs externes retardés de 24 h | 1,00519 | 1,02591 | 1,29422 |

Sur BTC, les deux petites tables ont 22 et 24 contextes effectivement vus, contre 696 pour le suffixe complet ; le contexte en évaluation est connu pour 99,93 % et 100 % des origines, contre 83,97 %. La variante principale améliore le grand suffixe de **0,01304 bit** mais conserve **+0,00189 bit de perte contre BTC seul** (IC95 % par mois **[+0,00106 ; +0,00270]**). Le top-1 BTC reste voisin (52,51 % contre 52,63 % pour BTC seul), le décalage n’est pas battu. La factorisation corrige surtout un problème d’échantillonnage, elle ne valide pas les marchés externes comme signal. Seul le signe du bloc suivant est testé ; aucune prévision de direction sur la cible CUT, ni du token monde entier.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldfactor_h1_914.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées et réserve 2022–26 fermée.
