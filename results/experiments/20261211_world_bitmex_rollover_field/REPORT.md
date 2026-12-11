# BitMEX : variations du taux concentrées au basculement d’échéance

L'[audit des captures](../20261211_world_bitmex_funding_receipt/REPORT.md) trouvait plusieurs valeurs de taux affiché pour cinq échéances ; l'[audit horaire](../20261211_valid_bitmex_hourly_vintage/REPORT.md) n'en trouvait aucune aux origines pleines admises. On précise ici leur chronologie : sur ces deux journées, les **huit changements du taux principal à échéance inchangée** se produisent tous **dans les 36,066 secondes** suivant le premier message de la nouvelle échéance. Aucun après la première minute. Cela ne dit pas que BitMEX a révisé un paiement : une mise à jour asynchrone ou une normalisation du ticker peut expliquer ce résultat.

Pour un premier parseur du token monde, on peut **censurer 60 s après le basculement observé du champ échéance**, garder l'âge de chaque champ distinct et ne jamais reconstruire une série avec le taux final. La marge de 60 s décrit un choix à tester, pas une garantie de la source. Une suite de messages bruts `instrument` et `funding` autour du basculement est nécessaire pour trancher le mécanisme. Les variations de taux prévu ne sont pas incluses dans ce décompte. Aucun fit, aucun score.

Rejouer `python audit.py cache/*.csv.gz` sur les deux fichiers épinglés. Aucun prix ni taux par cas publié.
