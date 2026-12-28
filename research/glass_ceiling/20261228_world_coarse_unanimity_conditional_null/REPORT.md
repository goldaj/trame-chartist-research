# Null conditionnel de l'unanimité grossière multi-actifs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/60a4f38ef94e5cb1188269cffadf212476a52cf7) · [Code](run.py) · [Agrégats](metrics.json) · [Diagnostic précédent](../20261228_world_coarse_dominance_union/REPORT.md)

**Le gain exploratoire BTC 2020–21 ne s'explique pas entièrement par retourner davantage les prédictions baissières de COUNT.** La sélection des 46 origines donne +1,514 pp. À même nombre de retournements par direction (40 baisses prévues, 6 hausses prévues), l'espérance exacte d'un masque uniforme est −1,032 pp ; à même direction et même mois, −0,532 pp. Seulement 0,65 % et 1,10 % des tirages conditionnels égalent ou dépassent l'observé respectivement. Cela soutient l'intérêt d'étudier les origines choisies, **pas** une validation statistique indépendante : les données ont déjà servi à repérer ce candidat et les permutations ne modélisent pas toute la dépendance temporelle. La borne bootstrap précédente vs COUNT reste négative et 2019 ne transporte pas l'effet. Aucun 60 % confirmé.

| Actif | DEV | Flips | Δ observé (pp) | Moyenne null direction (pp) | Fraction ≥ obs (%) | Moyenne null mois×direction (pp) | Fraction ≥ obs (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 25 | 0,134 | -0,251 | 47,100 | 0,380 | 67,850 |
| BTC | 2020–21 | 46 | 1,514 | -1,032 | 0,650 | -0,532 | 1,100 |
| ETH | 2019 | 40 | 2,527 | -0,655 | 3,700 | -0,059 | 7,000 |
| ETH | 2020–21 | 74 | 1,106 | -1,112 | 3,200 | -0,488 | 8,050 |
| XRP | 2019 | 16 | 1,252 | -0,564 | 6,850 | -0,566 | 7,000 |
| XRP | 2020–21 | 46 | -0,687 | -0,854 | 48,200 | -0,797 | 52,700 |
| LTC | 2019 | 20 | 0,060 | -0,400 | 42,650 | -0,706 | 33,100 |
| LTC | 2020–21 | 51 | 0,130 | -0,220 | 42,000 | -0,232 | 39,700 |

BTC 2020–21, parmi 420 prévisions COUNT baissières (196 erreurs), l'unanimité en retourne 40 dont 28 erreurs, soit 70 % de réparations contre une fréquence d'erreur 46,67 % de la strate. Les six prévisions haussières retournées ne donnent que deux réparations sur six, face à 109 erreurs sur 311 prévisions haussières de COUNT. En 2019, 12/21 et 1/4 corrections par direction, la distribution conditionnée par mois donne 67,85 % de tirages au moins aussi favorables. ETH 2019 et 2020–21 conservent une petite distance au null direction seul mais fractions mensuelles de 7 % et 8,05 %. XRP/LTC non robustes. Les résultats ne justifient pas de supprimer les hausses dans un nouveau routeur choisi après coup.

Le calcul exact de moyenne est la somme sur strates du nombre de modifications multiplié par le gain pondéré moyen disponible. Énumération synthétique des sous-ensembles sur 1–7 positions ; les 16 807 fixtures d'origine et les 16 SHA sont aussi contrôlés. Les huit deltas et effectifs reproduisent le diagnostic antérieur à moins de 10⁻¹⁴. Deux replays identiques SHA-256 `a52ede07c37e862734a1d1cc58c37ef5bd2e76d310fc78fb5b3073c5cf2fb830`. 96 replays et 16 diagnostics conditionnels × 2 000 tirages, pas un nouveau fit ni 32 000 grammaires. Aucun prix, prévision individuelle ni réserve 2022–26. Le prochain objectif utile est un contrôle chronologique indépendant possible avec d'autres séquences déjà disponibles ; ne pas retuner les fenêtres actuelles.
