# GRAM — Prédire qu’une valeur se répète n’est pas prédire la prochaine publication

| Espacement des nouvelles éditions | Exactitude horaire en répétant la dernière valeur | Exactitude à la publication réelle |
|---|---:|---:|
| 2 h | 75,00 % | 50,00 % |
| 8 h | 93,75 % | 50,00 % |
| 24 h | 97,92 % | 50,00 % |

Les éditions sont des bits indépendants et équilibrés, et chaque publication est ponctuelle ou retardée d’une heure. À 24 h, le calendrier qui tient compte de ce retard obtient un Brier d’arrivée de **0,01042**, contre **0,03993** pour une fréquence fixe et **0,04167** pour l’horaire certain. Cela ne change pas la prévisibilité du contenu (Brier **0,25** pour la pièce équilibrée). Le calendrier apprend à dire **quand** on devrait voir une édition ; il ne sait pas **quoi** elle dira.

Pour TRAME : un token horodaté devrait signaler explicitement « pas de nouvelle édition » et distinguer trois scores : arrivée, contenu sur les arrivées et direction BTC sur les origines fixes. Cela évite de récompenser une grammaire qui remplit simplement les trous avec le dernier chiffre. Résultat exact sur la fixture, sans modèle marché ni score directionnel. Rejeu : `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
