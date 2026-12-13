# J+1 · Vingt-quatre signes horaires ne suffisent pas à rendre le croisement fréquent

Les signes viennent des deux places sur le même support horaire et s’arrêtent une heure avant l’origine quotidienne. Les cibles sont des clôtures UTC ; trois fixtures de clôture passent et les agrégats ont été reproduits.

| Année | Jours appariés | Croisements réels | Désaccord synchrone | Croisements après retard artificiel d’une heure | Plafond réel |
|---|---:|---:|---:|---:|---:|
| 2020 | 355/366 | 15 | 252 | 249 | **58,956 %** |
| 2021 | 358/365 | 6 | 150 | 199 | **56,232 %** |

Les croisements réels contiennent **9** et **2** erreurs TWIN. Corriger idéalement toutes ces erreurs fait passer les repères annuels de 56,652 % et 55,698 % aux plafonds indiqués, pas à un score mesuré. Les intervalles de variations horaires retenus ne se chevauchent pas entre jours retenus ; cela n’établit pas l’indépendance des jours. L’alignement artificiel augmente le nombre de croisements d’un facteur **16,6** et **33,2**. C’est une alerte sur l’horloge, non un signal, sans ajustement, accès réserve ou export de données par cas. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).