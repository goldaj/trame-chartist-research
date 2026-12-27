# Transfert horaire de la paire d'excursions

[Protocole préalable](PROTOCOL.md), `ba113102cc91af37df19eb759b8a076fbfef352d`. 8 fits, 16 évaluations. 8 750 TRAIN 2018, deux fenêtres TEST de 1 454 heures. 256 fixtures, REL=1 dans **11 658** mots TRAIN/TEST (le courant, le retourné et le retardé contrôlés), conformément à la preuve J+1. Toutes les valeurs de clôture et origines restent privées.

| TEST | LAST | RANGE | DOM | ORDER | REL | JOINT | REV | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,871 % | 54,871 % | 54,942 % | 54,871 % | 54,871 % | 54,892 % | 54,871 % | 54,942 % |
| 2019NovDec | 57,089 % | 57,089 % | 57,089 % | 57,089 % | 57,089 % | 56,441 % | 57,089 % | 57,089 % |

**Pas de gain transporté.** JOINT 54,892 vs LAST 54,871 % (136 choix changés), puis 56,441 vs 57,089 % (163 choix changés) ; bornes −1,281 et −1,745 points. JOINT diffère du témoin REV sur 612/642 symboles et de LAG sur 444/454. REV, RANGE, ORDER et REL reproduisent strictement LAST dans les deux fenêtres. DOM et LAG font un seul choix de plus en août/septembre, une réparation, borne 0 ; aucun changement ensuite. L'invariant prouvé se transporte, pas le gain. Pas de sélection de nouvelle frontière.

[Code](run.py), [agrégats](metrics.json), deux sorties strictement identiques SHA-256 `8528239165305f279669c3a6bc71322e6541450ab1aa90b3773030999fb9552f`. Quatre répertoires natifs 2018 S1/T3/T4 et 2019, SHA vérifiés. CUT gelé non apparié, dates historiques déjà explorées ; réserve 2022–26 fermée, aucun ordre, aucun poids ni cas individuel publié. Pas de promotion.
