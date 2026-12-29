# Excursion et rentrée dans l'intervalle de la veille J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/f8bffb1a054c3c05ec5d1d01f28011fe8c5b060f) · [Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 162/162 BA parent identiques, 60 nouvelles, **222 évaluations/rejeux**. FNV 8bc16902c74ab2e0 sur 3 653 jours pré-2022, 26825 fixtures, 116 préfixes, deux replays identiques (4302 et 4267 ms). Même TRAIN et années CAL laissées hors ajustement. Réserve fermée.

## Résultat

La sortie stricte du range précédent existe sur 583/731 origines récentes ; parmi elles 249 clôtures rentrent dans le range et 85 franchissent les deux bords (pas nécessairement celles qui rentrent). OHLC ne révèle ni ordre ni chemin des deux extrêmes. Malgré la fréquence, OUT-CLOSE vaut 45,234 %, REENTRY-MASK 45,307 % contre LAST 57,362 %. EXTENT-DOM fait 54,540 %, 54 réparations classe 0 sans dommage de cette classe, 0 réparation de classe 1 et 87 dommages : borne −5,150 points vs LAST. OVERLAP est **exactement LAST** sur 2020–21. 450/447 codes DOM-CLOSE diffèrent des retards 1/7, sans performance supérieure. Le vocabulaire nouveau n'est pas une nouvelle donnée indépendante, et les interventions asymétriques ne sont pas un gain exploitable.

| Fenêtre | LAST | COUNT8 | OUT-MASK | OUT-CLOSE | REENTRY-MASK | EXTENT-DOM | OVERLAP |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44,059 | 55,274 | 48,062 | 48,561 | 45,123 | 47,480 | 43,793 |
| 2016–2016 | 46,932 | 54,954 | 49,322 | 49,872 | 49,148 | 48,416 | 49,084 |
| 2017–2017 | 53,403 | 49,180 | 50,948 | 51,347 | 53,128 | 48,907 | 52,282 |
| 2018–2018 | 55,632 | 51,347 | 50,909 | 50,460 | 49,440 | 51,526 | 50,643 |
| 2019–2019 | 48,995 | 50,239 | 49,163 | 47,298 | 45,356 | 48,295 | 51,438 |
| 2020–2021 | 57,362 | 52,992 | 52,974 | 45,234 | 45,307 | 54,540 | 57,362 |

3/60 bornes positives LAST (WIDTH en 2015, OUT-MASK et OUT-CLOSE en 2016), 0/60 positives face à LAST et COUNT, 0/60 bornes absolues ≥60 %. Le meilleur nominal récent est le repli exact LAST, absolue 54,311 %. Les extrêmes de t ne déduisent pas la séquence intrabougie, ni le temps de réception ; ne pas retuner les catégories ou sélectionner une année. Aucun nouveau candidat promu.
