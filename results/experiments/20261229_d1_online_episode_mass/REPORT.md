# Apprentissage en ligne, pondération d'épisodes sans taille future

Protocole avant score, 4180 fixtures, 116 contrôles de préfixe, 84 mutations de la cible courante sans effet sur la prédiction, 2 557 retours étiquetés seulement après leur prévision (1 190 origines partageaient déjà un épisode avec un point étiqueté). Six fenêtres et 72 scores, deux replays identiques en environ 30,3 et 28,6 s. TRAIN initial comprend toutes les réponses déjà connues, y compris la CAL auparavant inutilisée : comparer au témoin statique du même lot, pas à l'ancien START. Recalcul de masse par classe avec données strictement antérieures exclusivement.

**Conclusion.** Sur 731 jours 2020–21 FULL-ONLINE-ORIGIN 46,787 %, FULL-ONLINE-EPISODE et NORMALIZED 57,337 %, réparations [non-hausse, hausse] 0/2, dommages 1/1, 2R/2D face à LAST 57,362 %, borne −0,279 pp. FULL-STATIC-EPISODE 57,463 %, 2R/1D, borne 0, donc pas de gain robuste. L'actualisation ne fait pas mieux que le modèle à poids épisode figé sur cette fenêtre. NORMALIZED = EPISODE en décisions dans les 12 paires famille × fenêtre ; SHRINK = ORIGIN sauf deux bascules LAST 2018 et une FULL 2020–21. C'est l'effet intra-classe qui perdure, non simple rétrécissement uniforme. Le LAST en ligne 2018 améliore son homologue statique (51,774 vs44,368 %, borne +1,136), mais l'épisode statique et en ligne font exactement 55,632 %. En 2015 LAST en ligne dégrade le statique et 2020–21 ne le modifie pas : pas d'avantage général de réentraînement quotidien. FULL-ONLINE-EPISODE ne bat pas le LAST même pondération de façon robuste dans aucune des six fenêtres; aucun candidat.

