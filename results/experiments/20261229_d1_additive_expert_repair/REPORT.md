# J+1 — Routeurs additifs des erreurs d'experts

[Préenregistrement](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Deux replays exacts, 72/72 résultats historiques en parité, 18 nouveaux, 90 évaluations. TRAIN des experts et du routeur disjoints, mêmes origines et bootstrap.

| Fenêtre | LAST BA % | COUNT8 | BITS | GROUP | PROB | PROB borne vs COUNT8 (pp) |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 52,285 | 52,285 | 55,692 | -2,996 |
| 2016 | 46,932 | 54,954 | 53,425 | 53,425 | 53,068 | -7,239 |
| 2017 | 46,597 | 49,180 | 44,616 | 44,616 | 46,597 | -7,243 |
| 2018 | 55,632 | 51,347 | 45,691 | 45,691 | 44,368 | -11,998 |
| 2019 | 48,995 | 50,239 | 51,005 | 51,005 | 51,005 | -3,554 |
| 2020–21 | 57,362 | 52,992 | 51,681 | 51,681 | 57,362 | 1,056 |

**Lecture.** Aucun groupe des sept experts n'est dupliqué sur les TRAIN routeurs (sept classes singleton pour six fenêtres). GROUP reproduit BITS ; ne pas compter ces deux bras comme deux mécanismes indépendants. Le routeur PROB inverse toutes les décisions de LAST en 2016, 2018 et 2019, et n'en change aucune en 2017 et 2020/21. La régression d'erreur sur la classe équilibrée est principalement un sélecteur d'orientation, pas une correction fine sur le support étudié.

2015 : PROB 55,692 % contre LAST 44,059 % (+11,633 pp ; 130R88H, borne +5,747 pp), mais COUNT8 55,274 %, borne −2,996 pp. 2018 : inversion complète 44,368 % contre LAST 55,632 % (162R203H, borne −17,693 pp). 2020/21 : PROB égale exactement LAST 57,362 %, borne positive contre COUNT8 seulement parce que LAST y est déjà meilleur. BITS 51,681 %, 110R148H, borne −9,427 pp vs LAST.

**Conclusion.** La réduction du nombre de paramètres par rapport à la signature exacte n'apporte pas de correction robuste. Le meilleur routeur non alias manque toujours de transport. Ajouter un témoin inversion fixe et une contrainte explicite sur le contrôle de changement d'orientation sur TRAIN avant toute nouvelle tentative ; pas de sélection précoce sur le monitor. Rien ne confirme 60 %, réserve 2022–26 fermée.
