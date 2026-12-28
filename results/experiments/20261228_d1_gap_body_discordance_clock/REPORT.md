# Opposition cumuls écart/corps J+1 : des frontières nouvelles, pas de gain durable

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 60 évaluations historiques, 295245 tests de mode et 1476225 contrôles de préfixe et symétrie (chacun vérifie deux propriétés), 868 durées exactement appariées. En cents, g+b égale le retour clôture-à-clôture. Les deux canaux sont disponibles à la clôture ; aucun prix d'ouverture futur et aucune inférence de spread.

| Fenêtre | LAST | DYNAMIC | SIGN-ONLY | LAG-GAP | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 50,870 % | 49,077 % | 50,625 % | 52,003 % | 50,373 % | 50,706 % |
| 2016 | 53,068 % | 49,222 % | 52,665 % | 50,678 % | 51,346 % | 47,894 % | 46,401 % |
| 2017 | 46,597 % | 47,380 % | 51,468 % | 54,602 % | 48,719 % | 48,024 % | 46,151 % |
| 2018 | 44,368 % | 51,578 % | 47,926 % | 51,194 % | 50,709 % | 46,641 % | 48,495 % |
| 2019 | 51,005 % | 50,987 % | 54,264 % | 55,462 % | 52,622 % | 51,002 % | 49,309 % |
| 2020–21 | 57,362 % | 51,871 % | 47,017 % | 50,320 % | 50,584 % | 51,589 % | 50,400 % |

En 2020/21, 203/140/212/182/202 clôtures (DYNAMIC, SIGN-ONLY, LAG-GAP, FIX4, CLOCK-LAG ; différence des cumuls aux extrémités, premier jour non compté). Les clôtures décalées sont appariées globalement ; le compte sur la fenêtre peut différer d'une unité à cause des extrémités. Token DYNAMIC différent de SIGN-ONLY sur595/731, de LAG-GAP 429 et de CLOCK-LAG 307 ; CLOCK-LAG et TOKEN-LAG diffèrent sur 212. DYNAMIC 51,871 % contre LAST 57,362 %, −40 bonnes réponses nettes, borne -9,076 pp. Comparaisons au calendrier décalé et fixe : bornes -2,986 / -2,985 pp, aucune attribution de gain. En 2018 DYNAMIC 51,578 % vs LAST 44,368 %, borne +2,744 pp mais FIX4 reste témoin rival ; LAG-GAP en2017 54,602 % vs46,597 %, borne +2,335 pp, puis 50,320 % en2020/21. Pas de transport. Les champs du JSON any_vs_max, any_vs_anti gardent les noms du banc réutilisé : DYNAMIC vs SIGN-ONLY et vs LAG-GAP respectivement.

Aucune promotion, réserve fermée, CUT/TWIN descriptifs non appariés. Ni prix bruts ni sorties individuelles publiées.
