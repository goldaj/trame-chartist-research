# Feedback préquentiel de l'aire rang prix-volume à J+1

[Protocole avant fit](PROTOCOL.md). 126 évaluations, 42/42 BA fixes exactement rejouées, 42/42 égalités à la première probabilité entre les trois modes, 5 376 vérifications synthétiques de suffixe (21 504 recomptages), 1 281 recomptages du marché. Deux exécutions identiques. Réserve fermée, mêmes lignes BTC D1 2012–2021.

## Effet de la vraie réponse après chaque clôture

| Fenêtre | LAST fixe | AREA fixe | AREA cumul | AREA roll | AREA-LAG fixe | AREA-LAG cumul | AREA-LAG roll |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 44,224 | 47,016 | 43,909 | 44,475 | 46,269 | 43,892 |
| 2016 | 53,068 | 53,929 | 53,581 | 51,767 | 50,110 | 50,788 | 47,106 |
| 2017 | 46,597 | 53,279 | 53,279 | 52,650 | 45,093 | 48,502 | 49,071 |
| 2018 | 55,632 | 52,000 | 54,367 | 54,378 | 46,798 | 47,825 | 44,942 |
| 2019 | 51,005 | 55,741 | 55,741 | 55,741 | 55,414 | 57,340 | 58,652 |
| 2020–21 | 57,362 | 50,918 | 52,143 | 50,911 | 49,070 | 54,870 | 54,135 |

2018 : ASSOC-AREA-CUMUL 56,343 % vs ASSOC-AREA-FIXED 50,751 %, +5,593 pp, borne +2,136, 43 réparations/22 dégradations ; mais LAST 55,632 %, borne −3,451 contre lui. AREA-CUMUL 54,367 % vs 52,000 % (+2,367, borne +0,835), sous LAST. 2019 AREA-LAG-ROLL 58,652 % vs retard fixe 55,414 % (+3,238, borne +0,414), mais borne −0,165 contre COUNT-ROLL. Sur la même année AREA-CUMUL et AREA-ROLL reproduisent exact AREA fixe (55,741 %).

2020/21 : AREA-LAG-CUMUL 54,870 % vs 49,070 % (+5,800 pp, borne +2,081, 237 décisions différentes) ; ROLL 54,135 % (+5,065 pp, borne +1,427). ABS-AREA-CUMUL 54,877 %, meilleur bras hors LAST, sans borne positive contre son propre fixe ; LAST reste 57,362 % pour les trois modalités. L'amélioration du retard fixe démontre l'intérêt du feedback comme comparaison d'apprentissage, mais pas un gain face au meilleur témoin. AREA-CUMUL 52,143 % vs AREA fixe 50,918 %, borne négative ; aucun candidat à 60 %.

La mise à jour après réponse est causalement possible et peut corriger une mauvaise estimation, mais ne suffit pas à construire un prédicteur qui bat LAST de façon transportable. Ne pas sélectionner après résultats entre CUMUL et ROLL. TWIN gelé non apparié. Données explorées, aucun candidat promu, aucun 60 % confirmé. Rejouer `node run.js CSV_BORNE_2012_2021.csv` (LF, en-tête +3653). [Métriques](metrics.json), agrégats exclusivement.
