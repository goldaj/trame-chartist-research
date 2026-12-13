# VALID · Le gain probabiliste de la boucle vient surtout des décisions conservées

Rejeu du [pilote J+1 à aire orientée](../20261213_d1_forecast_residual_chirality/REPORT.md), sur les **1 096 mêmes dates**. Meilleur Brier ne signifie pas meilleur choix de direction.

| Témoin | Décisions changées | Réparées / dégradées | Δ Brier sur directions changées | Δ Brier sur directions inchangées |
|---|---:|---:|---:|---:|
| TWIN | 130 | 64 / 66 | −0,0000152 | −0,0002265 |
| Même tête, signe de l’aire neutralisé | 99 | 54 / 45 | −0,0000669 | −0,0001729 |

Sur le premier comparatif, **93,7 % du gain Brier** est porté par les jours où le sens prédit reste le même. Les contributions sont calculées sur le dénominateur commun de 1 096 jours et s’additionnent. La direction reste à **54,920 % contre 55,103 % TWIN**, et le surcroît vs témoin à tête fixe ne valide pas le dépassement de TWIN.

En choisissant rétrospectivement la bonne décision parmi ces deux seules sorties, le plafond est **60,958 %**. Pour atteindre 60 %, un sélecteur causal devrait capter **83,6 % de ce gain pondéré maximal** même sans créer d’erreur. Le candidat ne montre pas cette capacité. Maintenir le verdict négatif de ce pilote ; ne pas sélectionner ses sorties par le Brier.

[Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Ajustement rejoué à l’identique, aucun paramètre ni seuil nouveau. `OPENBLAS_NUM_THREADS=1 python replay.py <archive-TWIN>` ; aucun prix ou fichier par jour publié. Réserve fermée.
