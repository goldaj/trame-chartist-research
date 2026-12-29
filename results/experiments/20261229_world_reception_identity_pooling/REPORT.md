# Pooling des identités de réception multi-actifs

Préenregistrement [PROTOCOL](PROTOCOL.md), deux replays identiques (SHA256 des sorties complètes cd24e5ff687f795736330cee9840f221e4abd49f78a3cbbb5dd4a348b285ecf1), 16 SHA d'entrée vérifiés et 564 contrôles de préfixe. 288/288 résultats historiques identiques dans tous leurs champs précédents ; 192 bras supplémentaires, 480 évaluations. Deux poids λ prédéfinis ; le parent AGE de STALE-ID est un témoin agrégé associé et non une projection bijective, car AGE comporte une information de délai supplémentaire. L'interpolation est heuristique. Support nul reproduit le parent, et les retards sont artificiels. Pas de nouvelle série, réserve fermée.

| Scénario | Actif | Année | LAST | COUNT | FULL4 | FULL16 | CARRY4 | CARRY16 | FRESH4 | FRESH16 | STALE4 | STALE16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rotated-fixed | BTC | 2019 | 51,005 | 47,367 | 50,290 | 51,005 | 51,884 | 51,934 | 51,005 | 51,005 | 53,878 | 51,504 |
| rotated-fixed | BTC | 2020 | 57,362 | 55,636 | 56,807 | 57,362 | 52,270 | 52,319 | 57,362 | 57,362 | 52,043 | 56,636 |
| rotated-fixed | ETH | 2019 | 56,510 | 51,904 | 52,504 | 52,652 | 52,190 | 52,190 | 54,433 | 54,433 | 52,288 | 52,288 |
| rotated-fixed | ETH | 2020 | 55,271 | 51,169 | 57,163 | 57,356 | 55,394 | 55,394 | 55,161 | 55,161 | 56,818 | 56,818 |
| rotated-fixed | XRP | 2019 | 58,100 | 53,899 | 56,380 | 56,380 | 52,541 | 52,104 | 56,787 | 56,787 | 56,169 | 56,787 |
| rotated-fixed | XRP | 2020 | 56,684 | 51,982 | 57,056 | 57,056 | 55,703 | 56,320 | 57,087 | 57,087 | 57,534 | 57,087 |
| rotated-fixed | LTC | 2019 | 53,709 | 54,032 | 54,887 | 53,311 | 53,063 | 53,063 | 55,728 | 54,032 | 55,698 | 54,032 |
| rotated-fixed | LTC | 2020 | 53,245 | 55,104 | 53,762 | 54,096 | 53,270 | 53,270 | 53,929 | 52,430 | 52,794 | 52,430 |
| weekly-outage | BTC | 2019 | 51,005 | 47,367 | 50,290 | 51,005 | 52,267 | 51,253 | 52,302 | 50,310 | 50,523 | 52,751 |
| weekly-outage | BTC | 2020 | 57,362 | 55,636 | 56,807 | 57,362 | 56,823 | 56,945 | 51,172 | 53,927 | 52,147 | 51,907 |
| weekly-outage | ETH | 2019 | 56,510 | 51,904 | 52,504 | 52,652 | 54,434 | 54,434 | 53,032 | 53,051 | 53,962 | 53,932 |
| weekly-outage | ETH | 2020 | 55,271 | 51,169 | 57,163 | 57,356 | 53,141 | 53,141 | 50,713 | 50,782 | 50,008 | 49,152 |
| weekly-outage | XRP | 2019 | 58,100 | 53,899 | 56,380 | 56,380 | 57,285 | 56,742 | 49,698 | 53,024 | 52,338 | 52,813 |
| weekly-outage | XRP | 2020 | 56,684 | 51,982 | 57,056 | 57,056 | 55,704 | 57,318 | 53,117 | 56,293 | 55,458 | 56,488 |
| weekly-outage | LTC | 2019 | 53,709 | 54,032 | 54,887 | 53,311 | 53,986 | 54,204 | 54,550 | 53,994 | 54,017 | 53,251 |
| weekly-outage | LTC | 2020 | 53,245 | 55,104 | 53,762 | 54,096 | 51,482 | 51,491 | 50,489 | 49,986 | 50,862 | 51,257 |
| staggered-delay | BTC | 2019 | 51,005 | 47,367 | 50,290 | 51,005 | 52,069 | 51,653 | 51,787 | 51,787 | 54,028 | 50,673 |
| staggered-delay | BTC | 2020 | 57,362 | 55,636 | 56,807 | 57,362 | 55,609 | 55,303 | 52,278 | 52,278 | 53,685 | 57,037 |
| staggered-delay | ETH | 2019 | 56,510 | 51,904 | 52,504 | 52,652 | 53,541 | 54,003 | 56,854 | 56,854 | 55,963 | 58,324 |
| staggered-delay | ETH | 2020 | 55,271 | 51,169 | 57,163 | 57,356 | 51,775 | 51,898 | 53,943 | 53,943 | 51,193 | 52,395 |
| staggered-delay | XRP | 2019 | 58,100 | 53,899 | 56,380 | 56,380 | 61,961 | 60,649 | 58,009 | 58,673 | 56,501 | 57,089 |
| staggered-delay | XRP | 2020 | 56,684 | 51,982 | 57,056 | 57,056 | 53,216 | 55,912 | 53,013 | 52,807 | 52,504 | 51,801 |
| staggered-delay | LTC | 2019 | 53,709 | 54,032 | 54,887 | 53,311 | 56,314 | 56,314 | 51,824 | 51,824 | 55,743 | 54,970 |
| staggered-delay | LTC | 2020 | 53,245 | 55,104 | 53,762 | 54,096 | 52,386 | 52,386 | 50,709 | 50,709 | 51,194 | 51,771 |

