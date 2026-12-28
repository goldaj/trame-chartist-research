# J+1 — voisinage de Hamming disjoint

[Protocole](PROTOCOL.md) épinglé à d931c15d01ada87c3ac426ec7080c3817754d5a8 avant calcul. Sur quatre blocs historiques disjoints de quatre signes, compter distance minimale, multiplicité des voisins et indice du plus récent ; comparer au premier bloc seul, au retournement d'ordre et au complément. Le minimum ne requiert aucun label. 1 048 576 mots binaires de 20 lettres : distance XOR vérifiée contre calcul bit à bit, invariance au complément commun ; ajouter trois bits anciens ne modifie pas l'émission. Minimum strictement meilleur que le premier bloc dans 631 248 fixtures, 443 584 ex æquo ; inversion d'ordre modifie le minimum dans 458 152, complément dans 669 216. Ce n'est pas une nouvelle donnée de marché.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44.059 | 53.068 | 46.597 | 44.368 | 51.005 | 57.362 |
| WORD | 48.711 | 53.590 | 48.859 | 51.843 | 49.992 | 52.177 |
| MIN | 49.056 | 52.161 | 48.040 | 55.600 | 51.370 | 55.434 |
| TIES | 48.995 | 49.249 | 52.846 | 51.641 | 47.982 | 54.369 |
| NEAREST | 46.371 | 49.267 | 47.643 | 48.279 | 48.558 | 53.559 |
| MIN-TIES | 50.126 | 47.234 | 53.475 | 51.141 | 48.962 | 51.194 |
| MIN-NEAREST | 46.469 | 50.403 | 47.470 | 52.238 | 53.711 | 54.295 |
| FIRST | 49.892 | 46.337 | 49.119 | 49.791 | 46.885 | 53.512 |
| REVERSE-MIN | 44.612 | 52.418 | 46.796 | 55.674 | 51.620 | 56.011 |
| COMP-MIN | 44.706 | 44.038 | 45.049 | 46.882 | 49.641 | 52.636 |

BA en %. 60 ajustements (10 bras × 6 fenêtres) sur dates communes. Derniers 731 jours : 401 minima stricts, 335 ex æquo ; MIN 55.434 contre LAST 57.362, 74 réparations/87 dégradations, borne appariée -5.489 pp. REVERSE-MIN 56.011 ; borne -3.878 vs LAST, -0.261 vs FIRST. En 2018 seulement, REVERSE-MIN atteint 55.674 avec bornes +6.149 vs LAST et +1.713 vs FIRST ; ne se transporte pas. MIN-TIES améliore LAST en 2015/17 mais pas le témoin FIRST. Les minima et leurs multiplicités ne confèrent donc pas un gain robuste à travers les époques. Aucun 60 % confirmé, aucune promotion, aucun poids/prix/prédiction publié, réserve fermée.

[Résultats agrégés](metrics.json), [code JS](run.js) : fournir seulement les lignes antérieures à 2022 du CSV Bitstamp épinglé ; hash FNV1a64 exigé. Exactitude du dernier signe reproduite sur toutes les fenêtres malgré le décalage d'une origine au début du support TRAIN. Aucune nouvelle archive.
