# Induction de grammaire par longueur de description (MDL) J+1

Protocole préalable [8c6d8ae](https://github.com/goldaj/trame-chartist-research/commit/8c6d8aeabd765e465fb51b7525237a8b42dc322f). 36 ajustements ; 6 fenêtres support commun 31 jours. Fixtures : identité du log-score KT, bit informatif sélectionné, bit constant et nuisance n'engendrent pas de scission, profondeur et support vérifiés. Deux exécutions identiques. Les six bras ne sélectionnent aucune règle sur TEST. NO-PENALTY signifie sans le coût de structure additionnel, le score KT contient toujours la pénalisation intégrée. 

| Fenêtre | Bras | Feuilles | BA % | NLL nats | Borne basse Δ LAST pp | Changements |
|---|---|---:|---:|---:|---:|---:|
| 2015–2015 | LAST | 2 | 44.059 | 0.69972 | 0.000 | 0 |
| 2015–2015 | MDL-8 | 1 | 50.000 | 0.69363 | 1.780 | 188 |
| 2015–2015 | MDL-12 | 1 | 50.000 | 0.69363 | 1.780 | 188 |
| 2015–2015 | MDL-LAST-FORCED | 2 | 44.059 | 0.69972 | 0.000 | 0 |
| 2015–2015 | NO-PENALTY-12 | 2 | 53.116 | 0.69191 | 2.509 | 175 |
| 2015–2015 | ONE-SPLIT-12 | 1 | 50.000 | 0.69363 | 1.780 | 188 |
| 2016–2016 | LAST | 2 | 46.932 | 0.68603 | 0.000 | 0 |
| 2016–2016 | MDL-8 | 1 | 50.000 | 0.68589 | -0.674 | 210 |
| 2016–2016 | MDL-12 | 1 | 50.000 | 0.68589 | -0.674 | 210 |
| 2016–2016 | MDL-LAST-FORCED | 3 | 50.632 | 0.68473 | 1.077 | 83 |
| 2016–2016 | NO-PENALTY-12 | 2 | 53.077 | 0.68366 | 1.860 | 166 |
| 2016–2016 | ONE-SPLIT-12 | 1 | 50.000 | 0.68589 | -0.674 | 210 |
| 2017–2017 | LAST | 2 | 46.597 | 0.68201 | 0.000 | 0 |
| 2017–2017 | MDL-8 | 1 | 50.000 | 0.68124 | 0.096 | 148 |
| 2017–2017 | MDL-12 | 1 | 50.000 | 0.68124 | 0.096 | 148 |
| 2017–2017 | MDL-LAST-FORCED | 3 | 51.686 | 0.67752 | 1.054 | 138 |
| 2017–2017 | NO-PENALTY-12 | 2 | 52.159 | 0.67993 | 0.512 | 205 |
| 2017–2017 | ONE-SPLIT-12 | 1 | 50.000 | 0.68124 | 0.096 | 148 |
| 2018–2018 | LAST | 2 | 44.368 | 0.70040 | 0.000 | 0 |
| 2018–2018 | MDL-8 | 2 | 50.936 | 0.70033 | 1.645 | 198 |
| 2018–2018 | MDL-12 | 1 | 50.000 | 0.69987 | 2.552 | 180 |
| 2018–2018 | MDL-LAST-FORCED | 3 | 47.132 | 0.70207 | -0.087 | 100 |
| 2018–2018 | NO-PENALTY-12 | 2 | 50.936 | 0.70033 | 1.645 | 198 |
| 2018–2018 | ONE-SPLIT-12 | 1 | 50.000 | 0.69987 | 2.552 | 180 |
| 2019–2019 | LAST | 2 | 51.005 | 0.69387 | 0.000 | 0 |
| 2019–2019 | MDL-8 | 1 | 50.000 | 0.69400 | -6.154 | 177 |
| 2019–2019 | MDL-12 | 1 | 50.000 | 0.69400 | -6.154 | 177 |
| 2019–2019 | MDL-LAST-FORCED | 3 | 54.101 | 0.68843 | -0.736 | 90 |
| 2019–2019 | NO-PENALTY-12 | 3 | 54.101 | 0.68839 | -0.736 | 90 |
| 2019–2019 | ONE-SPLIT-12 | 1 | 50.000 | 0.69400 | -6.154 | 177 |
| 2020–2021 | LAST | 2 | 57.362 | 0.68771 | 0.000 | 0 |
| 2020–2021 | MDL-8 | 2 | 51.037 | 0.69045 | -10.388 | 366 |
| 2020–2021 | MDL-12 | 2 | 51.037 | 0.69045 | -10.388 | 366 |
| 2020–2021 | MDL-LAST-FORCED | 3 | 53.059 | 0.69260 | -7.133 | 216 |
| 2020–2021 | NO-PENALTY-12 | 3 | 51.037 | 0.68820 | -10.388 | 366 |
| 2020–2021 | ONE-SPLIT-12 | 2 | 51.037 | 0.69045 | -10.388 | 366 |

Le coût de description empêche la prolifération : MDL-12 choisit une unique feuille (aucune scission) dans cinq fenêtres sur six. Le modèle sans coût additionnel n'a que 2–3 feuilles ; le support et le score intégré écartent déjà les divisions supplémentaires. Forcer LAST puis autoriser scissions apporte une petite structure (2–3 feuilles), mais ne dépasse pas le témoin récent. 2020/21 : LAST57,362 %, NLL0,68771 ; MDL-12 51,037 %, NLL0,69045 ; LAST-FORCED53,059 %. Le score intégré TRAIN ne trouve pas une grammaire qui améliore les directions hors période. Le mot LAST peut rester une bonne règle simple alors que les gains de vraisemblance TRAIN sont mal détectables dans l'historique ancien. En 2015 plusieurs modèles battent un LAST fortement négatif, mais ne se transportent pas. 

Le but est de mesurer coûts et support, non d'optimiser une pénalité sur le moniteur. Ne pas élargir l'arbre sur ces dates. Aucune promotion, TWIN non apparié, réserve fermée. Reproduction `node runner.js <CSV borné>`. Aucune structure ajustée détaillée, prix, poids ni décisions unitaires publiés.
