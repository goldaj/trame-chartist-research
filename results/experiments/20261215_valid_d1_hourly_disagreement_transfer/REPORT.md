# VALID · Les désaccords horaires révolus donnent un petit gain J+1 en 2021 seulement

Une configuration de l’arbitre a passé le filtre avant 2020 : TWIN prévoit une hausse, au moins deux experts quotidiens s’y opposent et les 24 dernières heures **déjà résolues** appartiennent au tercile où le menu horaire aurait eu le plus de réparations nettes à proposer. Le groupe ne comptait que **21 jours TRAIN**. Il permet 12 réparations pour 8 dommages en 2021, mais seulement 3 réparations pour 5 dommages en 2020.

| Bras J+1 | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Désaccords horaires les plus récents, déjà clos | 56,49 % | 57,06 % |
| Signature horaire retardée de 24h | 57,02 % | 53,80 % |
| Erreurs CUT seules, sans menu horaire | 55,28 % | 53,05 % |
| Oracle du menu quotidien (réponses connues) | 66,84 % | 69,02 % |

Le candidat récent gagne **+1,22 point** face à TWIN en 2021, IC apparié mensuel [−1,12 ; +3,60], avec Brier de 0,249469 contre 0,249992. Le gain ne se reproduit pas en 2020, où le témoin retardé est meilleur. Garder la règle comme piste exploratoire, sans retoucher son filtre sur ces années. Une éventuelle confirmation doit être indépendante. Les 66,84–69,02 % sont des plafonds à réponses connues, pas les prévisions du sélecteur.

[Protocole](PROTOCOL.md) fixé au commit `319dd9c68e990844a8ae1e873a6493522dbc9330`. Comparaison du nombre d’opposants en deux cas : un seul ou au moins deux. Les terciles utilisent les comptes bruts, équivalents à les diviser par 24. 253 désaccords J+1 en TRAIN avec les deux fenêtres H+1 disponibles; 363/366 et 364/364 origines couvertes, TWIN maintenu hors fenêtre. Seuils natifs rejoués, mutation des étiquettes horaires non closes sans effet. `python check.py <TWIN-gelé> <CENSOR-gelé>`; [scores](metrics.json), [code](check.py). Réserve fermée.