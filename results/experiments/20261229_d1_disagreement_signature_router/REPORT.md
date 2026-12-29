# J+1 · Les signatures détaillées apportent des corrections ponctuelles, pas de transport

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Six fenêtres chronologiques ; données Bitstamp BTC/USD déjà admises, FNV vérifié, 3 642 contrôles de fixtures et de rotation/qualification, 116 préfixes recalculés. Deux exécutions identiques. BA de tous les bras, sur l'ensemble des origines, repli LAST inclus.

| Fenêtre | LAST | EXACT-RAW | EXACT | COARSE-RAW | COARSE | GLOBAL | LAG | ROT | Oracle toutes oppositions | Oracle qualifié |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 (365) | 44,059 % | 50,404 % | 50,404 % | 46,233 % | 46,233 % | 44,059 % | 42,281 % | 47,315 % | 97,573 % | 57,053 % |
| 2016 (366) | 46,932 % | 48,901 % | 48,901 % | 54,560 % | 51,877 % | 53,132 % | 49,167 % | 47,436 % | 96,886 % | 53,663 % |
| 2017 (365) | 53,403 % | 53,403 % | 53,403 % | 47,690 % | 49,010 % | 53,403 % | 53,403 % | 53,403 % | 97,497 % | 53,403 % |
| 2018 (365) | 55,632 % | 55,632 % | 55,632 % | 47,424 % | 52,658 % | 46,714 % | 55,632 % | 55,632 % | 96,659 % | 55,632 % |
| 2019 (365) | 48,995 % | 51,205 % | 51,022 % | 48,143 % | 49,884 % | 50,706 % | 48,945 % | 48,995 % | 98,621 % | 51,820 % |
| 2020–2021 (731) | 57,362 % | 57,362 % | 57,362 % | 54,285 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 96,185 % | 57,362 % |

**Test primaire.** En 2015, EXACT atteint 50,404 % contre LAST 44,059 % (+6,345 pp, 46R25D, borne +3,477 pp). Le témoin ROT atteint déjà 47,315 % (20R9D), mais EXACT le dépasse (borne +1,027 pp) ainsi que COARSE (borne +0,561 pp). En 2019, EXACT 51,022 contre 48,995 (+2,027 pp, 10R3D, borne +0,602 pp), mais ne dépasse pas COARSE avec borne positive (−4,024 pp). Les cellules exactes qualifiées sont au nombre de 2, 2, 0, 0, 1, 0 au fil des fenêtres ; **aucune en 2020–21**, donc aucun changement et repli exact 57,362 %. COARSE-RAW y perd 3,077 pp (52R64D, borne −4,845), et COARSE qualifié se replie aussi. Pas de transport récent, pas de promotion.

Le témoin ROT modifie effectivement les identités à LAST/compte égaux (entre 83 et 129 changements par demi-année). Il n'apparie pas le budget de bascules après qualification. Les oracles libres élevés (96,185–98,621 %) ne suffisent pas : sur les seules cellules exactes qualifiées, même le plafond ne franchit pas 60 % dans aucune fenêtre. La résolution du problème de sélection nécessite de nouvelles observations ou un mécanisme causal distinct, pas un choix après coup entre EXACT et COARSE. Aucun label futur dans la sélection et aucune réserve ouverte.

Rejeu : `node run.js CHEMIN_CSV_BORNE_2012_2021` (FNV obligatoire). Ne publier ni observations par origine, ni poids ni identifiants des cellules.
