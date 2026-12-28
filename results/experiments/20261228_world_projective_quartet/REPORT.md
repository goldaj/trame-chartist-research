# Jeton monde à birapports projectifs — transport sur quatre actifs

[Protocole avant fit](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Gel avant fit](https://github.com/goldaj/trame-chartist-research/commit/1921fcc7c7b68a92b44033787e48a3e309eb80b4)

16 SHA de sources natifs, 625+24 quadruplets, 75 ordres faibles, 12/12 codes fins, 216 triples de pairs. 64 évaluations ; premier lancement arrêté avant données par import manquant (correction documentée) ; seconde exécution terminée et sortie agrégée récupérée par réexécution inchangée en fichier local, sans réajustement. Périmètre common 4 actifs, 360 TRAIN/365 DEV en 2019, 725 TRAIN/731 DEV en 2020/21. Les trois dates LTC hors année déclarée sont exclues par le lecteur. Aucun prix ni cas publié.

| Cible | DEV | LAST | COUNT | COARSE | FINE | COUNT-OWN | COUNT-PEER | P-LAG | UNAN |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 49,811 | 48,763 | 46,852 | 50,825 | 52,618 | 52,436 |
| BTC | 2020–21 | 57,362 | 59,011 | 53,877 | 55,370 | 55,757 | 55,318 | 51,601 | 57,304 |
| ETH | 2019 | 56,510 | 53,396 | 54,461 | 57,392 | 53,493 | 50,965 | 55,365 | 53,699 |
| ETH | 2020–21 | 55,271 | 55,506 | 53,887 | 52,065 | 55,948 | 54,041 | 54,222 | 55,451 |
| XRP | 2019 | 58,100 | 56,267 | 56,237 | 53,454 | 52,255 | 58,605 | 57,738 | 56,086 |
| XRP | 2020–21 | 56,684 | 57,538 | 56,394 | 56,394 | 55,191 | 54,908 | 56,493 | 56,166 |
| LTC | 2019 | 53,709 | 53,086 | 50,458 | 50,458 | 49,017 | 54,264 | 50,803 | 53,363 |
| LTC | 2020–21 | 53,245 | 51,533 | 51,396 | 50,679 | 53,816 | 49,754 | 53,282 | 50,571 |

BA en %. BTC 2020/21 : COUNT 59,011 % reproduit le score descriptif antérieur, borne +0,677 pp contre LAST. UNANIMITY 57,304 %, 7 réparations/20 dégradations contre COUNT, borne −3,072 pp. Le score de 60,524 % de l'ancienne unanimité de dominance n'est pas répliqué par une unanimité projective. COUNT-PEER 55,318 % contre P-LAG 51,601 %, borne +0,814 pp, mais −7,078 pp contre COUNT. Ainsi un témoin décalé plus faible ne suffit pas. En LTC 2020/21 COUNT-OWN 53,816 %, borne +0,077 pp contre COUNT, −1,338 pp contre LAST ; XRP 2019 COUNT-PEER 58,605 %, borne −3,748 pp contre LAST, −0,989 contre COUNT. Aucun gain transporté et aucun critère de promotion atteint. Les actifs ne sont pas des répétitions indépendantes. Les divergences COARSE/FINE ne prouvent pas une information indépendante par rapport à l'ordre. Réserve fermée ; pas de conclusion financière.
