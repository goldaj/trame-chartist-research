# Token de semaine achevée et préfixe J+1

Protocole avant fit 38ac0102f7b1e1da864b60d7c4b670336852211a. 76 fixtures d'ancrage et de préfixe, deux replays identiques et 48 ajustements. Semaine UTC fin dimanche (barre connue lundi00), pas de prévision utilisant la fin d'une semaine encore ouverte. Les sept répétitions quotidiennes d'une même semaine ne sont pas sept semaines indépendantes. Support commun amorçage t22 ; l'orientation LAST 2018 diffère de certains pilotes t7/8.

| Fenêtre | N | LAST | WEEK-CLOSED | ROLL7 | PARTIAL | WEEK-PARTIAL | PHASE | WEEK-LAG | WED-ANCHOR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44,059 % | 49,856 % | 49,524 % | 48,529 % | 52,732 % | 46,568 % | 48,709 % | 50,769 % |
| 2016–2016 | 366 | 53,068 % | 50,788 % | 51,685 % | 49,881 % | 51,703 % | 49,158 % | 49,615 % | 47,582 % |
| 2017–2017 | 365 | 46,597 % | 50,489 % | 49,614 % | 48,398 % | 52,388 % | 52,650 % | 50,333 % | 49,796 % |
| 2018–2018 | 365 | 44,368 % | 47,594 % | 49,455 % | 46,082 % | 49,039 % | 47,863 % | 48,111 % | 48,058 % |
| 2019–2019 | 365 | 51,005 % | 51,808 % | 53,370 % | 47,685 % | 48,544 % | 49,144 % | 55,776 % | 48,849 % |
| 2020–2021 | 731 | 57,362 % | 53,243 % | 53,098 % | 44,995 % | 50,428 % | 49,557 % | 49,220 % | 49,107 % |

2020–21 : 104 nouvelles clôtures hebdomadaires, 242/731 états WEEK vs ROLL7 différents et251 vs ancrage mercredi. WEEK-CLOSED 53,243 %, LAST 57,362 %, borne −6,664 pp ; ROLL7 53,098 %, ancrage alternatif49,107 %. Aucun gain transporté. WEEK-PARTIAL 52,732 % en2015, borne positive vs LAST et ROLL7 mais pas vs ancrage alternatif, 50,428 % ensuite. Le préfixe de semaine seul perd nettement en 2020/21. La semaine calendaire contient une autre durée et une autre mémoire que fenêtre glissante ; cela ne suffit pas à confirmer la direction. TWIN gelé non apparié, réserve fermée, pas de réoptimisation sur ces dates. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
