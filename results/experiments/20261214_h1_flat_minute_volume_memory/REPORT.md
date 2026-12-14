# H+1 · Le volume des minutes sans déplacement ne bat pas CUT

Entraîné en 2020 sur **8 758 origines**, le correcteur à une pente ne change qu'une décision sur les **8 760** heures 2021 : il ajoute une erreur et n'en corrige aucune. Les **8 759** heures aux données complètes sont communes aux trois variantes ; hors masque, CUT reste inchangé.

| Variante | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Volume des minutes plates signé par le dernier déplacement | 53,796 % | 0,24822049 | 0 / 1 |
| Simple comptage des minutes plates signées | 53,794 % | 0,24821666 | 5 / 6 |
| Volume décalé de 17 positions dans l'heure | 53,683 % | 0,24822054 | 12 / 23 |

La légère baisse du Brier du comptage ne s'accompagne d'aucun gain directionnel. Bootstrap exploratoire de 2 000 tirages de jours UTC appariés : différence du candidat volume contre CUT **[−0,034 ; 0,000] point**. Il serait abusif de conclure à un effet négatif robuste : un seul changement, sur un seul lot. Le volume est total, non signé par l'initiateur ; le signe historique ne transforme pas le volume en mesure de flux d'achat ou de vente. Ne pas chercher un meilleur décalage sur 2021.

Fixtures de signe et lacune conformes ; prix, observations et prévisions par cas privés. Aucune réserve utilisée. Rejeu depuis les données `python replay.py input/BTCUSD_bitstamp_1min_2020.csv.gz input/BTCUSD_bitstamp_1min_2021.csv.gz exotic54/private_predictions.npz`. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
