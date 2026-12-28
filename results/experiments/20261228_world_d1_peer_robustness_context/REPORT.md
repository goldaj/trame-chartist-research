# J+1 · Consensus des pairs robuste au retrait d'une variation

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/a672ef6ceea04dd512995399fce91ce84345456f/results/experiments/20261228_world_d1_peer_robustness_context/PROTOCOL.md). 96 évaluations (12 bras × quatre actifs × deux fenêtres), 15 625 fixtures exactes, 1 990 différences entre ROB et UNIT. 16 fichiers natifs vérifiés, 330 puis 695 TRAIN, 365 puis 731 dates DEV communes. Deux replays identiques, SHA-256 `7fd3bdf93813e44948ca62755beabcda4335f23d0614d860e2bda7ff077ba828`. BTC COUNT reproduit 51,968 % puis 59,011 % sur mêmes cohortes ; il ne s'agit pas d'une comparaison TWIN appariée. Réserve fermée.

| Cible/fenêtre | N | LAST | COUNT | OWN-R | OWN-U | OWN-N | PEER-R | PEER-U | PEER-N | PEER-L | JOINT-R | JOINT-U | JOINT-L |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 365 | 51,005 | 51,968 | 49,130 | 48,712 | 48,499 | 53,381 | 50,442 | 47,201 | 48,646 | 52,986 | 49,379 | 49,295 |
| BTC 2020–21 | 731 | 57,362 | 59,011 | 57,482 | 53,752 | 59,357 | 52,689 | 47,667 | 56,091 | 50,137 | 56,369 | 51,736 | 49,898 |
| ETH 2019 | 365 | 56,510 | 53,396 | 56,080 | 52,709 | 53,209 | 53,492 | 51,219 | 57,442 | 52,856 | 52,854 | 49,367 | 52,336 |
| ETH 2020–21 | 731 | 55,271 | 55,506 | 55,850 | 55,505 | 56,212 | 56,211 | 53,060 | 55,879 | 55,630 | 56,722 | 53,599 | 53,502 |
| XRP 2019 | 365 | 58,100 | 56,689 | 57,594 | 56,463 | 59,480 | 52,081 | 53,884 | 58,341 | 51,863 | 51,629 | 51,531 | 53,145 |
| XRP 2020–21 | 731 | 56,684 | 57,029 | 58,774 | 54,849 | 56,258 | 55,780 | 56,739 | 57,064 | 56,054 | 55,395 | 55,845 | 56,003 |
| LTC 2019 | 365 | 53,709 | 54,332 | 50,766 | 52,688 | 56,104 | 50,188 | 55,473 | 52,065 | 53,821 | 50,053 | 51,899 | 53,604 |
| LTC 2020–21 | 731 | 53,245 | 51,533 | 51,808 | 52,876 | 51,441 | 52,582 | 50,788 | 54,790 | 50,878 | 51,168 | 55,151 | 52,830 |

**BTC 2020/21.** L'état de consensus ROB diffère d'UNIT/NET et du retard sur 429/495/397 origines. Pourtant PEER-ROB 52,689 % contre COUNT 59,011 %, 122 réparations et 169 dégradations ; borne appariée −10,619 pp. JOINT-ROB 56,369 %, OWN-ROB 57,482 %. OWN-NET donne 59,357 % (+1 réponse brute, 73R/72H) mais borne −2,248 pp contre COUNT ; cette augmentation ponctuelle n'est pas confirmée et perd en 2019. La robustesse propre de XRP 58,774 % (+13 réponses) ne bat pas COUNT avec borne positive (−0,555 pp). Le meilleur score d'ensemble reste inférieur à 60 %.

PEER-NET, sans filtrage de robustesse, gagne face à COUNT pour ETH 2019 (57,442 vs 53,396, +15 réponses, borne +0,455 pp) et LTC 2020/21 (54,790 vs 51,533, +23, borne +0,658), mais bornes face à LAST −2,868 et −1,293 pp, et effet non transporté. À noter : le témoin PEER-LAG porte sur ROB retardé, non NET retardé ; ne pas attribuer le contraste NET/PEER-LAG au seul délai. Aucun apport établi du contexte robuste. Aucun signal ou promotion, aucun prix, poids ou résultat par origine publié.

Rejouer `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>` avec les 16 fichiers natifs déjà qualifiés et les hashes dans le programme. [Métriques](metrics.json).