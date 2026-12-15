# VALID J+1 — Le gain ne s’attribue pas au croisement des épisodes

Au second semestre, le modèle complet gagne **1,27 point** contre TWIN. Sur les **13 jours croisés**, il corrige une décision contre TWIN, mais dégrade une décision contre le témoin qui ne voit que la durée. Sur les **six jours imbriqués**, il corrige deux décisions, déjà corrigées par le témoin de durée. **Les trois réparations uniques du semestre, au-delà de tous les témoins, sont dans le groupe non résolu**, lequel compte aussi quatre nouvelles erreurs ; ce ne sont pas trois preuves indépendantes du mécanisme croisé.

| Ablation à décision inchangée hors groupe | 1er semestre | 2e semestre |
|---|---:|---:|
| TWIN | 56,95 % | 54,48 % |
| Pilote complet | 52,89 % | 55,74 % |
| Le pilote seulement si le type est résolu | 52,89 % | 56,16 % |
| Le pilote seulement si les épisodes se chevauchent (imbriqués ou croisés) | 56,37 % | 56,16 % |

Le signe de l’écart de la dernière ablation reste différent selon le semestre ; la séparation syntaxique n’ajoute aucune réparation unique dans le groupe croisé. Pour tester une autre version, distinguer d’abord les causes du « non résolu » (épisode encore ouvert, jamais ouvert, égalité d’horloge) et garder durée et présence de données comme témoins. C’est une recommandation pour un essai à préenregistrer, pas un changement au modèle évalué. Rejeu du parent vérifié, aucun nouvel ajustement, mêmes archives et mêmes jours, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
