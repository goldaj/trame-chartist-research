# H+1 · Les franchissements plus larges sont fréquents, mais leur ordre ne fait rien gagner

| Précision directionnelle équilibrée (8 760 heures par année) | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Au moins un franchissement entre deux clôtures | 56,671 % | 53,642 % |
| Taille retenue, sans ordre | 56,762 % | 53,613 % |
| Direction du dernier franchissement retenu, réappris | 56,762 % | 53,613 % |
| Direction du premier franchissement, témoin inverse | 56,762 % | 53,613 % |
| Dernier franchissement, modèle figé | 56,750 % | 53,569 % |

Les fenêtres incluent au moins un franchissement dans **5 087 / 5 127** heures. Pour les seuils de largeur fixés, **3 081 / 3 123** heures (35,17 % / 35,65 %) ont au moins un saut retenu. Parcourir la liste des paires en sens inverse change **677 / 732 tokens**, mais **zéro direction** face au bras ordonné réappris, qui ne se distingue pas non plus du bras sans ordre en choix de direction. Il y a 76/64 réparations et 79/80 torts face à CUT ; l’IC mensuel du delta 2021 est de −0,402 à −0,004 point. L’écart d’erreur probabiliste est négligeable et ne réplique pas une amélioration par rapport à CUT.

Un test de fixture a bloqué une première implémentation : l’addition de masques booléens ne produisait pas l’état 2. Une fois les états convertis en entiers, la fixture atomique différencie premier et dernier saut ; mutation des labels futurs réussie. Aucun instant ni trajectoire intra-bougie n’est inféré. La rareté seule n’explique pas l’échec de ce token plus fréquent. Pas d’accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py` depuis les entrées qualifiées.
