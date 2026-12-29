# Rotation causale des experts par leur réussite récente (J+1)

**Exploratoire, aucune promotion.** Deux relectures identiques, 3632 origines admissibles, 102 évaluations (17 bras × 6 fenêtres) ; 36 contrôles de non-anticipation par changement d'une étiquette future réussis. L'étalon est la grammaire d'experts précédente, pas TWIN sur support différent. Réseau et réserve 2022–2026 non utilisés.

## Résultat

| Fenêtre | Origines | LAST | COUNT8 | STATIC | H30 | S30 | H90 | S90 | H365 | S365 | H30 retard |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44.059 % | 55.274 % | 55.274 % | 48.128 % | 46.017 % | 51.037 % | 45.485 % | 55.274 % | 45.452 % | 48.128 % |
| 2016–2016 | 366 | 46.932 % | 54.954 % | 54.954 % | 51.639 % | 49.185 % | 51.557 % | 49.817 % | 54.954 % | 47.985 % | 50.925 % |
| 2017–2017 | 365 | 46.597 % | 49.180 % | 49.180 % | 48.026 % | 48.104 % | 51.666 % | 50.392 % | 46.614 % | 50.162 % | 47.458 % |
| 2018–2018 | 365 | 55.632 % | 51.347 % | 54.014 % | 50.129 % | 51.267 % | 49.592 % | 53.492 % | 54.693 % | 54.071 % | 49.829 % |
| 2019–2019 | 365 | 48.995 % | 50.239 % | 47.728 % | 51.952 % | 54.179 % | 50.706 % | 52.500 % | 49.824 % | 53.896 % | 52.251 % |
| 2020–2021 | 731 | 57.362 % | 52.992 % | 51.239 % | 52.428 % | 54.935 % | 54.561 % | 55.355 % | 54.264 % | 55.401 % | 53.581 % |

2019 : SOFT30 améliore LAST de 5,184 pp (borne +0,154 pp) et STATIC (borne +1,373 pp), mais pas COUNT8 (borne −0,365 pp). 2020–21 : SOFT365 atteint 55,401 %, contre LAST 57,362 %, 22 réparations et 38 dommages ; borne −3,640 pp. Ses comparaisons avec STATIC sont positives (borne +0,392 pp), mais pas celles avec COUNT8 (−0,885 pp). Les meilleurs résultats adaptatifs ne montrent donc aucun gain robuste commun aux trois témoins. HARD30 retardé obtient 53,581 % en 2020–21 contre 52,428 % pour HARD30 : l'accès au dernier résultat livré ne procure pas un gain stable. 2015/2016 HARD365 reproduit COUNT8 sur les scores ; le choix sur la performance récente n'est pas une solution universelle. Ces résultats ne prouvent pas que la mise à jour à chaque bougie soit inutile : ils réfutent uniquement ce routeur fixé et cette famille de prévisions dans les fenêtres étudiées.

## Reproduction

Run.js sur le même CSV admissible que la couverture d'experts de J1 (empreinte contrôlée par le script). Les probabilités des experts sont déterminées par TRAIN, la période suivante fournit l'historique initial, et seules les étiquettes déjà observées entrent dans la sélection quotidienne. Les résultats agrégés incluent les trois comparaisons appariées, réparations, dommages, flips et borne unilatérale bootstrap 5 %. Les résultats 2015–2021 sont exploratoires, pas une réserve indépendante ; aucune donnée brute, décision individuelle ou poids n'est publié. Voir [préenregistrement](PREREGISTRATION.md) et [métriques](metrics.json).
