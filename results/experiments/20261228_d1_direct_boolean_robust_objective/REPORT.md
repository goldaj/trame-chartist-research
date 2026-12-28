# Objectif direct et robuste J+1 — résultat exploratoire

Protocole préalable : [gel e6791198](https://github.com/goldaj/trame-chartist-research/blob/e67911983ca275c085446afbf4f236502ce43df1/results/experiments/20261228_d1_direct_boolean_robust_objective/PROTOCOL.md). Exécuté dans le cloud du Dot sur les 3 653 lignes historiques autorisées (2012–2021). 6 400 tables de contingence et un cas annuel contradictoire vérifiés. 42 évaluations, 1 536 tables candidates internes (256 par fenêtre, trois objectifs évalués sur le même menu), pas 1 536 simulations indépendantes. Les tableurs prédictifs par origine et coefficients ne sont pas publiés. 

| Fenêtre cible | TRAIN | TEST | Maximum TRAIN mot8 | LAST TEST | MAX8 TEST | WORST3 TEST | MEAN3 TEST |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 1085 | 365 | 69,652 % | 44,059 % | 45,802 % | 49,025 % | 45,988 % |
| 2016 | 1450 | 366 | 67,420 % | 53,068 % | 54,625 % | 50,962 % | 48,242 % |
| 2017 | 1816 | 365 | 66,237 % | 46,597 % | 51,238 % | 45,370 % | 46,826 % |
| 2018 | 2181 | 365 | 65,018 % | 55,632 % | 51,689 % | 51,542 % | 50,446 % |
| 2019 | 2546 | 365 | 63,750 % | 51,005 % | 56,640 % | 48,377 % | 49,794 % |
| 2020–21 | 2911 | 731 | 63,236 % | 57,362 % | 49,830 % | 50,000 % | 54,138 % |

**Conclusion.** Contrairement à H+1 où l'optimum empirique des 256 mots était inférieur à 60 %, J+1 dépasse 60 % dans chaque TRAIN avec une table de huit signes, mais ce plafond empirique décroît à mesure que le TRAIN s'étend (69,652 % à 63,236 %). La même table ne se transporte pas : 49,830 % contre 57,362 % en 2020–21, avec 55/100 réparations et 106/99 dégradations (classes baisse/hausse). En 2017, MAX8 améliore LAST descriptivement (borne 0,091 point) mais ne tient pas ensuite. Le maximin annuel sur mot3 donne 49,025 % contre 44,059 % en 2015 (borne +1,733 point) puis aboutit à 50 % sur 2020–21 (politique constante), et MEAN3 54,138 %. MAX3 et POOL3 ont mêmes décisions dans les six fenêtres. 

Le choix direct d'une table ne garantit pas de généralisation ; la contrainte de robustesse à partir de ces seules années n'identifie pas un régime causal. Aucun 60 % indépendant, aucune promotion. LAST est un témoin local apparié, pas TWIN. La réserve 2022–2026 reste fermée. Les bornes par blocs n'effacent pas la multiplicité ni la réutilisation des fenêtres. Pas de conclusion financière.

[Code](run.js) · [Agrégats détaillés](metrics.json). Rejeu : `node run.js <CSV_BTC_D1_lignes_1_a_3654>` ; vérification d'intégrité intégrée.