- Aucun des 192 bras ne présente une borne strictement positive vs LAST, COUNT, parent et enfant simultanément. 50/192 reproduisent exactement le parent, 12/192 l'enfant. Le pooling augmente parfois le score d'un décodeur faible sans dépasser celui qui était déjà disponible.
- BTC pannes hebdomadaires : FRESH-ID-POOL16 53,927 % contre 48,592 % pour FRESH-ID (borne +2,459 pp), mais toujours sous le parent UNKNOWN et LAST 57,362 (borne −5,930). 53/731 signatures FRESH n'ont aucun support TRAIN ; 100/731 pour STALE. CARRY-POOL16 reproduit CARRY 56,945 %, sans gain. À délai fixe, FULL-POOL16 reproduit LAST 57,362 %.
- XRP décalage 2019 : CARRY-POOL4 atteint 61,961 % (borne +1,137 vs LAST, +5,197 vs COUNT, +1,555 vs enfant mais −0,864 vs CARRY), puis 53,216 % en 2020/21 (borne −6,070 vs LAST). C'est un résultat sur XRP sous retard synthétique, pas BTC ; aucun 60 % confirmé. Le 16 reproduit CARRY 60,649 / 55,912 %, échec de transport.
- LTC FULL-ID déjà 59,084 % en 2019 ; POOL4 le réduit à 54,887 %, puis 53,762 % récent sous COUNT55,104. Les trois scénarios FULL sont des répétitions de mêmes décisions, non des preuves indépendantes. ETH récent FULL-POOL16 57,356 % mais parent exact et borne négative vs LAST.

Pas de preuve que le support soit à lui seul le plafond, aucun nouveau candidat promu. [Code](run.py) · [Métriques fixe](metrics-fixed.json) · [pannes](metrics-weekly.json) · [décalé](metrics-staggered.json). Témoins complets du [lot précédent](../20261229_world_reception_identity/metrics.json), dont les champs sont vérifiés en parité ; fichiers de ce lot conservent les huit nouveaux bras et BA des témoins, plus les métadonnées d'entrée. Pas de prix ni prévision par origine.
