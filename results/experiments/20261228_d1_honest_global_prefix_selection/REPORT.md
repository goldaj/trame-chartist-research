# Sélection honnête globale de profondeur — J+1

**Verdict : aucune profondeur acceptée.** 6 fenêtres × 10 bras = 60 évaluations (24 comparaisons de calibration B, pas 60 grammaires indépendantes). 515 vérifications synthétiques, exécution JS 8240 ms. Protocole gelé dans `6d84309b0c928e210462614979b70af72e87de34`.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Entrée Bitstamp BTC/USD, 2012–2021 uniquement; même support et arbre que le lot précédent. Les quatre profondeurs sont décidées avant B, sans élagage récursif ni condition locale de pureté. Les scores LAST sont reproduits. 

| DEV | A | B | N | LAST-FULL BA % | A profondeur 8 BA % | B gain profondeur 8 pp | B borne 1,25 % pp | sélection |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 2015 | 708 | 354 | 365 | 44.059 | 46.799 | 4.662 | -3.121 | 0 |
| 2016 | 951 | 476 | 366 | 46.932 | 48.077 | 3.571 | -2.318 | 0 |
| 2017 | 1195 | 598 | 365 | 46.597 | 49.117 | 4.085 | -2.631 | 0 |
| 2018 | 1438 | 720 | 365 | 44.368 | 48.980 | 2.486 | -2.723 | 0 |
| 2019 | 1682 | 841 | 365 | 51.005 | 58.700 | 2.519 | -2.720 | 0 |
| 2020–21 | 1925 | 963 | 731 | 57.362 | 50.795 | 3.124 | -2.159 | 0 |

### Lecture

- La profondeur 8 améliore nominalement BA sur B dans 6/6 fenêtres, mais aucune des 24 décisions de calibration n'a une borne strictement positive après le seuil descriptif de quatre comparaisons. Les gains sont donc compatibles avec la variabilité des blocs.
- Le retour à profondeur zéro est décidé sur B et non sur DEV. A-SELECTED reproduit LAST-A, REFIT-SELECTED reproduit LAST-FULL; notamment 57,362 % sur 731 jours 2020/21. A-DEPTH8 fait 50,795 %, 319 changements dont 136 réparations et 183 dégradations, −47 prévisions correctes nettes et borne −11,038 pp contre LAST-FULL.
- En 2019, profondeur 8 atteint 58,700 % contre 51,005 % et +28 correctes; la calibration ne l'avait pas retenue et la performance ne se transporte pas.
- Ce résultat ne démontre ni l'absence de signal ni un plafond universel. Le contrôle global autorise des changements impurs, contrairement au précédent Pareto constant; son échec ne tient donc pas à cette identité seule. Les cohortes réutilisées restent exploratoires et le bootstrap n'offre pas de garantie simultanée de couverture pour un marché dépendant. Pas de comparaison appariée aux vecteurs CUT/TWIN indisponibles, pas de promotion et réserve 2022–26 fermée.
