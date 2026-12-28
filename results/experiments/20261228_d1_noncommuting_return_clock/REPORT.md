# Horloge de retour non commutatif · J+1

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 6 561 mots synthétiques, 52 488 préfixes : composition par tableau et application indépendante à chaque point concordent, inversion des signes stable, retard exact. S3 diffère de ABEL, RANK, FIX4 dans respectivement 932, 4 088 et 6 200 fixtures. Le mot abab est pair dans chaque lettre sans être identité; (ab)^3 est identité sans parités paires. Ces deux retours ne sont donc pas imbriqués.

| DEV | LAST | AGE | S3 | ABEL | RANK | FIX4 | CLOCK-LAG | TOKEN-LAG | Borne S3−LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 47,247 | 50,723 | 49,645 | 49,857 | 50,012 | 53,497 | 52,933 | 1,070 |
| 2016 | 53,068 | 49,560 | 49,991 | 51,786 | 53,141 | 49,460 | 53,736 | 52,756 | -8,521 |
| 2017 | 46,597 | 49,130 | 49,902 | 51,638 | 56,872 | 48,537 | 50,515 | 50,363 | -2,551 |
| 2018 | 44,368 | 55,699 | 53,065 | 54,357 | 48,537 | 53,080 | 49,587 | 49,661 | 5,121 |
| 2019 | 51,005 | 48,947 | 47,964 | 52,385 | 49,378 | 48,945 | 47,283 | 49,061 | -9,695 |
| 2020–21 | 57,362 | 55,260 | 49,603 | 54,843 | 51,240 | 50,660 | 49,193 | 49,125 | -11,411 |

**La non-commutativité produit ici une véritable nouvelle horloge**, contrairement à la reconnexion OHLC précédente. Sur la série bornée : 597 mots S3 dont 343 avant cap, ABEL 659 dont 491, RANK 586 dont 291. Sur 731 jours 2020/21, le code S3 diffère de ABEL 497 fois, de RANK 603, de FIX4 664 et du retard d'horloge 443. Mais S3 obtient 49,603 % contre LAST 57,362 %, 148 réparations/192 dégradations, borne −11,411 pp. Contre ABEL 54,843 %, borne −8,205 pp ; contre RANK, borne −5,411 pp. Les gains S3 de 2015 et 2018 sur LAST ne dépassent pas de façon robuste les témoins. 2017 RANK 56,872 %, borne +5,666 pp contre LAST, sans transport en 2020/21. AGE 55,260 % sur 2020/21 reste négatif vs LAST. Donc distinction de grammaire établie, pouvoir prédictif non établi. Aucun réajustement ni promotion. 

48 évaluations ; deux replays identiques en 26 s au total. Rejouer `node run.js <CSV borné, épinglé par le protocole>`. Agrégats uniquement, aucune ouverture de réserve 2022–26.
