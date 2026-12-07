# H1-306 RUNPRINT : les rafales signées voient autre chose que la bougie

[Protocole](../../../research/s3r_exotic/PROTOCOL_306_RUNPRINT.md) gelé à `063491a8250a9b79a85c22fab37033b1860774b0` ; trois dates janvier 2019 déjà épinglées, aucun téléchargement. Une seconde finale censurée (169 impressions), temps de l’échange seulement. Les prolongements de même côté avec écart strictement entre 0 et 20 ms et millisecondes non partagées sont mesurables sur 72/72 heures.

| Date UTC | Part médiane horaire de volume concernée | Signe différent du flux net de l’heure | Signe différent du témoin tuples inversés | Signe différent avec la gestion moins stricte des égalités |
|---|---:|---:|---:|---:|
| 1 janv. | 5,43 % | 9/24 | 10/24 | 2/24 |
| 5 janv. | 6,44 % | 7/24 | 9/24 | 4/24 |
| 16 janv. | 6,22 % | 7/24 | 7/24 | 6/24 |
| Total des désaccords | – | 23/72 | 26/72 | 12/72 |

Le témoin change l’ordre des tuples (signe, quantité) dans chaque minute sans modifier leurs marges ni les timestamps, mais ce n’est pas une autre source. La fixture ±1/3 prouve la distinction à bougie identique. Un signal descriptif qui diffère d’une bougie n’est pas une preuve prédictive ; la gestion des millisecondes est elle-même matériellement sensible. Un pilote futur doit garantir plusieurs fenêtres suffisamment larges, intégrer les témoins à marge identique et comparer un capteur retardé.

`python -m research.s3r_exotic.runprint_h1_306 --out exotic306` ; deux replays CPU identiques. Aucun fit, prix ou événement publié ; réserves intactes et aucune latence de réception imputée.
