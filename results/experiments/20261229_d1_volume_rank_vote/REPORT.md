# Vote directionnel pondéré par le rang du volume J+1

Préenregistrement [PROTOCOL](PROTOCOL.md), deux replays identiques sur 3 632 origines du CSV épinglé, 117 contrôles de préfixe et 768 fixtures synthétiques (256 mots × 3 motifs, 256 cas de volumes égaux, 180 différences vote réel/réversé sur les fixtures ; le champ historique `closed` du résultat compte ici les volumes uniformes, pas les marches fermées). Quarante-neuf signatures de cinq votes dans ces motifs ; ce n'est pas le cardinal exhaustif pour tous les rangs réels. Aucun réglage après lecture, aucune réserve.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne récente vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 46,597 | 55,632 | 48,995 | 57,362 | 0,000 |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | -7,871 |
| VOTE | 47,779 | 50,266 | 54,479 | 45,908 | 52,252 | 47,951 | -13,785 |
| REVERSED | 44,571 | 49,222 | 56,814 | 49,766 | 51,337 | 50,363 | -11,938 |
| MAX | 44,059 | 46,932 | 51,912 | 54,107 | 50,939 | 54,263 | -6,157 |
| MIN | 45,135 | 51,181 | 47,493 | 52,030 | 50,640 | 49,241 | -12,245 |
| JOINT-COUNT | 54,876 | 54,469 | 48,842 | 50,035 | 51,321 | 53,341 | -7,557 |
| JOINT-REVERSED | 53,148 | 54,570 | 49,609 | 51,553 | 50,820 | 53,556 | -7,727 |
| LAG-VOTE | 47,166 | 49,084 | 55,139 | 52,199 | 46,917 | 49,179 | -11,973 |
| ROUTER | 45,670 | 48,013 | 51,912 | 53,065 | 49,842 | 52,251 | -8,280 |

La pondération par volume fait diverger le code VOTE/REVERSED sur 217/731 jours récents ; les signes des extrema de volume s'opposent sur 339/731. Elle ne produit pas une meilleure direction : VOTE 47,951 % contre LAST 57,362 %, 180 réparations et 243 dommages, borne −13,785 pp. En 2017, le témoin volontairement inversé REVERSED atteint 56,814 % contre VOTE 54,479 %, avec bornes positives vs LAST et COUNT, mais 50,363 % récemment. JOINT-COUNT 53,341 %, JOINT-REVERSED 53,556 %, et MAX 54,263 % ; le contraste MAX vs REVERSED (borne +0,055 pp) reste sous LAST et COUNT. ROUTER actif 339/731 mais 178 changements, 71 réparations et 107 dommages. Le volume ordonné est différent de la direction, et le témoin inversé contredit une attribution stable à l'alignement économique. Aucun candidat transporté ; TWIN 56,317 % non apparié, pas de comparaison causale à ce score. Le terme LAG-VOTE désigne le témoin à poids unitaires sur les sept anciens jours et rang réel au dernier. Les 60 évaluations ne sont pas 60 expériences indépendantes.

[Code](run.js) · [Agrégats appariés](metrics.json). Aucun prix, poids ajusté, signal par origine ou ordre publié.
