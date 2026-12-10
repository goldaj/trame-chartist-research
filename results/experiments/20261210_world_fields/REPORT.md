# WORLD · Le champ le plus facile à prévoir n’est pas le signe du dernier mouvement
Les probabilités gelées du token monde sont regroupées par champ, sans nouvel entraînement. Les états des cinq blocs et les contenus macro restent exigés. On change seulement le nombre de champs demandés pour les trois marchés : la cible projetée est volontairement plus facile et **ne remplace pas** le token entier.

| Champs gardés par marché | H+1 exacts / 6 599 | J+1 exacts / 274 |
|---|---:|---:|
| Signe du dernier mouvement | 954 | 32 |
| Signe de l’efficacité du chemin | 3 094 | 132 |
| Sens de la première rupture | 1 324 | 49 |
| Les trois, mot complet | 143 | 6 |

Sur les nouveaux blocs BTC seuls, le signe de l’efficacité est exact **79,13 % H+1** et **77,74 % J+1**. Le signe du dernier mouvement atteint **52,93 %** et **54,01 %**. Ces comparatifs ne mesurent pas la direction du BTC en fin d’heure ou de lendemain : des fenêtres adjacentes se chevauchent, et le signe de l’efficacité peut persister même lorsque la dernière bougie change de sens. Les mots d’or négocié PAXG concentrent la perte la plus élevée des trois blocs à l’heure (3,624 bits conditionnellement à une nouveauté). Garder les champs riches, mais calculer des mesures par champ et utiliser un témoin de persistance avant d’attribuer un gain à la grammaire.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_fields.py) · [Agrégats](metrics.json). Deux exécutions identiques, projection intégrale vérifiée contre les scores originaux. Aucune réserve ni fichier par cas publié. Passer les archives WORLDHOUR puis WORLDTOKEN en arguments.
