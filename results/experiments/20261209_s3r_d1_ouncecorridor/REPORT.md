# D1-788 · OUNCECORRIDOR

**Le test du changement d’unité manque de données d’entraînement.** On attend la sortie puis la rentrée de BTC/PAXG dans son couloir, pendant que BTC/USDT ne quitte jamais le sien. La condition ferme **27 jours sur 351 appariés en 2021 (7,7 %)**, mais seulement **9 en TRAIN 2020**, sous le seuil de 20. Elle ne modifie donc pas TWIN. BTC/PAXG est ici un ratio de deux cours Binance spot, un proxy en or tokenisé, pas une mesure du marché physique.

| Coupe | Émissions TRAIN | Émissions MONITOR | Direction sur les 351 jours |
|---|---:|---:|---:|
| Sortie/retour en PAXG, veto en USDT | 9 | 27 | Non ajusté |
| Sortie/retour en USDT, veto en PAXG | 8 | 26 | Non ajusté |
| Sortie/retour en PAXG retardé, veto USDT | 16 | 24 | Non ajusté |
| Sortie/retour en PAXG sans veto | 33 | 173 | 51,921 % |
| TWIN | — | — | 55,949 % |

Le témoin sans veto change 80 décisions et perd **4,028 points** sur support commun (IC 95 % par blocs mois [−9,760 ; +1,437]), avec Brier nominal 0,249355 contre 0,249667. Sur les 1 826 jours du projet : 53,732 % contre 54,521 %. Ce témoin mélange toutes les sorties en PAXG et ne qualifie pas les 27 cas de désaccord d’unité. Pas d’ajout au registre : le mécanisme à deux couloirs n’a pas été ajusté et le témoin est une sortie/rentrée à une seule unité. Pas de cotation rétrospective ajoutée ; 84 jours TRAIN admissibles après horloge et embargo.

[Protocole](PROTOCOL.md) prépublié (`2bf8b285a1fd986abc23776db1e4b1daf9073bd8`), [code et fixtures](../../../research/token_grammar/ouncecorridor_d1_788.py), [agrégats et empreintes d’entrée](metrics.json). Deux répliques identiques des agrégats (`95de5a6a4de0f8ccc12a365491ea5a875ab8e47de478514d62ca2505dcc5411c`) et des sorties privées (`0961499db0d0cf8190e86bea768f26beaa6da4c2d63332a4f7ebe7d0019e1e22`). Commande à partir des entrées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.ouncecorridor_d1_788 SORTIE`. Réserve 2022–26 fermée ; aucun ordre, aucun prix brut ni prédiction individuelle publié.
