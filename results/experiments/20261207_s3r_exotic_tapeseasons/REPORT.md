# H1-308 TAPESEASONS : deux mois supplémentaires, 120 heures de flux qualifiées

[Protocole](../../../research/s3r_exotic/PROTOCOL_308_TAPESEASONS.md), `68c5da6966ed187a615876f102aaaef67228489a` ; 4 avril et 10 octobre 2019. Quatre requêtes officielles et 12,58 Mo de ZIP ensemble, empreintes et bornes respectées. 48/48 heures concordent avec les bougies sur les neuf champs. 2 880 minutes présentes, aucun trou d'identifiant ni inversion de temps relevés dans ces deux lots.

| Mesure (nouveaux jours) | 4 avril | 10 octobre |
|---|---:|---:|
| Part médiane horaire du volume dans les rafales strictes | 5,30 % | 5,61 % |
| Signe différent du flux net de l’heure | 7/24 | 4/24 |
| Signe différent du témoin tuples inversés | 11/24 | 7/24 |
| Signe différent avec la gestion moins stricte des égalités | 1/24 | 3/24 |

Sur les cinq dates, la rafale stricte est calculable pendant 120/120 heures ; son signe diffère du flux net sur 34/120 heures, et le traitement des égalités change 16/120 signes. Cela montre un autre descripteur de la même place, **pas** de direction prévisible. Le jour d'exécution n’est pas une preuve de réception ; le seuil de 20 ms ne mesure aucune latence réseau. Le capteur reste à tester sur un calendrier TRAIN/MONITOR beaucoup plus large avec retard témoin et prix/volume seuls. Ne pas faire d'ajustement à partir des 120 heures seules.

`python -m research.s3r_exotic.tapeseasons_h1_308 --out exotic308` ; deux replays identiques. Aucun fit, prix ou événement publié ; réserves intactes.
