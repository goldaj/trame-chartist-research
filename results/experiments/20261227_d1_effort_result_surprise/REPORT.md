# Surprise de résultat conditionnée à l'effort · J+1

48 ajustements dans six fenêtres, protocole gelé et fixtures réussies. Source Bitstamp D1 2012–2021, FNV-1a 8bc16902c74ab2e0, aucune réserve. Le support commun 2015 comporte 300 jours (65 écartés par la règle de validité sur 61 volumes et le témoin retardé), et les cinq fenêtres suivantes sont complètes. Ne pas comparer directement son LAST aux précédents LAST 2015 sur 365 jours.

| TEST | TRAIN | TEST n | LAST | A | V | R | S | AV | S-LAG | S-V |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1032 | 300 | 42.542 % | 42.542 % | 46.457 % | 44.394 % | 42.542 % | 46.419 % | 42.542 % | 46.094 % |
| 2016 | 1332 | 366 | 46.932 % | 48.571 % | 44.258 % | 56.227 % | 46.932 % | 50.311 % | 46.355 % | 51.200 % |
| 2017 | 1698 | 365 | 46.597 % | 49.100 % | 48.552 % | 49.961 % | 48.322 % | 48.934 % | 49.840 % | 49.366 % |
| 2018 | 2063 | 365 | 44.368 % | 51.557 % | 48.833 % | 51.246 % | 47.753 % | 52.576 % | 46.657 % | 53.281 % |
| 2019 | 2428 | 365 | 51.005 % | 50.989 % | 53.599 % | 54.263 % | 53.731 % | 53.433 % | 51.923 % | 54.745 % |
| 2020–2021 | 2793 | 731 | 57.362 % | 53.027 % | 49.952 % | 52.879 % | 55.008 % | 48.911 % | 49.346 % | 51.325 % |

### Appariement de la surprise
| TEST | S=1 | S ≠ A | S ≠ R | S ≠ retard | S changements vs LAST | réparations/dégradations | borne Δ vs LAST (pp) | borne Δ S vs AV (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 144 | 60 | 37 | 160 | 0 | 0/0 | 0.000 | -9.844 |
| 2016 | 184 | 73 | 43 | 182 | 0 | 0/0 | 0.000 | -10.190 |
| 2017 | 162 | 78 | 55 | 187 | 116 | 72/44 | -1.814 | -3.807 |
| 2018 | 180 | 50 | 37 | 193 | 86 | 50/36 | 0.241 | -9.221 |
| 2019 | 175 | 70 | 44 | 198 | 190 | 100/90 | -3.771 | -4.644 |
| 2020 | 363 | 132 | 89 | 396 | 192 | 96/96 | -4.910 | 2.228 |

- 2018 S-V 53,281 % vs LAST 44,368 %, borne descriptive +3,487 pp, mais pas de gain établi vs AV (52,576 %, borne −2,470 pp). En 2016, R atteint 56,227 %, borne +3,775 pp vs LAST, mais −0,381 pp vs AV. Ce ne sont pas des gains de la nouvelle grammaire conditionnelle indépendants du témoin.
- 2020/21 S améliore descriptivement AV 48,911 % avec borne +2,228 pp, mais reste en dessous de LAST 57,362 %, à 55,008 %, borne −4,910 pp. Même période S-V 51,325 %. S et A diffèrent sur 132/731 origines, S et R 89/731, S et retard 396/731. Les symboles sont distincts, pas une simple duplication, mais leur effet ne se transporte pas.
- Aucun bras conditionnel ne passe simultanément les deux témoins sur les fenêtres et aucune promotion. Le proxy notionnel n'est pas le carnet, ni un taux de slippage. Les ajustements n'utilisent aucun prix post-2021 et ne permettent pas d'inférer des gains financiers. Référence TWIN 56,317 % non appariée faute de vecteurs.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).
