# TRAME : témoin de sélection du meilleur score parmi des grammaires gelées

**Diagnostic, pas nouveau signal.** Sur BTC 2020/21, on conserve toutes les décisions et leur accord mutuel, puis on déplace ensemble les labels d’un nombre de jours prédéfini dans chaque année. Pour chaque rotation, on prend le meilleur score parmi la référence et les grammaires gelées. Aucun entraînement, aucune lecture de la réserve 2022–2026. Score : balanced accuracy.

| Horizon | Lot | Variantes | Rotations | Meilleur score réel | 95e centile du meilleur score placebo | 95e centile de l’avance placebo sur le repère |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 17 520 h | 8 | 32 761 | CUT **55,31 %** | 50,86 % | +0,77 pt |
| J+1 | 731 j | 7 | 2 601 | TWIN **56,32 %** | 54,41 % | +3,65 pts |

Aucune rotation ne produit 60 % : maxima 51,56 % à H+1 et 57,49 % à J+1. **À J+1, se tromper de stratégie en choisissant le meilleur score une fois le lot vu peut donc fabriquer plusieurs points d’avance sur TWIN**, même dans ce petit jeu de témoins. Cela ne signifie ni que tous les gains similaires sont fortuits ni que 60 % est hors d’atteinte. Le véritable espace de recherche est beaucoup plus large que ce lot gelé.

Limites : les rotations ne sont pas indépendantes et ne sont pas un test de permutation valide sous toutes les dérives de marché. H+1 conserve l’heure UTC (une coupure de 24 h en 2020 vérifiée, sans décalage d’heure) ; J+1 conserve le cycle hebdomadaire hors raccord. Les centiles décrivent seulement ces témoins, pas des seuils de p-valeur. Un candidat figé devra toujours être testé sur une cohorte indépendante.

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Pas de prédictions individuelles publiées.
