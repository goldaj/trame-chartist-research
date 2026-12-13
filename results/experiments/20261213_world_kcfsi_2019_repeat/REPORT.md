# WORLD : hors crise, les composantes du KCFSI peuvent s’annuler

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions sur la chaîne des éditions et les écarts passées. La dernière colonne est une contribution signée dans l’édition, pas une part de variance.

| Mois observé et édition | Retard du mois clos | Variation première à première | Variation dans l’édition | Contribution VIX |
|---|---:|---:|---:|---:|
| [Avr. → 8 mai](https://www.kansascityfed.org/documents/6597/kcfsi_0419.pdf) | 8 j | −0,12 | −0,16 | −0,03 |
| [Mai → 10 juin](https://www.kansascityfed.org/documents/6598/kcfsi_0519.pdf) | 10 j | +0,06 | +0,03 | +0,08 |
| [Juin → 9 juil.](https://www.kansascityfed.org/documents/6599/kcfsi_0619.pdf) | 9 j | +0,05 | +0,05 | −0,02 |
| [Juil. → 8 août](https://www.kansascityfed.org/documents/6600/kcfsi_0719.pdf) | 8 j | −0,18 | −0,18 | −0,05 |

Deux révisions du point précédent, contre quatre sur quatre dans [le pilote de crise 2020](../20261213_world_kcfsi_first_vintage/REPORT.md). En mai, le VIX contribue plus que le net (+0,08 pour +0,03) ; en juin, il va dans l’autre sens que le net. Utiliser une fraction ‘part du VIX’ sans garder le dénominateur peut exploser autour de zéro : préférer contributions signées et résidu non-VIX. Les quatre PDF nomment bien le **spread repo Treasury contre bill à trois mois**, pas l'ancien TED. Les dates suffisent pour la borne à J+1 (lendemain civil de publication, 05 h UTC dans ce lot), pas pour dater une réaction H+1. Huit éditions vérifiées dans les deux lots, pas assez pour établir un gain ; aucune cible BTC consultée.
