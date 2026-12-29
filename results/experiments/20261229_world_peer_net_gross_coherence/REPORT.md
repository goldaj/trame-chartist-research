# Cohérence nette/brute des trois pairs — J+1

Protocole avant fit : [c257a7e9](https://github.com/goldaj/trame-chartist-research/commit/c257a7e9ca262fce95cdc85ea64278e911b6bc96). Fractions exactes, 16 SHA, 148 origines TRAIN, 48/48 BA des six têtes historiques exactement reproduites. 1 029 fixtures, 188 préfixes inchangés, deux replays identiques (4,967 s / 5,016 s, SHA-256 91b5be9530e1e98f553e033cde9d46921ede34d734931fc9fb5b2b958773b94b). Cinq bins légaux, 342/729 triplets de test synthétique changent de bin par rotation. Le centre N=0 n'est jamais observé dans les huit fenêtres; quatre bins observés sur MONITOR. 112 scores, dont 48 parents et 64 nouveaux, sans correction de multiplicité ni usage de la réserve.

| Cible | MONITOR | LAST | COUNT | BODY-POS | NET5 | NET-SIGN | COUNT-NET5 | ROT5 | LAG5 | ABS-COHERENCE | MAG-RANK | NET-ONLY | États NET/ROT différents | États NET/LAG différents |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51.005 | 51.651 | 53.032 | 50.639 | 51.005 | 48.595 | 49.991 | 47.629 | 51.005 | 50.589 | 52.302 | 76 | 214 |
| BTC | 2020–2021 | 57.362 | 57.365 | 59.335 | 59.280 | 57.362 | 58.180 | 56.274 | 54.111 | 57.362 | 58.180 | 58.487 | 153 | 442 |
| ETH | 2019–2019 | 56.510 | 52.652 | 56.363 | 53.532 | 53.120 | 54.884 | 52.797 | 56.510 | 55.991 | 51.641 | 52.337 | 91 | 210 |
| ETH | 2020–2021 | 55.271 | 57.356 | 57.164 | 57.412 | 56.611 | 56.031 | 56.652 | 55.271 | 55.947 | 55.464 | 57.177 | 172 | 442 |
| XRP | 2019–2019 | 58.100 | 56.267 | 56.199 | 57.602 | 57.602 | 53.906 | 57.707 | 58.100 | 58.100 | 53.612 | 58.861 | 86 | 202 |
| XRP | 2020–2021 | 56.684 | 55.998 | 54.731 | 57.627 | 57.627 | 53.476 | 54.851 | 56.684 | 56.684 | 53.812 | 57.760 | 140 | 438 |
| LTC | 2019–2019 | 53.709 | 54.557 | 53.649 | 54.444 | 53.859 | 54.249 | 55.030 | 49.287 | 53.709 | 52.027 | 54.985 | 83 | 211 |
| LTC | 2020–2021 | 53.245 | 51.372 | 52.936 | 54.019 | 52.930 | 52.798 | 53.507 | 51.695 | 53.245 | 51.975 | 53.143 | 159 | 441 |

**Un signal local intéressant mais non confirmé.** BTC 2020–21 NET5 **59,280%** contre LAST 57,362 (27 réparations, 17 dommages, +1,918 pp, borne basse appariée +0,259 pp), COUNT 57,365 (43R/26D, borne +0,248), rotation 56,274 (+1,179), retard 54,111 (+2,274). Le signe seul et la cohérence sans signe reproduisent LAST. Le vrai NET5 diffère du témoin de rotation 153/731 codes, du retard 442/731; le signe net diffère de la majorité 44/731. Les 44 changements de décision par rapport à LAST ne sont pas assimilés aux 44 signes discordants du contexte. Les deux catégories intérieures représentent 28+47=75/731 ; aucune conclusion de fréquence indépendante. Le seuil 1/2 est fixe, non ajusté au résultat.

Mais le même bras en 2019 vaut 50,639% (10R/12D, borne −2,609 pp vs LAST 51,005) et le recent BODY-POS 59,335% le dépasse (borne NET−BODY −1,251 pp) ; les bornes vs PEER −0,342, RANGE −0,908, CENTRAL −0,472 et MAG −1,153 ne sont pas positives. ETH récent 57,412 vs LAST 55,271 mais borne −0,046 et −1,659 vsCOUNT ; XRP récent 57,627 b−0,792 vsLAST et +0,199 vsCOUNT, NET-SIGN mêmes BA et R/D ; LTC 54,019 b−0,619 LAST. Seul NET5 BTC 2020–21 passe les quatre comparaisons LAST/COUNT/ROT/LAG parmi les 64 nouveaux bras, **aucun transport** et aucun dépassement 60. Ne pas sélectionner après MONITOR. Une validation est à chercher sur une série temporelle distincte et une grammaire causalement fixée, sans ajuster le seuil.

Les résultats détaillent les tailles d'alphabet, les états inconnus du TRAIN et les comparaisons appariées. Pas de rentabilité déduite, ni données brutes redistribuées.
