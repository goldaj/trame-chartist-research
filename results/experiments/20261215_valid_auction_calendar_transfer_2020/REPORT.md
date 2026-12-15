# VALID — Le résultat négatif des adjudications se reproduit en 2020

Le [test 2021](../20261215_valid_auction_matched_error_density/REPORT.md) est rejoué sur les douze diffusions de 2020. Les gains sont des **plafonds avec les réponses**, en points de précision équilibrée ; le témoin conserve mois, jour de semaine, heure UTC et durée.

| Fenêtre | Oracle local 2020 | P95 du témoin | Témoins ≥ réel 2020 | Idem 2021 |
|---|---:|---:|---:|---:|
| H+1, 1 h | +0,057 | +0,069 | 26,3 % | 88,2 % |
| H+1, 24 h | +1,408 | +1,540 | 51,0 % | 69,7 % |
| J+1, 1 jour | +1,916 | +2,238 | 18,5 % | 74,0 % |
| J+1, 7 jours | +9,236 | +11,105 | 65,4 % | 37,5 % |

Aucune des huit comparaisons des deux années ne dépasse P95. Le contraste le plus favorable en 2020 (J+1, un jour) a un rang supérieur de 0,74 après correction des quatre contrastes. Le diagnostic renforce l’idée de **ne pas privilégier ces dates parce qu’elles concentreraient les erreurs de CUT/TWIN**. Il ne teste pas le contenu du communiqué et ne prouve pas l’absence d’un effet. Aucune réserve ni entraînement.

Le pack 2020 H1 a 8 759 origines, pas 8 783 : lacune d’un bloc de 24 heures dans les dates de cible d’avril, sans imputation. Le témoin doit rester entièrement dans le support exact ; toutes les vraies fenêtres sont couvertes. Le pack J+1 a 366 cibles. Rejeu un fil sous verrou VALID : `python check.py parent.py index.json`, avec le [parent 2021](../20261215_valid_auction_matched_error_density/check.py) et l’[index WORLD 2020](../20261215_world_treasury_ten_year_2020_catalog/metrics.json) vérifiés par SHA Git. [Protocole](PROTOCOL.md) · [Garde](SUPPORT.md) · [Code](check.py) · [Agrégats](metrics.json).
