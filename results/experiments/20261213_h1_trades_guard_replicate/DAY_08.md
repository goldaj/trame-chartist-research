# Réplication 2/3 : 8 novembre 2021

Trois dernières tranches acceptées ; 33 065 575 octets, SHA-256 officiel vérifié (`b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd`). Le [comparateur](check.py) confirme **1 440/1 440 minutes** pour OHLC, volume et nombre de transactions. **2 349 581 exécutions** et 985 621 voisinages partageant le même horodatage (41,95 %). Ce sont des horodatages archivés d'exécution, pas des observations de réception.

| Garde de fin d'heure | Volume masqué | Signes de flux modifiés | Bandes terminales déplacées | Premiers paquets changés |
|---:|---:|---:|---:|---:|
| 1 s | 0,0229 % | 0/24 | 3/24 | 0/24 |
| 5 s | 0,1082 % | 0/24 | 3/24 | 0/24 |
| 60 s | 1,3170 % | 0/24 | 9/24 | 1/24 |

À 60 s, une bande disparaît (comptée séparément) et un signe de clôture change ; le flux signé reste du même côté. Comme le [1er novembre](DAY_01.md), la garde modifie plus souvent les bandes terminales que les premiers paquets : respectivement 13 contre 4, puis 9 contre 1. Le troisième lundi préspécifié (22 novembre) sera rapporté sans modification du protocole. Signal purement structurel, sans entraînement, nouvelle cible ni score BTC. Seuls des agrégats sont publiés.
