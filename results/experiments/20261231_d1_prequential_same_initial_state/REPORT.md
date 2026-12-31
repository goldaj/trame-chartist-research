# J+1 · La mise à jour après chaque clôture : séparer initialisation et apprentissage

[Protocole](PROTOCOL.md) gelé au commit `0b072acfb455c6b5faa126f50bdcedf8f20b0af2`. 72/72 BA du parent répliquées exactement ; 48 nouveaux scores de témoins gelés à état initial identique, 120 évaluations/rejeux, zéro nouvel alphabet. 135 géométries, 6 561 mots, 116 préfixes, 48 égalités premier score à état identique et contrôles du label courant, 48 préfixes de37. Deux reprises identiques 7.212/7.076s, FNV des agrégats `4005e821cf06d6d1`. Aucun accès réserve.

| Test | Code | TRAIN seul | TRAIN+CAL gelé | EXPAND | borne vs même gel | 365 gelé | ROLL365 | borne vs même gel |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | 44,059 | 43,310 | -2,238 | 55,941 | 55,941 | 0,000 |
| 2015 | COUNT8 | 55,274 | 56,571 | 56,721 | -3,090 | 57,934 | 54,993 | -5,621 |
| 2015 | ORIGIN-CLOSE | 53,364 | 51,534 | 50,023 | -4,496 | 53,731 | 53,799 | -5,270 |
| 2015 | ORIGIN-OPEN | 46,102 | 46,018 | 47,419 | -1,803 | 50,729 | 51,091 | -3,926 |
| 2016 | LAST | 46,932 | 46,932 | 51,026 | -0,099 | 53,068 | 53,068 | 0,000 |
| 2016 | COUNT8 | 54,954 | 55,256 | 55,256 | 0,000 | 55,018 | 54,158 | -3,021 |
| 2016 | ORIGIN-CLOSE | 51,868 | 52,244 | 50,742 | -3,005 | 51,740 | 48,388 | -7,096 |
| 2016 | ORIGIN-OPEN | 46,978 | 49,167 | 46,026 | -5,290 | 52,940 | 50,275 | -6,897 |
| 2017 | LAST | 53,403 | 46,597 | 48,317 | -0,885 | 46,597 | 50,713 | 0,434 |
| 2017 | COUNT8 | 49,180 | 49,180 | 49,379 | -0,684 | 47,445 | 52,681 | -0,244 |
| 2017 | ORIGIN-CLOSE | 52,390 | 52,390 | 52,251 | -1,153 | 50,103 | 47,179 | -8,200 |
| 2017 | ORIGIN-OPEN | 49,136 | 48,538 | 48,046 | -2,536 | 48,641 | 47,889 | -6,378 |
| 2018 | LAST | 55,632 | 44,368 | 50,140 | -1,078 | 44,368 | 50,129 | 0,539 |
| 2018 | COUNT8 | 51,347 | 50,620 | 53,218 | 0,332 | 51,400 | 51,352 | -3,368 |
| 2018 | ORIGIN-CLOSE | 49,982 | 49,982 | 51,542 | 0,254 | 46,250 | 48,184 | -1,644 |
| 2018 | ORIGIN-OPEN | 51,545 | 51,545 | 50,291 | -3,108 | 45,618 | 49,176 | -1,798 |
| 2019 | LAST | 48,995 | 51,005 | 51,005 | 0,000 | 51,005 | 51,005 | 0,000 |
| 2019 | COUNT8 | 50,239 | 50,506 | 50,506 | 0,000 | 46,319 | 51,055 | -0,754 |
| 2019 | ORIGIN-CLOSE | 52,150 | 52,266 | 51,901 | -1,206 | 54,064 | 57,022 | -0,273 |
| 2019 | ORIGIN-OPEN | 49,663 | 50,027 | 48,262 | -7,784 | 51,369 | 48,113 | -7,815 |
| 2020–21 | LAST | 57,362 | 57,362 | 57,362 | 0,000 | 57,362 | 56,535 | -1,933 |
| 2020–21 | COUNT8 | 52,992 | 53,069 | 53,069 | 0,000 | 49,710 | 52,548 | -1,153 |
| 2020–21 | ORIGIN-CLOSE | 50,780 | 52,937 | 52,937 | 0,000 | 50,878 | 53,103 | -1,360 |
| 2020–21 | ORIGIN-OPEN | 47,951 | 54,310 | 54,877 | -0,540 | 54,304 | 55,208 | -0,896 |

BA en %, bornes en points. Sur 2020–21, ORIGIN-OPEN 47,951 → **54,310** avec l'extension avant le test, puis **54,877** en ligne : +6,359 points proviennent du changement d'initialisation, +0,567 du feedback, borne −0,540 (32 réparations de classe1, 23 nuisances classe0). Avec fenêtre365 :54,304 gelée→55,208 en ligne, +0,904 point, borne −0,896, 63 réparations/56 nuisances. LAST gelé57,362 reste supérieur. CLOSE-EXPAND et COUNT8-EXPAND sont des alias exacts de leur gel étendu sur la fenêtre récente, malgré 731 mises à jour.

CLOSE-ROLL365 en 2019, 54,064 gelé→57,022 en ligne, borne −0,273 et 33R/23D ; borne absolue51,727. Il bat les deux références mises à jour dans cette fenêtre, mais la fenêtre récente donne 53,103 contre gel50,878 et borne −1,360, toujours inférieur à LAST. Ne pas traiter la variante 2019 comme transport.

**4/48 bornes positives** pour le retour en ligne à état identique, 21/48 gains ponctuels, 9/48 alias. Les quatre bornes positives sont LAST-ROLL 2017/2018, COUNT8-EXPAND 2018 et CLOSE-EXPAND 2018 ; aucune sur 2020–21. 7/48 bornes positives des nouveaux gels face au TRAIN seul (extension et changement de fenêtre distingués dans la table). Max toutes politiques 57,934 %, aucun 60 %. Les effets d'initialisation sont souvent plus importants que les mises à jour ; le mécanisme de retour reste pertinent pour un dispositif réel mais n'est pas confirmé comme source robuste de gain ici. Aucune promotion.

[Code](run.js) · [Agrégats](metrics.json). Réserve fermée.
