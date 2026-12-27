# Centroïde prix-volume et ordre des poids · J+1

48 ajustements, fixtures de concentration, invariance unités et préfixe réussies. Source Bitstamp D1 bornée avant 2022, mêmes supports par fenêtre ; TEST 2015 342 jours (23 écartés par condition volume), les autres complets. La moyenne géométrique pondérée des clôtures n'est pas le VWAP transactionnel. Cible BTC/USD inchangée, pas de réserve.

| TEST | TRAIN | n | LAST | E | W | REV | ROT | BOTH | W-CROSS | E-CROSS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1074 | 342 | 43.765 % | 48.914 % | 49.219 % | 50.065 % | 49.524 % | 48.962 % | 49.219 % | 49.973 % |
| 2016 | 1416 | 366 | 53.068 % | 49.716 % | 49.231 % | 49.615 % | 49.377 % | 50.165 % | 49.606 % | 50.714 % |
| 2017 | 1782 | 365 | 46.597 % | 52.287 % | 51.965 % | 56.785 % | 55.617 % | 52.057 % | 52.148 % | 52.209 % |
| 2018 | 2147 | 365 | 44.368 % | 48.770 % | 47.684 % | 48.501 % | 48.264 % | 48.760 % | 48.407 % | 54.240 % |
| 2019 | 2512 | 365 | 51.005 % | 53.787 % | 53.770 % | 52.968 % | 52.419 % | 54.933 % | 55.032 % | 53.851 % |
| 2020–2021 | 2877 | 731 | 57.362 % | 52.574 % | 52.127 % | 47.918 % | 48.141 % | 52.421 % | 54.294 % | 53.001 % |

| TEST | W ≠ E | W ≠ REV | W ≠ ROT | W Δ borne vs LAST (pp) | W Δ borne vs E (pp) | W Δ borne vs REV (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 14 | 14 | 5 | 1.850 | -0.863 | -3.325 |
| 2016 | 19 | 25 | 16 | -9.917 | -2.088 | -4.571 |
| 2017 | 7 | 10 | 8 | 1.916 | -1.644 | -8.087 |
| 2018 | 6 | 11 | 10 | -1.585 | -2.195 | -2.167 |
| 2019 | 10 | 8 | 14 | -1.971 | -1.220 | -2.538 |
| 2020 | 25 | 27 | 20 | -8.573 | -1.298 | 1.816 |

- 2017 le témoin de volume inversé fait 56,785 % vs W 51,965 %, et la rotation 55,617 %. Les bonnes orientations du volume ne sont pas un gain spécifique démontré. 2018 le témoin E-CROSS non pondéré atteint 54,240 % vs 44,368 % pour LAST, borne +3,926 pp ; W-CROSS 48,407 %. 2019 W-CROSS 55,032 %, mais borne −0,360 pp vs LAST ; légère hausse appariée vs E sans gain confirmé vs E-CROSS.
- 2020/21 W 52,127 %, E 52,574 %, REV 47,918 %, ROT 48,141 %, W-CROSS 54,294 % contre LAST 57,362 %, borne −6,118 pp. W-CROSS bat REV (borne +3,213 pp), pas LAST ni E-CROSS. Aucune variante W n'établit un gain vs LAST et les autres témoins en transport répété.
- W/E ne diffèrent que sur 25/731 origines récentes, W/REV 27/731, W/ROT 20/731. Les différences de performances dépassent les seules discordances de symboles parce que les cartes conditionnelles TRAIN sont ajustées séparément. Ne pas attribuer toute différence à l'information des jours TEST en ignorant l'orientation apprise. Aucun 60 % confirmé, pas de retune.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).
