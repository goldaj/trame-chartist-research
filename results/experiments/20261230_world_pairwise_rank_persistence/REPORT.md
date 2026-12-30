# Persistance des rangs relatifs et renouvellement des classements (WORLD, J+1)

**Résultat négatif.** 24/24 BA parent reproduites ; 64 nouvelles évaluations. 36/64 identiques à LAST, aucune borne strictement positive contre LAST, aucune BA ≥60 %. Quatre bornes positives contre COUNT (ETH 2019), dont trois alias LAST. Aucune promotion.

## Protocole

[Préenregistrement](PREREGISTRATION.md) ; même source Bitstamp 2018–2021, 16 SHA, calendrier UTC et 148 dates TRAIN natives par actif que le [parent](../20261230_world_residual_mass_centers/REPORT.md). Les rendements sont des ppm signés arrondis, avec signe préservé. DOM utilise les comparaisons strictes cible/pairs sur huit jours clos ; NOW uniquement le dernier jour. STABLE mesure la concordance du signe de la même relation d'un jour à l'autre parmi les paires non nulles ; TURN les inversions strictes de rang entre deux pairs, parmi leurs comparaisons non nulles consécutives. Absence de comparaisons strictes → état distinct. JOINT combine DOM et TURN. LAST est ajusté TRAIN ; les codes comprennent LAST brut comme ancrage. Témoins LAG7 et JOINT-LAG7, ainsi que SHIFT (rendements des pairs vieux de sept jours, cible actuelle). Support ≥5 observations de chaque classe sur TRAIN ; repli sur LAST. Les taux nuls et moins d'un tiers sont dans une même classe ; pas de seuil ajusté. Bootstrap 1 000 blocs circulaires 30 jours, borne unilatérale à 5 %, sans correction de multiplicité. Les plafonds (libre et cellules soutenues TRAIN) emploient rétrospectivement TEST, ne prédisent pas. 

6561 fixtures exhaustives sur quatre actifs, deux jours, valeurs ternaires ; invariance de permutation et changement d'échelle, inversion et égalités, comparaison par décompte indépendant ; 188 tests de préfixe. Deux exécutions 2,953 et 3,355 s exactes, SHA-256 du résultat natif b659429a32ee1557bd73a8b5529eb563561fd8d27d06fb805ea7174cb546a225. [Code](run.py), [agrégats](results.json) (JSON réencodé, donc SHA de l'exécution native différent). Aucun prix, volume ou prédiction individuelle publié. Réserve 2022–2026 fermée.

## Diagnostic

- BTC 2020–21 : JOINT 729 codes distincts de DOM (573/731 dates soutenues), pourtant zéro décision modifiée. NOW, STABLE, TURN, DOM, SHIFT et JOINT-LAG7 également exacts LAST (57,362 %). Pour DOM/NOW/STABLE/TURN/JOINT/SHIFT, même le plafond soutenu est LAST. LAG7 56,473 % avec 15 réparations de classe 1 et 25 dommages de classe 0, borne −2,124 points vs LAST. Le témoin JOINT-LAG7 a le plafond 58,023 %, sans gain réalisé.
- ETH 2019 : STABLE 56,363 % contre LAST 56,510 % (6R/7D, b−1,366), mais borne +0,772 vs faible COUNT. Dernière fenêtre 55,741 % vs LAST 55,271 %, b−0,662, inférieur à COUNT 57,356 %. Les autres positifs contre COUNT de 2019 sont NOW, TURN et LAG7, alias LAST.
- XRP 2019 : meilleur plafond soutenu JOINT 58,152 % pour 239/365 dates soutenues ; réalisé 53,054 % contre LAST 58,100 %, b−8,962. Meilleur plafond libre JOINT-LAG7 59,623 %, témoin retardé, en dessous de 60 % même avec labels connus et une décision constante par cellule. TURN est exactement LAST dans les huit fenêtres/actifs.

L'information supplémentaire de rang et de renouvellement ne change pas nécessairement les sorties. Le plafond de cette écriture compacte ne rend pas le seuil atteignable ici ; ne pas déplacer les seuils sur ces fenêtres. 

