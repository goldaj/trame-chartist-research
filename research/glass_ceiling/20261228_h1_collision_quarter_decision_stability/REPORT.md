# Collision H+1 : les cellules de changement ne traversent pas les quatre trimestres TRAIN

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 12 archives 2018 seulement, 8740 origines TRAIN et trimestres de 2140 / 2184 / 2208 / 2208 origines. 13 552 contrôles exacts rationnels. LAST conserve la même orientation dans chacun des quatre trimestres.

| Bras | Cellules divergentes vues | Vues aux quatre trimestres | Même décision aux quatre | Stable leave-one-quarter | Origines TRAIN en cellules divergentes / stables LOO |
|---|---:|---:|---:|---:|---:|
| DIRECTED | 2 | 0 | 0 | 0 | 9 / 0 |
| UNDIRECTED | 3 | 0 | 0 | 0 | 14 / 0 |
| VERTEX | 2 | 0 | 0 | 1 | 16 / 5 |
| FIX4 | 0 | 0 | 0 | 0 | 0 / 0 |
| CLOCK-LAG | 9 | 0 | 0 | 0 | 31 / 0 |
| TOKEN-LAG | 4 | 0 | 0 | 1 | 23 / 7 |

**Aucune des 20 cellules divergentes vues à travers les six bras n'apparaît dans chacun des quatre trimestres** ; en particulier aucune origine de Q1 n'appartient à une cellule jugée divergente par le fit complet. Ce n'est pas que les directions trimestrielles de ces cellules sont démontrées contradictoires : elles manquent de support temporel. Le test plus permissif de laisser un trimestre de côté conserve une cellule VERTEX et une TOKEN-LAG, seulement 5 et 7 origines TRAIN respectivement. Les fits LOO se recouvrent, ils ne sont pas quatre expériences indépendantes. Le seuil cinq par classe et trimestre n'est même pas activé puisque le filtre de présence suffit ici. La forte orientation globale LAST et les rares corrections potentielles expliquent pourquoi un gros changement de découpe ne change presque jamais la décision H+1 ; ce diagnostic ne démontre ni imprévisibilité du BTC, ni absence de gain avec d'autres entrées.

Aucun accès DEV, aucune nouvelle prévision de marché, pas de retune, réserve fermée.
