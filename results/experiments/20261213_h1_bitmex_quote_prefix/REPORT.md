# H+1 — Les archives de cotations sont groupées par symbole

Les trois requêtes Range renvoient exactement **131 072 octets** avec HTTP 206. Le format est bien `timestamp,symbol,bidSize,bidPrice,askPrice,askSize`, mais **aucun des trois préfixes ne contient XBTUSD**. Il serait faux d'en déduire que les journées ne contiennent pas le contrat : le préfixe 2016 contient quatre blocs de symboles en ordre alphabétique, avec trois retours dans le temps entre blocs ; 2019 et 2021 ne montrent chacun qu'un seul bloc initial.

| Date | Lignes complètes du préfixe | Symboles | Taille du fichier complet |
|---|---:|---:|---:|
| 8 novembre 2016 | 13 176 | 4 | 762 205 octets |
| 8 novembre 2019 | 12 026 | 1 | 39 314 658 octets |
| 8 novembre 2021 | 15 407 | 1 | 52 578 755 octets |

Le tri par symbole est vérifié sur ces préfixes, pas garanti contractuellement sur tous les jours. Ne pas traiter la séquence intersymboles comme des événements ordonnés. Le test du lot XBTUSD (changement de 1 à 100 contrats annoncé pour le 8 juin 2021), la monotonie de ses cotations et le spread restent à vérifier. Prochaine acquisition minimale : **fichier complet 2016 de 0,76 Mo**, filtre local avant toute publication, pas les gros fichiers. Pour qualifier l'heure de réception historique, privilégier ensuite un lot WebSocket brut horodaté indépendamment plutôt que le CSV reconstruit. Pas d’ajustement, aucune citation brute de cotation ni réserve. Décodeur et agrégats reproduits à l’identique sur les trois préfixes.

[Protocole](PROTOCOL.md) · [Code](audit.py) · [Empreintes et comptes](metrics.json).
