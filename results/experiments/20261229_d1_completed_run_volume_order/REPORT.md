# J+1 · Ordre du volume dans un run complet : pas de gain

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json), préenregistrement `9e3aae70c16480a1ffda86bba23eed255ff09bb1`. 4 178 fixtures, 116 préfixes, deux replays CPU identiques. 54 scores et 6 oracles de masque.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | R/D récent | Borne vs LAST récente (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 | 0/0 | 0,000 |
| COUNT | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | 99/133 | -7,871 |
| LAST-LEN | 51,555 | 51,062 | 46,692 | 54,071 | 51,917 | 49,882 | 139/180 | -11,194 |
| LAST-BAG | 48,763 | 43,919 | 48,549 | 53,520 | 51,255 | 48,562 | 107/171 | -12,325 |
| LAST-ORDER | 48,917 | 47,500 | 48,259 | 45,133 | 48,014 | 51,182 | 81/146 | -9,187 |
| LAST-LEN-BAG | 49,611 | 47,280 | 48,625 | 51,326 | 51,869 | 47,182 | 174/240 | -14,571 |
| LAST-FULL | 50,209 | 48,810 | 49,102 | 51,041 | 50,325 | 46,388 | 168/237 | -15,044 |
| LAST-FULL-ROT | 50,359 | 47,775 | 52,004 | 49,902 | 50,325 | 46,922 | 183/246 | -14,467 |
| LAST-FULL-LAG | 50,009 | 46,502 | 48,459 | 48,168 | 46,071 | 46,677 | 153/224 | -14,993 |

| Fenêtre | Run intérieur complet | Longueur≥2 | Ordre changé par rotation | Oracle du masque |
|---|---:|---:|---:|---:|
| 2015 | 365/365 | 179 | 78 | 70,916 |
| 2016 | 366/366 | 154 | 82 | 71,163 |
| 2017 | 365/365 | 180 | 120 | 78,238 |
| 2018 | 365/365 | 194 | 118 | 81,321 |
| 2019 | 365/365 | 167 | 97 | 73,159 |
| 2020–21 | 727/731 | 316 | 186 | 76,323 |

En 2020–21, 727/731 origines ont un run intérieur complet, 316 longueur≥2, et la rotation préserve bag et durée mais change l'ordre sur 186. LAST-FULL 46,388 contre LAST 57,362, 168R/237D, borne -15,044 pp. Il perd aussi contre LEN-BAG, ROT et LAG en point brut, sans borne positive. En 2015, FULL 50,209 % vs LAST 44,059 % (+6,150 pp, borne +0,500), mais rotation 50,359 % et COUNT 55,274 % ; la comparaison de la lettre à l'ablation n'est pas favorable. En 2019, même BA à 50,325 % pour FULL/ROT avec 67R62D contre 62R57D : même score n'implique pas mêmes décisions. Ce témoin conserve les bornes, mais le décodeur appris peut produire un nombre différent de bascules. L'oracle du masque 76,323 % récent est un diagnostic non prédictif ; le décodeur intégral peut aussi modifier les décisions hors masque. Échec de transfert, pas de signal d'ordre robuste, ni promotion. TWIN gelé descriptif seulement ; réserve intacte.
