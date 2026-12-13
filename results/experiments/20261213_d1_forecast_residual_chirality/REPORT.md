# J+1 · Orientation du chemin marge–résidu

Sur **1 096 mêmes dates 2019–21**, le chemin orienté atteint **54,920 %** de précision équilibrée contre **55,103 % TWIN**, soit −0,183 point [−2,725 ; +2,157] et 64 erreurs réparées / 66 succès dégradés. Les champs portent sur les prévisions résolues, pas sur un nouveau signal de marché.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN | 55,103 % | 0,247491 |
| Moyennes + aire absolue | 54,301 % | 0,247401 |
| Aire orientée réelle | 54,920 % | 0,247249 |
| Orientation neutralisée à tête fixe | 54,368 % | 0,247489 |
| Permutation intérieure de la colonne orientée | 53,446 % | 0,248361 |

Neutraliser la colonne change 99 décisions : la tête exploite bien ce champ, mais cela ne suffit pas à battre TWIN en direction. Le Brier est descriptivement meilleur de 0,000242 ; aucune confirmation indépendante. Conserver la distinction entre calibration des probabilités et amélioration par classe. La fenêtre inclut 701 dates TRAIN, 20 jours d’embargo ; aucune réserve ouverte. Ici la référence TWIN est celle de cette cohorte, pas celle des 1 826 jours.

[Protocole](PROTOCOL.md) · [Clarification gelée avant calcul](PROTOCOL_CLARIFICATION.md) · [Code](run.py) · [Agrégats](metrics.json). Précontrôle UTC réussi (trois fixtures, trou rejeté, aucune observation future), deux sorties identiques. Aire calculée avec fermeture géométrique conventionnelle, sans interpréter cette fermeture comme un événement du marché. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-TWIN>`.
