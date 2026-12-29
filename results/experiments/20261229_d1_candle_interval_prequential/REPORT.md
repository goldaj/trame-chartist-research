# Retour de la vraie réponse sur les relations OHLC J+1

29 décembre 2026 01 h 44. [Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), commit préalable `998f140e92cb2d792f71abf2b5986f2eeda443a2`. 441 fixtures, préfixes causaux, deux sorties identiques (14,505/13,892s). 108 évaluations dont 36 rejeux FIX en parité exacte BA/NLL/deltas appariés avec le pilote. Chaque cible est enregistrée après sa clôture ; aucune prévision déjà émise n'est modifiée.

| Fenêtre | LAST FIX/ONLINE | COUNT8 FIX/ONLINE | RANGE FIX/ONLINE | BODY FIX/ONLINE | DISAGREE FIX/ONLINE | JOINT FIX/ONLINE |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 / 41,948 | 56,571 / 57,286 | 44,176 / 48,646 | 45,055 / 43,991 | 48,823 / 49,390 | 46,735 / 45,887 |
| 2016 | 46,932 / 48,636 | 55,256 / 55,256 | 48,498 / 51,007 | 47,601 / 46,538 | 47,289 / 47,802 | 45,119 / 44,222 |
| 2017 | 46,597 / 48,409 | 49,180 / 49,379 | 45,782 / 45,385 | 50,100 / 52,265 | 47,615 / 49,348 | 46,553 / 45,432 |
| 2018 | 44,368 / 51,795 | 50,620 / 53,218 | 47,208 / 45,501 | 44,553 / 48,031 | 44,918 / 50,299 | 45,748 / 48,210 |
| 2019 | 51,005 / 51,005 | 50,506 / 50,506 | 50,437 / 45,653 | 47,214 / 46,849 | 52,696 / 53,794 | 54,664 / 54,315 |
| 2020–21 | 57,362 / 57,362 | 53,069 / 53,069 | 49,428 / 53,363 | 49,998 / 53,572 | 54,075 / 56,329 | 54,929 / 54,729 |

2020–21 :

| Bras | FIX | ONLINE | DELAY | ONLINE vs FIX (borne pp) | Réparées/nuisances |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | 57,362 | 57,362 | 0,000 | 0/0 |
| COUNT8 | 53,069 | 53,069 | 53,069 | 0,000 | 0/0 |
| RANGE | 49,428 | 53,363 | 53,262 | 0,755 | 129/117 |
| BODY | 49,998 | 53,572 | 54,074 | 0,368 | 147/125 |
| DISAGREE | 54,075 | 56,329 | 56,329 | -0,198 | 104/72 |
| JOINT | 54,929 | 54,729 | 54,705 | -1,253 | 21/22 |

**Conclusion.** La mise à jour après réponse apporte une amélioration exploratoire chez RANGE (49,428→53,363 %, borne +0,755 pp, 129R117H) et BODY (49,998→53,572 %, +0,368 pp,147R125H), mais les deux restent sous LAST 57,362 %. DELAY reste comparable et est même descriptivement supérieur pour BODY (54,074 %, borne +0,923 vs BODY-FIX). DISAGREE-ONLINE 56,329 % contre FIX54,075 %, 104R72H, borne −0,198 pp ; DELAY donne la même BA. 2018 DISAGREE-ONLINE50,299 % vs44,918 %, borne +2,632 pp, mais LAST-ONLINE51,795 et COUNT8-ONLINE53,218 restent supérieurs. 2019 RANGE-ONLINE se dégrade. Les deux témoins LAST/COUNT sont exactement identiques entre FIX/ONLINE/DELAY en 2020–21.

La vraie réponse aide certains décodeurs faibles, sans démontrer que l'immédiateté de l'actualisation est la source du gain ni que ces grammaires surpassent les références causales. Ne pas sélectionner après coup les bras ou périodes positifs. Réserve fermée. Cible 60 % non confirmée.
