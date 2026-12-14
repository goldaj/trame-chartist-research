# H+1 : repriser un motif passé dans le bon ordre

8252 heures WARM et 8356/8759 heures MONITOR communes, repli sur CUT si l’une des recherches passé/trié/inversé n’a pas de précédent non recouvrant ou si les 48 heures sources ne sont pas complètes. Dans 4040 des origines couvertes 2021 le motif sans ordre a trouvé les mêmes deux continuations et le même âge que le motif ordonné. La suite actuelle n'a jamais été fournie au modèle.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| rolling | 53.723 % | 11 / 19 | 0.24823 | -0.22 |
| ordered | 53.631 % | 79 / 95 | 0.24815 | -0.45 |
| unordered | 53.550 % | 82 / 105 | 0.24831 | -0.51 |
| reverse | 53.495 % | 59 / 87 | 0.24836 | -0.53 |

L’ablation sépare le contenu du triplet de son enchaînement. La suite historique dans le contexte n’est pas assimilée à la prédiction du prochain signe réel. Aucun réglage après MONITOR. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
