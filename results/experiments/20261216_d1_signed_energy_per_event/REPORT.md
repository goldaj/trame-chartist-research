# J+1 · Séparer la taille des mouvements de leur fréquence ne donne pas un meilleur signe

| Précision directionnelle équilibrée | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,65 % | 55,70 % |
| Énergie moyenne par mouvement signé | 56,97 % | 55,16 % |
| Fréquence des mouvements de chaque signe | 56,40 % | 54,80 % |
| Énergie totale par signe | 56,31 % | 55,40 % |
| Témoin : amplitudes tournées de huit heures | 56,31 % | 56,18 % |

La normalisation change le token sur **73/67 jours** face à la somme et **204/205** face à la fréquence ; pourtant elle ne change le signe de TWIN que **11 puis 6 fois**. Cela donne **6 corrections pour 5 torts**, puis **2 pour 4**, avec intervalles de différence −1,10 à +1,81 / −1,62 à +0,51 point. Le témoin décalé bat même le token réel en 2021. La Brier s’améliore légèrement face à TWIN brut, mais l’année 2021 ne bat pas le témoin recalibré par le signe seul.

Le découpage est différent, mais son apport directionnel n’est pas reproduit. Aucun choix de seuil sur les lots, précontrôle UTC et test de mutation du futur réussis, réserve intacte. [Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py` depuis la racine des entrées qualifiées.
