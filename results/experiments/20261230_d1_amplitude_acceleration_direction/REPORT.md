# J+1 — association direction et accélération d'amplitude

**No-Go.** 48 nouveaux scores et 12 replays, 60 évaluations. Aucun bras avec une borne positive contre LAST et COUNT8 ; aucun score ≥60 %. Trois alias exacts de LAST. [Protocole](PROTOCOL.md) et [code](experiment.js) préenregistrés au commit `f54c2a64f503322ceaa8e5a3243ebef92346c96f`.

Corpus BTC/USD D1 Bitstamp 2012–2021, FNV64 `8bc16902c74ab2e0`, 12/12 BA références identiques à [barycentres](../20261230_d1_signed_mass_barycentre/REPORT.md), 78 125 mots à sept lettres, calcul direct par groupes, inversion et dilatation, 116 préfixes des mots réels à huit retours. Deux exécutions identiques 7009/6915 ms, FNV-1a des résultats JSON compacts (unités UTF-16) `e3b1643d48319879`. Rejeu `node experiment.js <CSV pré-2022 LF>`, fichier exact fin 2021, empreinte vérifiée, pas de prix ni de décisions individuelles publiés. [Agrégats](results.json).

| Fenêtre | n | LAST | COUNT8 | ACCEL | UP-DIR | DOWN-DIR | ASSOC | JOINT | ASSOC-ROT | ASSOC-REV | ASSOC-LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 46,198 | 46,682 | 45,407 | 44,059 | 48,379 | 44,353 | 45,949 | 44,092 |
| 2016 | 366 | 46,932 | 54,954 | 48,919 | 47,692 | 47,692 | 46,932 | 48,077 | 50,403 | 48,031 | 46,932 |
| 2017 | 365 | 53,403 | 49,180 | 53,339 | 54,601 | 52,343 | 51,221 | 52,648 | 50,206 | 52,988 | 46,122 |
| 2018 | 365 | 55,632 | 51,347 | 50,709 | 50,931 | 45,918 | 51,320 | 53,687 | 55,073 | 51,225 | 46,345 |
| 2019 | 365 | 48,995 | 50,239 | 53,415 | 51,569 | 53,249 | 54,279 | 54,063 | 50,822 | 48,595 | 48,080 |
| 2020–21 | 731 | 57,362 | 52,992 | 51,880 | 48,016 | 51,013 | 49,297 | 54,059 | 52,717 | 48,742 | 54,010 |

BA en %, b = borne inférieure bootstrap apparié en points.

- 2019 ASSOC 54,279 % contre LAST 48,995 et COUNT8 50,239 : 95 réparations, 76 dommages, b −0,792 LAST et −3,262 COUNT. Pas de preuve de gain sur les témoins ; le plafond à double support est distinct de la BA apprise avec support TRAIN seulement.
- 2020–21 ASSOC 49,297 % (168R/224D, classe 0 70R/112D, classe 1 98R/112D), b −13,427 LAST 57,362 et −7,959 COUNT8. 722/731 double support, aucune cellule inédite en TRAIN, plafond libre et double support 57,362 %. Les témoins amplitudes tournées et retardées font 52,717 /54,010 % ; les rotations ne préservent toutefois pas nécessairement les marges de transitions.
- JOINT 54,059 % sur 2020–21 : mieux qu'ASSOC (b +1,981), mais 106R128D contre LAST, b −7,180 LAST, −2,682 COUNT8, −2,758 vs ASSOC-LAG7. Plafond libre et soutenu 57,435 %. L'enrichissement améliore un bras faible, pas une référence compétitive.
- Le seul b positif vs LAST est UP-DIR 2015, +0,042 pp, BA46,682 contre COUNT8 55,274 (b −14,235). Le plus haut score nouveau est même un témoin tourné 55,073 % en 2018. Plafond libre maximal JOINT 2015 57,985 %, plafond soutenu maximal DOWN-DIR 2018 57,497 %. Une table parfaite sur ces cellules reste en dessous de l'objectif.

Ne pas retoucher les seuils et ne pas augmenter la cardinalité pour mémoriser les origines. Les tests portent sur un historique précis, non une preuve d'inutilité universelle. Réserve 2022–2026 fermée, aucun ordre, aucune conclusion de rentabilité.
