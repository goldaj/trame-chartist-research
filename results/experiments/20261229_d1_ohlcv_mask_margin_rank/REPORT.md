# J+1 : la marge moyenne ne sépare pas les bonnes bascules OHLCV

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Deux replays identiques, 117 fixtures, 116 contrôles de préfixe, source hash gelée, réserve 2022–26 fermée. Six fenêtres, 48 évaluations prédictives et 18 oracles diagnostiques.

| TEST | LAST | GATE2 | MARGIN | MARGIN-LAG | MARGIN-LOW | Bascules MARGIN / GATE2 | Borne MARGIN vs LAST |
|---|---:|---:|---:|---:|---:|---|---:|
| 2015 | 44,059 | 45,121 | 45,121 | 44,624 | 45,387 | 29/29 | -0,805 pp |
| 2016 | 46,932 | 50,879 | 50,879 | 49,222 | 47,408 | 199/199 | -1,636 pp |
| 2017 | 53,403 | 47,705 | 47,859 | 52,452 | 52,082 | 160/173 | -8,466 pp |
| 2018 | 55,632 | 51,828 | 52,365 | 53,314 | 54,825 | 176/178 | -7,538 pp |
| 2019 | 48,995 | 54,060 | 54,060 | 56,252 | 49,494 | 286/286 | -2,119 pp |
| 2020–21 | 57,362 | 56,464 | 56,464 | 57,206 | 57,687 | 73/73 | -2,983 pp |

En 2020–21, CAL retient le quantile 100 % pour LAST=1, aucune activation pour LAST=0. La marge sélectionne exactement les 73 mêmes bascules (30 réparations, 43 dégradations) et reproduit GATE2 ; son oracle reste 61,866 %, non prédictif. Le seuil contraire MARGIN-LOW produit 3 réparations et 1 dégât sur seulement 4 bascules (57,687 %, borne −0,092 pp). Ce diagnostic ne devient pas un candidat retenu. Le retard réduit à 21 bascules, BA 57,206 % sous LAST 57,362 %. En 2019 seul MARGIN-LAG dépasse LAST avec borne +0,655 pp, mais il ne transporte pas. Quatre des six fenêtres ont exactement les mêmes décisions MARGIN/GATE2 ; les deux autres enlèvent 13 et 2 bascules. Une marge statique TRAIN qui est forte ne garantit pas une bonne correction. À tester ensuite : un indicateur différent de confiance, à budget causal préenregistré, non une nouvelle grille opportuniste. Aucun signal promu.
