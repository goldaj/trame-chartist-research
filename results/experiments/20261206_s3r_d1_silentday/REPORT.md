# D1-83 · SILENTDAY

**Le délai depuis la dernière impulsion aide à prévoir le volume quotidien, pas la direction du jour suivant.** Face au seul jour de la semaine, le Brier du **volume** passe de **0,09382 à 0,08188** (−12,7 % brut). Aucun p ne dépasse 50 % sur les 1 826 jours ; l’encodage fait donc varier des attentes graduelles, sans cas de silence manquant un événement jugé plus probable qu’improbable. 194 impulsions sont observées (10,6 %). Sur le groupe 40–60 %, composé de 49 journées, la probabilité moyenne vaut 41,2 % et le taux observé 46,9 %.

| Prévision de direction D1 | Précision équilibrée | Brier directionnel |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + surprise de volume attendue avant la clôture | 53,80 % | 0,247839 |
| TWIN + surprise prédite à partir du calendrier seul | 53,90 % | 0,247858 |
| TWIN + événement et prévision séparés | 53,84 % | 0,247864 |

Différence face à TWIN : **−0,72 point** (IC mensuel apparié 95 % [−1,57 ; +0,07]), un seul pli annuel gagnant. H1-153 montrait déjà que mieux prévoir un événement n'est pas forcément le bon chemin pour le **signe** du rendement suivant. Aucun candidat promu. Prévisions de volume hors pli y compris pour le TRAIN de direction ; pas de réutilisation des résultats futurs ni des périodes réservées.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_83_SILENTDAY.md) · [Code](../../../research/s3r_d1/silentday.py) · [Agrégats, cellules et calibration](metrics.json). Fixtures causalité, horloge et échelle passées, référence TWIN et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.silentday --out daily83`. Réserves intactes et pas de résultat individuel publié.
