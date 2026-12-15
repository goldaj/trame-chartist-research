# Or H+1 : retirer un créneau ne résout pas la dépendance au mois d’entraînement

Rejeu identique des bras XAU/USD avec mai et juin 2019 à 180 observations, puis 198 heures en juin 2020/21. Il s’agit du gain en balanced accuracy des dates exactes face aux simples rendements. Neuf créneaux de 22 cas chacun. Aucun tri de créneaux avant le fit et aucune réestimation.

| Test / fit | Tous les créneaux | Écart après retrait d’un créneau à la fois |
|---|---:|---:|
| 2020 / mai | +1,03 pt | −0,58 à +2,27 |
| 2020 / juin | −2,13 pt | −3,28 à −1,14 |
| 2021 / mai | −3,03 pt | −4,55 à −0,39 |
| 2021 / juin | +3,32 pt | +2,51 à +5,68 |

Le petit effet 2020/mai disparaît sans 12 h UTC (+1,54 point en contribution pondérée). En 2021/juin, sept créneaux sur neuf vont dans le même sens, mais changer le mois de fit renverse le résultat sans qu’un seul créneau puisse l’expliquer. Ce n’est ni un test de robustesse par saison ni un signal de marché validé. Réserve fermée.
