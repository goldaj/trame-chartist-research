# Monde J+1 — Le masque de transfert strict plafonne encore BTC

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 96 évaluations (dont 8 diagnostics oracle), deux replays fichiers identiques, 16 SHA, 256 mots, 125 fixtures de porte et 184 préfixes. 148 TRAIN, 184 hors fit pour chauffe. Pour chaque actif, cinq décodeurs COUNT figés (quatre natifs/donneurs et un pool) comparés au LAST natif. Aucun label courant dans le choix du modèle.

| Actif / fenêtre | LAST | COUNT | POOL | BEST90 | GATE3 | GATE2 | GATE1 | LAG | ANTI | MASQUE POOL | Oracle GATE3 | Activations GATE3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 45,337 % | 47,367 % | 49,976 % | 49,576 % | 48,945 % | 51,605 % | 49,061 % | 53,814 % | 50,939 % | 53,432 % | 75 |
| BTC 2020–21 | 57,362 % | 52,943 % | 55,636 % | 54,938 % | 56,259 % | 55,713 % | 55,490 % | 56,865 % | 55,287 % | 56,939 % | 58,692 % | 111 |
| ETH 2019 | 56,510 % | 51,904 % | 53,765 % | 53,483 % | 56,510 % | 55,432 % | 54,110 % | 56,794 % | 55,677 % | 56,285 % | 56,775 % | 19 |
| ETH 2020–21 | 55,271 % | 51,169 % | 56,129 % | 53,738 % | 55,658 % | 55,686 % | 55,009 % | 55,160 % | 51,637 % | 55,865 % | 61,005 % | 235 |
| XRP 2019 | 58,100 % | 53,899 % | 54,940 % | 56,606 % | 58,469 % | 56,493 % | 57,632 % | 58,024 % | 55,377 % | 57,006 % | 61,403 % | 84 |
| XRP 2020–21 | 56,684 % | 51,982 % | 53,247 % | 53,976 % | 56,425 % | 55,975 % | 54,297 % | 56,249 % | 57,430 % | 56,653 % | 56,813 % | 28 |
| LTC 2019 | 53,709 % | 54,032 % | 52,237 % | 49,129 % | 53,716 % | 49,932 % | 48,266 % | 53,979 % | 53,986 % | 53,716 % | 53,986 % | 7 |
| LTC 2020–21 | 53,245 % | 55,104 % | 52,371 % | 52,212 % | 53,825 % | 52,783 % | 52,052 % | 53,825 % | 51,849 % | 53,153 % | 55,068 % | 133 |

**BTC** récent : porte3 56,259 %, 10 réparations/18 dégâts, borne −2,041 pp vs LAST 57,362 %, borne −1,795 vs retard, −1,363 vs pool sur masque. 111 activations, 28 changements de décision. Même union parfaitement choisie après coup plafonne à 58,692 %, donc insuffisante pour 60 %. **ETH** récent : écart ponctuel +0,387 pp, borne −1,583 ; contre COUNT +0,412 pp et inverse +0,521 pp en bornes, mais pool 56,129 % et oracle61,005 %. **XRP** 2019 porte3 58,469 % (vs LAST borne −1,103, vs pool même masque +0,159, vs pool +1,288, vs COUNT +1,986) et oracle61,403 %, mais récent 56,425 % sous LAST56,684, inverse57,430 %. **LTC** récent porte3 53,825 % vs LAST53,245 (borne−0,294), mais COUNT55,104 % ; oracle55,068 %. Les candidats d'actifs distincts ne résolvent pas le défaut de couverture BTC. Les oracles ETH/XRP ne sont pas des gains validés. Aucun 60 % directionnel confirmé. Réserve fermée.
