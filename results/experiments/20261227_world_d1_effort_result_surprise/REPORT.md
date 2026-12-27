# Token monde · Surprise effort/résultat des pairs

64 ajustements, archives natives Bitstamp BTC/ETH/XRP/LTC vérifiées sur 16 SHA, aucune acquisition externe, pré-2022, fixtures OK. 301 TRAIN 2018 / 365 TEST 2019, 666 TRAIN 2018–19 / 731 TEST 2020/21. Deux lignes LTC hors année écartées avant utilisation, volumes pos­itifs sur support commun. Le proxy notionnel clôture×volume n'est pas le montant effectivement échangé.

| Actif | TEST | LAST | OWN-S | PEER-S | PEER-A | PEER-S-LAG | BOTH-S | PEER-SIGN | ALL-S |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 50.137 % | 51.005 % | 50.337 % | 51.799 % | 52.383 % | 51.005 % | 50.989 % |
| ETH | 2019 | 56.510 % | 53.650 % | 52.016 % | 56.510 % | 55.151 % | 54.502 % | 54.276 % | 54.346 % |
| XRP | 2019 | 58.100 % | 58.100 % | 53.974 % | 56.214 % | 56.674 % | 54.759 % | 58.937 % | 54.449 % |
| LTC | 2019 | 53.709 % | 50.338 % | 52.545 % | 55.270 % | 51.426 % | 51.066 % | 54.257 % | 53.356 % |
| BTC | 2020–2021 | 57.362 % | 55.008 % | 53.365 % | 54.940 % | 54.951 % | 54.006 % | 57.362 % | 51.922 % |
| ETH | 2020–2021 | 55.271 % | 51.102 % | 55.271 % | 55.271 % | 55.271 % | 52.883 % | 57.538 % | 52.951 % |
| XRP | 2020–2021 | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 56.684 % | 53.756 % | 57.538 % | 53.850 % |
| LTC | 2020–2021 | 53.245 % | 53.245 % | 51.735 % | 49.524 % | 53.245 % | 50.212 % | 54.245 % | 50.878 % |

### Diagnostic de non-redondance
| Actif | TEST | pairs S ≠ own S | pairs S ≠ pairs A | pairs S ≠ retard | PEER-S changements vs LAST | Δ borne vs LAST (pp) | Δ borne vs PEER-A (pp) |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 111 | 73 | 180 | 0 | 0.000 | -2.873 |
| ETH | 2019 | 93 | 70 | 192 | 95 | -8.375 | -8.375 |
| XRP | 2019 | 103 | 68 | 198 | 102 | -7.103 | -4.459 |
| LTC | 2019 | 116 | 59 | 198 | 91 | -4.466 | -4.587 |
| BTC | 2020 | 216 | 120 | 350 | 236 | -6.589 | -3.155 |
| ETH | 2020 | 216 | 123 | 342 | 0 | 0.000 | 0.000 |
| XRP | 2020 | 226 | 129 | 370 | 0 | 0.000 | 0.000 |
| LTC | 2020 | 208 | 114 | 362 | 196 | -4.000 | -0.695 |

- BTC 2019 : PEER-S et PEER-SIGN reproduisent exactement LAST, malgré 111/365 divergences de surprise entre actif et pairs. BOTH-S 52,383 % vs LAST 51,005 %, borne −0,490 pp. 2020/21 PEER-S 53,365 % vs LAST 57,362 %, borne −6,589 pp ; PEER-A et retard font mieux en brut, BOTH-S 54,006 %, ALL-S 51,922 %. Les pairs divergent de la surprise propre sur 216/731 cas, de l'amplitude des pairs sur 120/731 ; la richesse ne rend pas la direction robuste.
- ETH 2020/21 : PEER-S, PEER-A et retard exactement LAST 55,271 %. PEER-SIGN 57,538 %, borne +0,893 pp (déjà observé avec la grammaire de synchronie, pas nouveau signal) ; ALL-S le dégrade. XRP idem pour quatre bras de surprise, LTC n'obtient aucun gain confirmé.
- Aucun bras fondé sur la surprise d'effort des pairs n'a de borne positive vs LAST sur les huit couples. Le transfert ne valide pas l'apport conditionnel trouvé dans quelques fenêtres du pilote propre. Aucun nouveau candidat ni promotion, pas de retune. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).
