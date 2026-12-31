# Dispersion relative d'annulation entre actifs

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/1fca7c496b973ad592d01c2b509b9044e43b72b3) ; 64 évaluations/rejeux,16/16 témoins exacts,48 autres dont 24 retardées. 16 fichiers SHA, 6 561 mots synthétiques, distinctions 528/454/824 contre rotation de construction des pairs, 188 préfixes, deux reprises identiques 1,551/1,422 s, SHA256 ec3829545a81bf7e1ab4e282d36ba27240d5d3b84649dc201f6e85d60e12b86c. Réserve fermée.

| Actif / période | LAST | COUNT | PEER-LIFO | LAG-LIFO | PEER-FIFO | LAG-FIFO | PEER-GAP | LAG-GAP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.651 | 51.005 | 51.306 | 50.754 | 55.393 | 54.647 | 51.405 |
| BTC 2020–21 | 57.362 | 57.365 | 57.362 | 54.999 | 55.861 | 55.208 | 56.157 | 52.156 |
| ETH 2019 | 56.510 | 52.652 | 56.510 | 53.170 | 56.178 | 55.196 | 55.746 | 50.544 |
| ETH 2020–21 | 55.271 | 57.356 | 55.271 | 55.104 | 54.344 | 54.319 | 55.893 | 54.138 |
| XRP 2019 | 58.100 | 56.267 | 58.100 | 58.100 | 56.124 | 49.314 | 55.362 | 58.100 |
| XRP 2020–21 | 56.684 | 55.998 | 56.684 | 56.684 | 55.303 | 49.273 | 55.126 | 56.684 |
| LTC 2019 | 53.709 | 54.557 | 53.709 | 53.709 | 53.131 | 52.192 | 49.047 | 52.267 |
| LTC 2020–21 | 53.245 | 51.372 | 53.245 | 53.245 | 51.379 | 51.547 | 52.718 | 53.536 |

BA en %. **BTC PEER-GAP récent 56,157 % vs LAST57,362 COUNT57,365 et LAG52,156** : 43R/44D contre LAST, toutes réparations en hausse et tous dommages en non-hausse, borne −2,869/−3,996 vs LAST/COUNT. Contre retard 98R64D, +1,297 pp borne, 258 codes distincts, support646/731. 2019 PEER-GAP54,647 vsLAST51,005, b+.104, mais −.991 COUNT,−.398 retard. PEER-LIFO récent exact LAST, avantage contre retard +.917, aucun gain sur témoin simple. XRP PEER-FIFO 56,124 puis55,303 contre retard49,314/49,273 (bornes +2,689/+2,474), mais <LAST58,100/56,684, b−4,968/−3,950. ETH2019 LIFO exact LAST56,510 et FIFO56,178 contre faible COUNT52,652, pas de transport. LTC ne gagne pas.

6/24 réels dépassent le retard avec borne positive (dont deux alias LAST),1/48 borne positive LAST,2/48 COUNT,0 conjointes ;14/48 alias LAST et 0 BA≥60. Un seul plafond supporté ≥60 (XRP / 2019 / LAG-FIFO / 60.256 / 49.314), rétrospectif uniquement. On détecte un effet de synchronisation dans certains comparatifs, mais non un avantage sur les témoins simples. Pas de promotion. Ne pas retuner les catégories de dispersion après cette comparaison. Aucun prix ni prévision individuelle publié.
