# J+1 — Compter les erreurs passées ne répare pas les erreurs futures

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). 60 évaluations sur six fenêtres, deux replays identiques, 256 fixtures, 116 préfixes des prix, 82 tests de préfixe/perturbation du label courant de la grammaire des erreurs (somme des fenêtres). Un an CAL distinct du TRAIN du décodeur ; aucune mise à jour des tables de correction en test, seulement réinjection des vraies réponses après clôture.

| Fenêtre | LAST | COUNT | FLIP | ERR-LAST | ERR-COUNT | ERR-RUN | ERR-COUNT-SIGN | RETURN-COUNT | LAG7 | ROTATE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 55,274 % | 55,941 % | 53,199 % | 44,424 % | 52,086 % | 50,442 % | 56,557 % | 48,296 % | 49,028 % |
| 2016 | 46,932 % | 54,954 % | 53,068 % | 53,068 % | 49,441 % | 55,101 % | 50,980 % | 52,262 % | 51,951 % | 52,179 % |
| 2017 | 53,403 % | 49,180 % | 46,597 % | 46,597 % | 45,552 % | 49,961 % | 48,870 % | 47,934 % | 46,383 % | 48,901 % |
| 2018 | 55,632 % | 51,347 % | 44,368 % | 44,368 % | 49,570 % | 46,034 % | 48,596 % | 49,396 % | 49,787 % | 47,088 % |
| 2019 | 48,995 % | 50,239 % | 51,005 % | 51,005 % | 47,183 % | 45,954 % | 46,120 % | 47,250 % | 47,249 % | 51,205 % |
| 2020–21 | 57,362 % | 52,992 % | 42,638 % | 57,362 % | 50,467 % | 50,323 % | 51,402 % | 47,912 % | 45,240 % | 47,268 % |

**Conclusion.** ERR-LAST inverse toujours LAST sur quatre fenêtres 2016–19 et ne le modifie jamais en 2020–21. C'est l'orientation globale, pas une grammaire de réparation. En 2015, ERR-LAST réalise 53,199 % contre LAST44,059 % ; borne +4,830 pp, mais inférieur à COUNT55,274 et au témoin RETURN-COUNT56,557. ERR-RUN 2016 55,101 %, borne +1,616 pp vs LAST, mais borne −5,119 contre COUNT et −1,393 contre rotation. En 2020–21, ERR-COUNT 50,467 % (302 flips, 126 réparations/176 dégâts, borne −11,216 pp) ; ERR-RUN 50,323 %, ERR-COUNT-SIGN 51,402 % (118/159). Les trois battent descriptivement le témoin retardé, et ERR-COUNT-SIGN le témoin rotation (borne +0,124 pp), mais perdent largement contre LAST57,362 %. Utiliser la vraie réponse comme lettre suivante reste causal, sans gain établi pour cette représentation. Aucun candidat promu, aucune réserve.
