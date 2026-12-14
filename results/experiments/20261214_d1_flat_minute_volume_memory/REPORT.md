# J+1 · Le volume des minutes sans déplacement ne bat pas TWIN

Entraînement sur **363** cibles 2020 et comparaison sur **365** cibles 2021, dont 364 avec 24 heures M1 complètes. Hors masque, TWIN est inchangé. Le volume des minutes à dernier prix inchangé est pondéré par le signe du dernier déplacement déjà observé dans l'heure, sans prétendre mesurer les achats et ventes initiateurs.

| Variante | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Volume signé des minutes plates | 54,307 % | 0,249955 | 1 / 6 |
| Comptage signé | 54,828 % | 0,250071 | 2 / 5 |
| Volume tourné dans chaque heure | 54,560 % | 0,250022 | 4 / 8 |

Le volume simultané perd **1,39 point** contre TWIN. Intervalle exploratoire à douze blocs mensuels et 2 000 rééchantillonnages : **[−2,76 ; 0,00] points** ; pas de gain ni de preuve forte d'un effet négatif généralisé. La rotation abîme aussi la référence et ne valide pas le volume. Le résultat rejoint le [pilote H+1](../20261214_h1_flat_minute_volume_memory/REPORT.md), sans que les deux lots constituent des époques indépendantes. Ne pas chercher de nouveau décalage sur 2021.

Fixtures UTC, minutes manquantes et somme des volumes conformes. Un masquage de nom de fonction a été corrigé au contrôle avant lecture des étiquettes. Sources et relecture : `python replay.py input/BTCUSD_bitstamp_1min_2020.csv.gz input/BTCUSD_bitstamp_1min_2021.csv.gz daily39/private_predictions.npz`. Aucun prix ou résultat individuel publié, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
