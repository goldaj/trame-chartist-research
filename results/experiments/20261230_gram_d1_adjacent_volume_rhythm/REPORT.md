# Rythme local de concordance prix-volume J+1 — résultat négatif

Protocole et code gelés avant calcul : [5b3ccd18e593d2b85da5f3a94e7e132312f2984d](https://github.com/goldaj/trame-chartist-research/commit/5b3ccd18e593d2b85da5f3a94e7e132312f2984d). Même série Bitstamp et même cible que le parent [Kendall](../20261230_gram_d1_volume_kendall/REPORT.md), sans données 2022–2026. Node/V8, un calcul synchrone, 10,038 s puis 8,910 s ; résultats identiques, FNV64 JSON 9be4711eb1d00c. Reproduction : `node run.js <csv_borné>`. Les 6 561 fixtures, 116 vérifications par préfixe et 72/72 BA du parent passent. Distinctions réelle/rotation sur fixtures : ADJ 6 538, RUN 6 394, REPEAT 4 396. 108 scores/rejeux dont 36 nouveaux, pas 108 nouvelles stratégies.

| Test | N | LAST | COUNT8 | ADJ | ADJ-ROT | RUN | RUN-ROT | REPEAT | REPEAT-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 48,660 | 46,950 | 45,836 | 41,897 | 45,423 | 43,644 |
| 2016 | 366 | 46,932 | 54,954 | 45,568 | 48,892 | 43,819 | 44,963 | 49,762 | 48,397 |
| 2017 | 365 | 53,403 | 49,180 | 51,513 | 51,681 | 46,520 | 55,121 | 45,199 | 46,122 |
| 2018 | 365 | 55,632 | 51,347 | 50,845 | 51,152 | 53,029 | 57,461 | 51,942 | 49,850 |
| 2019 | 365 | 48,995 | 50,239 | 54,909 | 49,409 | 53,644 | 53,348 | 52,183 | 50,225 |
| 2020–2021 | 731 | 57,362 | 52,992 | 51,874 | 53,483 | 55,872 | 54,414 | 50,440 | 53,348 |

## Décisions et plafond

Sur 2020–21, RUN atteint **55,872 %** contre LAST 57,362 %, 71 réparations contre 77 dégâts (classe 0 : 21/51 ; classe 1 : 50/26). Borne de différence LAST −4,037 pp, COUNT −0,438 pp, absolue 52,742 % ; 444 codes diffèrent du parent signé, 731/731 ont appui TRAIN mais 692/731 double appui. RUN-ROT 54,414 %, sans test de gain apparié direct entre RUN et sa rotation ; comparaison descriptive. ADJ 51,874 % contre rotation 53,483 %, REPEAT 50,440 % contre rotation 53,348 %. Les nouveaux codes font effectivement changer les décisions, pas uniquement les étiquettes. Le plafond rétrospectif avec double support récent reste au plus **58,177 %** (REPEAT), réel 50,440 %. Aucun gain robuste aux deux témoins.

Maximum sur toutes fenêtres : RUN-ROT 2018 57,461 % (témoin, non la grammaire réelle), borne LAST −2,151 pp, COUNT +1,538 pp ; plafond double appui 58,984 %. Puis 54,414 % en 2020–21. Sur 36 nouveaux scores : 3 bornes positives LAST, 1 COUNT8, 0 les deux, 0 scores ou plafonds soutenus ≥60 %. Ni signal confirmé, ni promotion, ni nouveau choix de paramètres. La proximité de certaines configurations à LAST n'indique pas une correction réellement disponible. Les différences de granularité et les seuils ne sont pas un gain d'information. Aucun conseil de placement.

[Résultats agrégés](results.json) · [Protocole](PROTOCOL.md) · [Code](run.js).