| Fenêtre | Bras | BA % | Δ LAST statique pp | Borne pp | R/D | Borne même famille statique | Borne LAST même poids | Borne ONLINE-ORIGIN | Borne ONLINE-SHRINK |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|
| 2015–2015 | LAST-STATIC-ORIGIN | 44.059 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -1.069 | -1.069 |
| 2015–2015 | LAST-STATIC-EPISODE | 55.941 | 11.882 | 3.356 | 204/161 | 3.356 | 0.000 | 4.899 | 4.899 |
| 2015–2015 | LAST-ONLINE-ORIGIN | 43.327 | -0.732 | -2.464 | 16/19 | -2.464 | 0.000 | 0.000 | 0.000 |
| 2015–2015 | LAST-ONLINE-EPISODE | 55.941 | 11.882 | 3.356 | 204/161 | 0.000 | 0.000 | 4.899 | 4.899 |
| 2015–2015 | LAST-ONLINE-NORMALIZED | 55.941 | 11.882 | 3.356 | 204/161 | 0.000 | 0.000 | 4.899 | 4.899 |
| 2015–2015 | LAST-ONLINE-SHRINK | 43.327 | -0.732 | -2.464 | 16/19 | -2.464 | 0.000 | 0.000 | 0.000 |
| 2015–2015 | LAST-FULL-STATIC-ORIGIN | 46.170 | 2.111 | -2.105 | 66/58 | 0.000 | -2.105 | -0.544 | -0.544 |
| 2015–2015 | LAST-FULL-STATIC-EPISODE | 54.296 | 10.237 | 1.861 | 196/159 | 1.424 | -2.460 | 2.912 | 2.912 |
| 2015–2015 | LAST-FULL-ONLINE-ORIGIN | 44.890 | 0.831 | -4.152 | 62/59 | -3.253 | -3.615 | 0.000 | 0.000 |
| 2015–2015 | LAST-FULL-ONLINE-EPISODE | 54.013 | 9.955 | 1.155 | 193/157 | -1.363 | -3.122 | 2.378 | 2.378 |
| 2015–2015 | LAST-FULL-ONLINE-NORMALIZED | 54.013 | 9.955 | 1.155 | 193/157 | -1.363 | -3.122 | 2.378 | 2.378 |
| 2015–2015 | LAST-FULL-ONLINE-SHRINK | 44.890 | 0.831 | -4.152 | 62/59 | -3.253 | -3.615 | 0.000 | 0.000 |
| 2016–2016 | LAST-STATIC-ORIGIN | 46.932 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -9.235 | -9.235 |
| 2016–2016 | LAST-STATIC-EPISODE | 53.068 | 6.136 | -0.944 | 190/176 | -0.944 | 0.000 | -2.358 | -2.358 |
| 2016–2016 | LAST-ONLINE-ORIGIN | 50.549 | 3.617 | -1.275 | 99/89 | -1.275 | 0.000 | 0.000 | 0.000 |
| 2016–2016 | LAST-ONLINE-EPISODE | 53.068 | 6.136 | -0.944 | 190/176 | 0.000 | 0.000 | -2.358 | -2.358 |
| 2016–2016 | LAST-ONLINE-NORMALIZED | 53.068 | 6.136 | -0.944 | 190/176 | 0.000 | 0.000 | -2.358 | -2.358 |
| 2016–2016 | LAST-ONLINE-SHRINK | 50.549 | 3.617 | -1.275 | 99/89 | -1.275 | 0.000 | 0.000 | 0.000 |
| 2016–2016 | LAST-FULL-STATIC-ORIGIN | 47.546 | 0.614 | -3.874 | 80/84 | 0.000 | -3.874 | -0.880 | -0.880 |
| 2016–2016 | LAST-FULL-STATIC-EPISODE | 52.125 | 5.192 | -1.611 | 182/173 | 0.082 | -2.165 | 1.086 | 1.086 |
| 2016–2016 | LAST-FULL-ONLINE-ORIGIN | 45.879 | -1.053 | -6.071 | 65/67 | -4.707 | -10.018 | 0.000 | 0.000 |
| 2016–2016 | LAST-FULL-ONLINE-EPISODE | 50.842 | 3.910 | -3.010 | 180/175 | -2.242 | -3.404 | -0.419 | -0.419 |
| 2016–2016 | LAST-FULL-ONLINE-NORMALIZED | 50.842 | 3.910 | -3.010 | 180/175 | -2.242 | -3.404 | -0.419 | -0.419 |
| 2016–2016 | LAST-FULL-ONLINE-SHRINK | 45.879 | -1.053 | -6.071 | 65/67 | -4.707 | -10.018 | 0.000 | 0.000 |
| 2017–2017 | LAST-STATIC-ORIGIN | 46.597 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -4.722 | -4.722 |
| 2017–2017 | LAST-STATIC-EPISODE | 46.597 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -4.722 | -4.722 |
| 2017–2017 | LAST-ONLINE-ORIGIN | 47.964 | 1.367 | -1.103 | 20/15 | -1.103 | 0.000 | 0.000 | 0.000 |
| 2017–2017 | LAST-ONLINE-EPISODE | 46.597 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -4.722 | -4.722 |
| 2017–2017 | LAST-ONLINE-NORMALIZED | 46.597 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -4.722 | -4.722 |
| 2017–2017 | LAST-ONLINE-SHRINK | 47.964 | 1.367 | -1.103 | 20/15 | -1.103 | 0.000 | 0.000 | 0.000 |
| 2017–2017 | LAST-FULL-STATIC-ORIGIN | 50.993 | 4.397 | -0.714 | 118/84 | 0.000 | -0.714 | -4.483 | -4.483 |
| 2017–2017 | LAST-FULL-STATIC-EPISODE | 46.597 | 0.000 | 0.000 | 0/0 | -8.905 | 0.000 | -9.804 | -9.804 |
| 2017–2017 | LAST-FULL-ONLINE-ORIGIN | 51.792 | 5.195 | -0.661 | 132/95 | -2.433 | -1.513 | 0.000 | 0.000 |
| 2017–2017 | LAST-FULL-ONLINE-EPISODE | 46.028 | -0.568 | -1.169 | 1/3 | -1.169 | -1.169 | -10.407 | -10.407 |
| 2017–2017 | LAST-FULL-ONLINE-NORMALIZED | 46.028 | -0.568 | -1.169 | 1/3 | -1.169 | -1.169 | -10.407 | -10.407 |
| 2017–2017 | LAST-FULL-ONLINE-SHRINK | 51.792 | 5.195 | -0.661 | 132/95 | -2.433 | -1.513 | 0.000 | 0.000 |
| 2018–2018 | LAST-STATIC-ORIGIN | 44.368 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | -13.934 | -13.652 |
| 2018–2018 | LAST-STATIC-EPISODE | 55.632 | 11.263 | 4.686 | 203/162 | 4.686 | 0.000 | 1.099 | 1.371 |
| 2018–2018 | LAST-ONLINE-ORIGIN | 51.774 | 7.405 | 1.136 | 130/103 | 1.136 | 0.000 | 0.000 | 0.000 |
| 2018–2018 | LAST-ONLINE-EPISODE | 55.632 | 11.263 | 4.686 | 203/162 | 0.000 | 0.000 | 1.099 | 1.371 |
| 2018–2018 | LAST-ONLINE-NORMALIZED | 55.632 | 11.263 | 4.686 | 203/162 | 0.000 | 0.000 | 1.099 | 1.371 |
| 2018–2018 | LAST-ONLINE-SHRINK | 51.215 | 6.847 | 0.294 | 128/103 | 0.294 | 0.000 | -1.404 | 0.000 |
| 2018–2018 | LAST-FULL-STATIC-ORIGIN | 51.030 | 6.662 | 1.327 | 84/60 | 0.000 | 1.327 | -1.624 | -1.624 |
| 2018–2018 | LAST-FULL-STATIC-EPISODE | 56.491 | 12.122 | 5.199 | 201/157 | 1.095 | -0.014 | 1.567 | 1.567 |
| 2018–2018 | LAST-FULL-ONLINE-ORIGIN | 50.740 | 6.372 | 0.685 | 81/58 | -1.961 | -5.721 | 0.000 | 0.000 |
| 2018–2018 | LAST-FULL-ONLINE-EPISODE | 55.695 | 11.326 | 4.503 | 196/155 | -1.447 | -1.354 | 0.838 | 0.838 |
| 2018–2018 | LAST-FULL-ONLINE-NORMALIZED | 55.695 | 11.326 | 4.503 | 196/155 | -1.447 | -1.354 | 0.838 | 0.838 |
| 2018–2018 | LAST-FULL-ONLINE-SHRINK | 50.740 | 6.372 | 0.685 | 81/58 | -1.961 | -5.282 | 0.000 | 0.000 |
| 2019–2019 | LAST-STATIC-ORIGIN | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-STATIC-EPISODE | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-ONLINE-ORIGIN | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-ONLINE-EPISODE | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-ONLINE-NORMALIZED | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-ONLINE-SHRINK | 51.005 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2019–2019 | LAST-FULL-STATIC-ORIGIN | 50.176 | -0.829 | -8.505 | 105/107 | 0.000 | -8.505 | -2.817 | -2.817 |
| 2019–2019 | LAST-FULL-STATIC-EPISODE | 51.205 | 0.200 | -0.984 | 5/4 | -5.531 | -0.984 | -6.784 | -6.784 |
| 2019–2019 | LAST-FULL-ONLINE-ORIGIN | 51.089 | 0.084 | -7.635 | 116/115 | -0.847 | -7.635 | 0.000 | 0.000 |
| 2019–2019 | LAST-FULL-ONLINE-EPISODE | 51.222 | 0.216 | -0.926 | 4/3 | -0.548 | -0.926 | -7.035 | -7.035 |
| 2019–2019 | LAST-FULL-ONLINE-NORMALIZED | 51.222 | 0.216 | -0.926 | 4/3 | -0.548 | -0.926 | -7.035 | -7.035 |
| 2019–2019 | LAST-FULL-ONLINE-SHRINK | 51.089 | 0.084 | -7.635 | 116/115 | -0.847 | -7.635 | 0.000 | 0.000 |
| 2020–2021 | LAST-STATIC-ORIGIN | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-STATIC-EPISODE | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-ONLINE-ORIGIN | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-ONLINE-EPISODE | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-ONLINE-NORMALIZED | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-ONLINE-SHRINK | 57.362 | 0.000 | 0.000 | 0/0 | 0.000 | 0.000 | 0.000 | 0.000 |
| 2020–2021 | LAST-FULL-STATIC-ORIGIN | 45.760 | -11.602 | -15.714 | 165/239 | 0.000 | -15.714 | -3.085 | -2.951 |
| 2020–2021 | LAST-FULL-STATIC-EPISODE | 57.463 | 0.101 | 0.000 | 2/1 | 7.567 | 0.000 | 7.090 | 7.216 |
| 2020–2021 | LAST-FULL-ONLINE-ORIGIN | 46.787 | -10.575 | -14.079 | 129/204 | -1.106 | -14.079 | 0.000 | 0.000 |
| 2020–2021 | LAST-FULL-ONLINE-EPISODE | 57.337 | -0.025 | -0.279 | 2/2 | -0.371 | -0.279 | 6.955 | 7.023 |
| 2020–2021 | LAST-FULL-ONLINE-NORMALIZED | 57.337 | -0.025 | -0.279 | 2/2 | -0.371 | -0.279 | 6.955 | 7.023 |
| 2020–2021 | LAST-FULL-ONLINE-SHRINK | 46.637 | -10.725 | -14.208 | 128/204 | -1.289 | -14.208 | -0.441 | 0.000 |

Reproduction : `node run.js <CSV admis tronqué au 31/12/2021>` ; FNV vérifié, masses par classe et chronologie strictes. Évaluation de la prochaine bougie uniquement ; aucune prédiction de suite, aucun résultat par origine ou poids publié. Pas de réserve, pas de nouveau choix de paramètres.
