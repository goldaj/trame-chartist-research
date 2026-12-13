# D1 — Déphaser les ruptures du triangle casse l’alias, pas le plafond

Sur le même lot de **330 jours d'ajustement et 318 jours 2021 d'évaluation**, les deux bras lisent le marché autour des mêmes **3 488 ruptures de signe** en évaluation. L'un lit le mouvement de BTC/USDT après chaque rupture, l'autre avant, toujours dans la fenêtre déjà fermée. Les signatures diffèrent dans **243/318 jours (76,42 %)**. Le vrai champ n'est pas une transformation affine des marges et du témoin sur TRAIN : résidu maximal 1,058 pour la tentative de reconstruction.

| Bras sur 318 jours | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | **58,181 %** | **0,248978** | — |
| Marges seules | 54,344 % | 0,249854 | 8 / 20 |
| Lecture une heure avant la rupture | 54,336 % | 0,249211 | 15 / 27 |
| Lecture une heure après la rupture | 54,973 % | 0,249713 | 11 / 21 |

La lecture après rupture gagne nominalement **0,637 point** sur le témoin, IC apparié mensuel [−2,440 ; +3,361], et reste à **−3,208 points** de TWIN [−7,260 ; +0,422]. Pas de supériorité établie, malgré un meilleur contrôle que l’inversion de colonnes précédente. Ne pas retoucher les heures, ni assimiler un résidu de clôtures au produit d’un arbitrage exécutable. Niveaux appariés par archive et règle d'horloge, réception réelle inconnue.

[Protocole](PROTOCOL.md) · garde UTC, fixture avant/après, aucune heure non close, deux replays identiques. Aucun accès aux périodes réservées.