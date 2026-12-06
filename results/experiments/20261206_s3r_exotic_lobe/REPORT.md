# Cycle 46 · LOBE : une tête supervisée par famille

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/b270c69d73aec10189f8defbf65cfad11899f037/research/s3r_exotic/PROTOCOL_46_LOBE.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h aux deux étages. Huit têtes compressent les 128 champs en huit probabilités relatives au taux TRAIN. Le second étage ne reçoit que des champs produits hors pli chronologique sur les trois années précédentes. Les témoins utilisent les mêmes groupes mélangés que FIBER ou un décodeur direct entraîné sur le même lot que le second étage.

| Année | Ancre globale | PIVOT | Brut 128 | Brut 8 | LOBE | Groupes mélangés | Brut 8, lot interne | Ancre, lot interne |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,47 % | 53,47 % | 53,48 % | 53,65 % | 53,72 % | 53,28 % |
| 2018 | 56,66 % | 57,23 % | 56,68 % | 57,29 % | 56,56 % | 56,67 % | 57,05 % | 56,71 % |
| 2019 | 55,60 % | 57,19 % | 56,96 % | 56,98 % | 57,24 % | 57,30 % | 57,18 % | 55,52 % |
| 2020 | 56,00 % | 56,58 % | 56,24 % | 56,58 % | 56,29 % | 56,54 % | 55,86 % | 55,57 % |
| 2021 | 53,63 % | 53,55 % | 53,22 % | 53,42 % | 53,04 % | 52,94 % | 53,04 % | 53,42 % |
| Regroupé | 55,01 % | 55,54 % | 55,24 % | 55,48 % | 55,22 % | 55,32 % | 55,25 % | 54,80 % |

**Résultat négatif.** La lecture par familles est derrière les groupes mélangés (−0,10 pp, IC95 apparié [−0,27 ; +0,07], une année positive sur cinq) et derrière le témoin frugal sur le même lot interne (−0,04 pp). Les bornes corrigées ne démontrent pas de gain. Même une compression supervisée n'extrait pas ici de meilleur signal que les trois rangs PIVOT. Aucun 60 % atteint ou confirmé.

Contrôles : embargo interne et externe, intervention sur labels futurs sans effet sur les sorties, masque neutre, groupes et parité des bras inchangés face à FIBER. Deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.lobe --out exotic46`. [Provenance, métriques et cohortes](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** quitter cette famille d'empilement. Essayer de distinguer géométrie de clôture et probabilité de rebond en découpant le trajet en excursions signées autour d'un centre causal, avec un témoin qui garde les mêmes marges temporelles.
