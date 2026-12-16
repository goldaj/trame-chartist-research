# BTC H+1 : volume signé, entraînement novembre et contrôle février

[Protocole gelé](TRANSFER_FEBRUARY_PROTOCOL.md) · [Code](signed-trade-february-transfer.py) · [Agrégats et empreintes](february-transfer-metrics.json)

Sur **48 heures inédites** (1er février 2020 et 2021), le volume signé BitMEX XBTUSD à marge d'une minute obtient **57,94 %** de précision équilibrée contre **56,08 %** pour CUT et **55,56 %** pour activité/fraîcheur. C'est **2 corrections et 1 nouvelle erreur** face à CUT, soit seulement trois décisions différentes. La même référence 2019-11-01 est recalculée par le même code pour les 24 heures TRAIN. Les deux jours de février 2020/21 n'ont jamais servi à ajuster les coefficients. Aucun contrôle secondaire 2019-02-01 n'a été exécuté.

| Variante | 2020, 24 h | 2021, 24 h | 48 h | Corrections / erreurs ajoutées vs CUT |
|---|---:|---:|---:|---:|
| CUT local | 54,90 % | 57,86 % | 56,08 % | 0 / 0 |
| Activité/fraîcheur | 54,20 % | 57,86 % | 55,56 % | 1 / 1 |
| + volume signé à 1 min | 58,74 % | 57,86 % | 57,94 % | 2 / 1 |
| + volume signé à 5 min | 58,74 % | 57,86 % | 57,94 % | 2 / 1 |
| + OFI carnet à 1 min | 58,04 % | 49,29 % | 53,17 % | 2 / 3 |
| + OFI et volume signé à 1 min | 62,59 % | 49,29 % | 55,56 % | 2 / 2 |

Le critère exploratoire préétabli est atteint : le volume signé bat les deux repères sur le lot groupé et ne leur est inférieur aucune année testée. **Ce n'est pas une validation** : 48 heures sur deux journées, une seule réparation nette, 1,85 point face à CUT, et le lot de novembre ne montrait aucun gain contre le témoin d'activité. Pas de passage des 60 %. L'OFI et la fusion ne transfèrent pas.

Rejeu : archives [Tardis](https://docs.tardis.dev/downloadable-csv-files) validées gzip, formats et ordre de capture contrôlés, 1 342 839 transactions en tout, six empreintes dans les agrégats. Les 72 origines prévues sont toutes disponibles, sans exclusion. Origine stricte o=t−3600, marge de capture fixe. Construire le manifeste `{date: {"quotes": SHA256, "trades": SHA256}}` à partir des valeurs publiées, fichiers nommés `YYYY-MM-DD-quotes.gz` / `YYYY-MM-DD-trades.gz`. Exécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 signed-trade-february-transfer.py <racine CUT> <dossier Tardis> <manifest.json>`. Réserve 2022–2026 fermée. Aucune donnée individuelle publiée.

**Suite :** préspécifier plusieurs journées de MONITOR indépendantes, couvrir les régimes sans changer le modèle, et tester les corrections contre activité/fraîcheur à origines inchangées.
