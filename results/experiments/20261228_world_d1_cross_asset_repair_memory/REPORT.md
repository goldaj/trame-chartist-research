# Mémoire croisée des réparations entre actifs à J+1

**Pas de gain transférable.** Le BTC n'atteint pas COUNT-FIX en utilisant les dernières corrections des trois pairs, malgré quatre directions nettes supplémentaires sur COUNT-ONLINE et un plafond oracle élevé. Le contraste de justesse brute n'est pas le contraste équilibré : les corrections et dégradations se répartissent différemment entre classes.

[Protocole](PROTOCOL.md) épinglé à `73d93646690cbfed0e91d57fa0134aba441316ef`, [code](run.py), [agrégats](metrics.json). 16 SHA natives vérifiées, 3 124 fixtures de partition + 3 de chronologie, 5 344 couples légaux, 39 456 contrôles d'historique de pairs (fonction appelée et vérification de dates strictes lorsque support suffisant). Toutes les décisions causales produites avant mise à jour commune. Deux replays Python identiques à l'octet, SHA-256 `7f59ce3aaba8c0a4b9d1ad0d1cb6207a12304d0f29b519614171596379506886` avant remise en forme du JSON. Pas de nouvel historique ni réserve.

| Lecture | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST-FIX | 51,005 % | 56,510 % | 58,100 % | 53,709 % | 57,362 % | 55,271 % | 56,684 % | 53,245 % |
| COUNT-FIX | 51,968 % | 53,396 % | 56,689 % | 54,332 % | 59,011 % | 55,506 % | 57,029 % | 51,533 % |
| COUNT-ONLINE | 50,855 % | 53,914 % | 56,501 % | 52,177 % | 58,637 % | 57,316 % | 56,502 % | 52,418 % |
| CANDIDATE | 51,935 % | 52,405 % | 57,059 % | 49,272 % | 57,135 % | 55,602 % | 51,417 % | 51,805 % |
| OWN-CUMUL | 51,470 % | 55,267 % | 56,169 % | 52,177 % | 58,257 % | 56,195 % | 56,372 % | 52,418 % |
| OWN-16 | 51,354 % | 54,473 % | 53,424 % | 50,045 % | 58,318 % | 56,570 % | 55,371 % | 51,577 % |
| PEER-16 | 51,735 % | 53,140 % | 56,719 % | 52,200 % | 58,526 % | 56,860 % | 53,449 % | 51,849 % |
| PEER-LAG16 | 50,855 % | 53,689 % | 56,320 % | 52,185 % | 57,638 % | 56,778 % | 54,655 % | 52,850 % |
| PEER-ANY16 | 51,603 % | 53,120 % | 57,051 % | 50,638 % | 56,982 % | 56,280 % | 54,726 % | 52,243 % |
| PEER-MAJ16 | 50,954 % | 53,101 % | 56,463 % | 50,270 % | 58,376 % | 57,413 % | 53,465 % | 51,232 % |
| ORACLE-CANDIDATE | 61,525 % | 63,222 % | 67,624 % | 62,913 % | 68,896 % | 66,463 % | 66,580 % | 63,891 % |

### Le contrôle de transfert

BTC 2020/21 COUNT-FIX 59,011 %, COUNT-ONLINE 58,637 % ; PEER-16 58,526 %, 32 réparations (2 classe 0, 30 classe 1), 28 dégradations (27 classe 0, 1 classe 1) contre l'ancre online. Malgré +4 directions nettes, BA baisse et borne contre fixe −2,737 pp, contre OWN-16 −1,854 pp et contre PEER-LAG16 −1,266 pp. Le témoin sans sens PEER-ANY16 56,982 % ; le vote PEER-MAJ16 58,376 %. Les 162 occasions (76 R et 86 H, bascules dénombrées du candidat online) donnent un oracle non causal 68,896 % : capacité sans détection.

Sur ETH, PEER-MAJ16 57,413 % contre COUNT-FIX 55,506 %, borne descriptive +0,168 pp. Mais COUNT-ONLINE seul atteint déjà 57,316 % et l'intervalle contre OWN-16 est négatif (−0,690), contre PEER-LAG16 −1,088 ; 2019 PEER-MAJ16 53,101 % inférieur à LAST-FIX 56,510 %. XRP : 2019 PEER-ANY16 améliore OWN-16 avec borne +1,107 pp mais pas COUNT-FIX, puis −13 net contre COUNT-ONLINE en 2020/21. LTC : le témoin PEER-LAG16 52,850 % supérieur au récent 51,849 % en 2020/21. Tous les oracles candidats sont >60 % mais aucun bras causal ne l'est.

**80 évaluations causales, huit oracles non causaux, un lot.** Ne pas raccourcir ou retuner la mémoire sur les mêmes dates. Score TWIN gelé descriptif, aucun ordre, prix, prédiction individuelle ou poids publié.