## Tableau complet

BA et plafonds en %, bornes en points, R/D vs LAST.

| Actif | Période | Code | BA | b LAST | b COUNT | Support | R/D | Libre | Soutenu |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | LAST | 51,005 | — | — | — | — | — | — |
| BTC | 2019 | COUNT | 51,651 | — | — | — | — | — | — |
| BTC | 2019 | RES-Q | 51,005 | 0,000 | -3,619 | 365 | 0/0 | 54,413 | 54,413 |
| BTC | 2019 | DOM | 51,005 | 0,000 | -3,619 | 325 | 0/0 | 57,173 | 56,177 |
| BTC | 2019 | NOW | 51,005 | 0,000 | -3,619 | 365 | 0/0 | 51,426 | 51,426 |
| BTC | 2019 | STABLE | 51,005 | 0,000 | -3,619 | 312 | 0/0 | 52,729 | 51,430 |
| BTC | 2019 | TURN | 51,005 | 0,000 | -3,619 | 328 | 0/0 | 52,584 | 51,172 |
| BTC | 2019 | JOINT | 51,005 | 0,000 | -3,619 | 284 | 0/0 | 59,101 | 55,130 |
| BTC | 2019 | LAG7 | 48,977 | -4,092 | -5,890 | 343 | 6/14 | 57,520 | 57,520 |
| BTC | 2019 | JOINT-LAG7 | 51,005 | 0,000 | -3,619 | 283 | 0/0 | 59,199 | 55,859 |
| BTC | 2019 | SHIFT | 51,005 | 0,000 | -3,619 | 349 | 0/0 | 55,412 | 55,412 |
| BTC | 2020–21 | LAST | 57,362 | — | — | — | — | — | — |
| BTC | 2020–21 | COUNT | 57,365 | — | — | — | — | — | — |
| BTC | 2020–21 | RES-Q | 57,362 | 0,000 | -2,303 | 731 | 0/0 | 57,362 | 57,362 |
| BTC | 2020–21 | DOM | 57,362 | 0,000 | -2,303 | 649 | 0/0 | 57,362 | 57,362 |
| BTC | 2020–21 | NOW | 57,362 | 0,000 | -2,303 | 730 | 0/0 | 57,362 | 57,362 |
| BTC | 2020–21 | STABLE | 57,362 | 0,000 | -2,303 | 674 | 0/0 | 58,296 | 57,362 |
| BTC | 2020–21 | TURN | 57,362 | 0,000 | -2,303 | 674 | 0/0 | 57,607 | 57,362 |
| BTC | 2020–21 | JOINT | 57,362 | 0,000 | -2,303 | 573 | 0/0 | 57,962 | 57,362 |
| BTC | 2020–21 | LAG7 | 56,473 | -2,124 | -3,385 | 689 | 15/25 | 57,404 | 57,404 |
| BTC | 2020–21 | JOINT-LAG7 | 57,362 | 0,000 | -2,303 | 572 | 0/0 | 58,771 | 58,023 |
| BTC | 2020–21 | SHIFT | 57,362 | 0,000 | -2,303 | 689 | 0/0 | 57,362 | 57,362 |
| ETH | 2019 | LAST | 56,510 | — | — | — | — | — | — |
| ETH | 2019 | COUNT | 52,652 | — | — | — | — | — | — |
| ETH | 2019 | RES-Q | 53,818 | -6,400 | -2,522 | 365 | 36/43 | 56,510 | 56,510 |
| ETH | 2019 | DOM | 53,598 | -6,584 | -3,684 | 316 | 27/40 | 56,892 | 56,510 |
| ETH | 2019 | NOW | 56,510 | 0,000 | +0,528 | 365 | 0/0 | 57,589 | 57,589 |
| ETH | 2019 | STABLE | 56,363 | -1,366 | +0,772 | 324 | 6/7 | 57,167 | 56,510 |
| ETH | 2019 | TURN | 56,510 | 0,000 | +0,528 | 309 | 0/0 | 56,510 | 56,510 |
| ETH | 2019 | JOINT | 54,314 | -5,520 | -2,658 | 271 | 23/33 | 57,783 | 56,510 |
| ETH | 2019 | LAG7 | 56,510 | 0,000 | +0,528 | 318 | 0/0 | 56,510 | 56,510 |
| ETH | 2019 | JOINT-LAG7 | 53,353 | -5,795 | -2,857 | 276 | 28/42 | 57,343 | 56,510 |
| ETH | 2019 | SHIFT | 51,700 | -11,456 | -6,889 | 340 | 80/97 | 57,098 | 56,579 |
| ETH | 2020–21 | LAST | 55,271 | — | — | — | — | — | — |
| ETH | 2020–21 | COUNT | 57,356 | — | — | — | — | — | — |
| ETH | 2020–21 | RES-Q | 52,546 | -5,321 | -7,804 | 731 | 59/94 | 55,449 | 55,449 |
| ETH | 2020–21 | DOM | 51,738 | -6,388 | -8,587 | 634 | 128/128 | 55,271 | 55,271 |
| ETH | 2020–21 | NOW | 55,271 | 0,000 | -4,131 | 731 | 0/0 | 55,271 | 55,271 |
| ETH | 2020–21 | STABLE | 55,741 | -0,662 | -3,808 | 664 | 16/10 | 55,768 | 55,741 |
| ETH | 2020–21 | TURN | 55,271 | 0,000 | -4,131 | 674 | 0/0 | 56,349 | 55,271 |
| ETH | 2020–21 | JOINT | 51,213 | -7,087 | -9,289 | 584 | 114/120 | 56,501 | 55,271 |
| ETH | 2020–21 | LAG7 | 55,271 | 0,000 | -4,131 | 632 | 0/0 | 56,655 | 56,655 |
| ETH | 2020–21 | JOINT-LAG7 | 56,641 | -0,725 | -3,495 | 579 | 66/45 | 57,235 | 56,641 |
| ETH | 2020–21 | SHIFT | 50,850 | -8,989 | -10,993 | 685 | 171/199 | 55,271 | 55,271 |
| XRP | 2019 | LAST | 58,100 | — | — | — | — | — | — |
| XRP | 2019 | COUNT | 56,267 | — | — | — | — | — | — |
| XRP | 2019 | RES-Q | 50,558 | -14,228 | -13,137 | 365 | 89/119 | 58,100 | 58,100 |
| XRP | 2019 | DOM | 52,421 | -9,381 | -8,525 | 331 | 57/69 | 58,100 | 58,100 |
| XRP | 2019 | NOW | 50,400 | -11,175 | -10,606 | 365 | 27/61 | 58,100 | 58,100 |
| XRP | 2019 | STABLE | 58,100 | 0,000 | -1,278 | 319 | 0/0 | 58,620 | 58,100 |
| XRP | 2019 | TURN | 58,100 | 0,000 | -1,278 | 304 | 0/0 | 58,100 | 58,100 |
| XRP | 2019 | JOINT | 53,054 | -8,962 | -7,962 | 239 | 48/59 | 58,891 | 58,152 |
| XRP | 2019 | LAG7 | 55,626 | -4,557 | -3,473 | 330 | 16/28 | 59,042 | 58,100 |
| XRP | 2019 | JOINT-LAG7 | 56,026 | -4,344 | -3,083 | 234 | 13/23 | 59,623 | 58,100 |
| XRP | 2019 | SHIFT | 58,100 | 0,000 | -1,278 | 328 | 0/0 | 58,100 | 58,100 |
| XRP | 2020–21 | LAST | 56,684 | — | — | — | — | — | — |
| XRP | 2020–21 | COUNT | 55,998 | — | — | — | — | — | — |
| XRP | 2020–21 | RES-Q | 49,312 | -11,552 | -10,578 | 731 | 158/206 | 56,684 | 56,684 |
| XRP | 2020–21 | DOM | 51,944 | -7,801 | -6,471 | 656 | 96/144 | 56,961 | 56,684 |
| XRP | 2020–21 | NOW | 51,632 | -8,277 | -7,497 | 731 | 74/101 | 56,684 | 56,684 |
| XRP | 2020–21 | STABLE | 56,684 | 0,000 | -1,261 | 654 | 0/0 | 57,292 | 56,684 |
| XRP | 2020–21 | TURN | 56,684 | 0,000 | -1,261 | 665 | 0/0 | 56,952 | 56,684 |
| XRP | 2020–21 | JOINT | 52,407 | -7,277 | -6,223 | 486 | 84/127 | 57,648 | 56,684 |
| XRP | 2020–21 | LAG7 | 55,945 | -3,029 | -2,520 | 655 | 48/48 | 58,010 | 56,684 |
| XRP | 2020–21 | JOINT-LAG7 | 55,732 | -3,213 | -2,676 | 514 | 43/45 | 58,429 | 56,684 |
| XRP | 2020–21 | SHIFT | 56,684 | 0,000 | -1,261 | 636 | 0/0 | 56,951 | 56,951 |
| LTC | 2019 | LAST | 53,709 | — | — | — | — | — | — |
| LTC | 2019 | COUNT | 54,557 | — | — | — | — | — | — |
| LTC | 2019 | RES-Q | 53,498 | -3,230 | -4,052 | 365 | 28/28 | 54,032 | 54,032 |
| LTC | 2019 | DOM | 53,709 | 0,000 | -3,429 | 330 | 0/0 | 53,761 | 53,761 |
| LTC | 2019 | NOW | 52,365 | -5,107 | -5,186 | 365 | 68/71 | 53,709 | 53,709 |
| LTC | 2019 | STABLE | 53,709 | 0,000 | -3,429 | 304 | 0/0 | 54,332 | 53,709 |
| LTC | 2019 | TURN | 53,709 | 0,000 | -3,429 | 317 | 0/0 | 55,886 | 53,709 |
| LTC | 2019 | JOINT | 53,709 | 0,000 | -3,429 | 277 | 0/0 | 56,494 | 53,709 |
| LTC | 2019 | LAG7 | 53,709 | 0,000 | -3,429 | 346 | 0/0 | 57,282 | 55,293 |
| LTC | 2019 | JOINT-LAG7 | 51,982 | -5,683 | -6,760 | 291 | 35/42 | 58,348 | 54,482 |
| LTC | 2019 | SHIFT | 53,453 | -2,624 | -3,816 | 313 | 34/34 | 54,910 | 53,709 |
| LTC | 2020–21 | LAST | 53,245 | — | — | — | — | — | — |
| LTC | 2020–21 | COUNT | 51,372 | — | — | — | — | — | — |
| LTC | 2020–21 | RES-Q | 52,735 | -2,426 | -1,527 | 731 | 51/61 | 53,978 | 53,978 |
| LTC | 2020–21 | DOM | 53,245 | 0,000 | -0,458 | 625 | 0/0 | 53,732 | 53,732 |
| LTC | 2020–21 | NOW | 52,030 | -4,360 | -2,242 | 730 | 123/147 | 53,390 | 53,245 |
| LTC | 2020–21 | STABLE | 53,245 | 0,000 | -0,458 | 661 | 0/0 | 53,779 | 53,245 |
| LTC | 2020–21 | TURN | 53,245 | 0,000 | -0,458 | 665 | 0/0 | 54,429 | 53,245 |
| LTC | 2020–21 | JOINT | 53,245 | 0,000 | -0,458 | 539 | 0/0 | 55,878 | 53,803 |
| LTC | 2020–21 | LAG7 | 53,245 | 0,000 | -0,458 | 682 | 0/0 | 54,386 | 54,386 |
| LTC | 2020–21 | JOINT-LAG7 | 50,705 | -4,816 | -3,489 | 591 | 56/73 | 56,014 | 55,456 |
| LTC | 2020–21 | SHIFT | 51,859 | -3,377 | -2,339 | 641 | 53/70 | 53,584 | 53,245 |
