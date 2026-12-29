# Filtrage pré-calibré des interventions J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/722ede84286ea69d49826109625846867ae023e2). 162/162 BA parent exactes, 126 nouveaux scores, 288 évaluations/rejeux. Empreinte de la série 2012–21, 25649 fixtures, 116 préfixes, deux replays identiques (7.954 / 7.949 s). Aucun accès à la réserve.

La tête globale ou par direction LAST ne peut intervenir que sur les désaccords du parent si CAL a au moins 30 choix modifiés et une borne 95% unilatérale strictement positive. SHIFT7 réemploie le même support avec les labels CAL décalés circulairement (placebo, non prévision indépendante). Le candidat est figé au début de MONITOR ; les classes sont évaluées en BA commune. Les diagnostics détaillés sont dans metrics.json.

| Fenêtre | LAST | COUNT8 | Têtes ouvertes / 21 | Meilleur score actif (descriptif) | Borne vs LAST | R/D |
|---|---:|---:|---:|---|---:|---:|
| 2015–2015 | 44,059 | 55,274 | 1 | GAP-LAG7-SHIFT7 46,634 | -1,307 | 48/39 |
| 2016–2016 | 46,932 | 54,954 | 2 | GAP-LAG7-GLOBAL 50,211 | -0,207 | 34/32 |
| 2017–2017 | 53,403 | 49,180 | 4 | GAP-LAG-SIDE 53,631 | -2,740 | 30/43 |
| 2018–2018 | 55,632 | 51,347 | 5 | GAP3-GLOBAL 54,014 | -5,777 | 62/67 |
| 2019–2019 | 48,995 | 50,239 | 8 | OPEN-CLOSE-LOC-GLOBAL 50,721 | -2,237 | 86/81 |
| 2020–2021 | 57,362 | 52,992 | 1 | GAP-LAG-SHIFT7 49,609 | -11,796 | 146/196 |

## Résultat

- Sur 126 nouvelles évaluations, 21 ouvrent au moins un filtre (19 réels, deux placebos), 105 restent exactement LAST. **0/126 borne positive contre LAST**, donc aucune amélioration robuste même sur les années exploratoires. Sur 2020–21, aucun des 14 filtres réels ne s'ouvre : BA 57,362 %, exactement LAST. Le seul filtre actif est le placebo GAP-LAG-SHIFT7 : **49,609 %**, 146 réparations /196 dommages, borne −11,796 points. Un bon CAL sur des labels décalés n'est pas preuve d'information.
- 2017, GAP-LAG-SIDE limite les corrections à LAST=1 : 53,631 % vs parent 49,349 % (borne +1,572 point contre parent), mais seulement 30 réparations classe0 contre 43 dommages classe1 ; borne −2,740 contre LAST. Le filtre améliore parfois un modèle médiocre sans augmenter la qualité du repère. GAP-LAG7-SIDE donne le même constat en 2017 et 2018. Sur 2018–19 les trois parents GAP3/GAP-BODY/GAP-DOM restent des sorties redondantes, pas trois preuves. 25/126 bornes positives contre leur parent dont 22 correspondent à des filtres fermés ; aucun des trois ouverts ne bat LAST avec une borne positive.
- Le verrou a bien préservé le repère au récent sans apprendre sur MONITOR, mais il n'a pas trouvé de source de corrections exploitable. Ne pas assouplir les 30 désaccords ni la borne suite à ce résultat. À suivre : chercher des mesures distinctes et un gain en classes complémentaires, plutôt que calibrer encore les mêmes alias. Aucun 60 % confirmé, aucune promotion.

[Mesures](metrics.json) · [Code](run.js) · [Protocole](PROTOCOL.md).
