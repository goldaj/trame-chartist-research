# Rang d'amplitude selon le signe : les groupes changent, le signal ne se confirme pas

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

Le rang courant est calculé dans les 32 amplitudes antérieures, puis dans les seules lettres de même signe (SAME) ou opposées (OPP). La rotation des signes conserve les groupes en taille, déplace l'appartenance et laisse les amplitudes intactes. Le COUNT seul témoigne de la taille du groupe. Amorçage commun t34 ; le score LAST 2016 reflète ce support TRAIN précis, et ne doit pas être comparé à des variantes ayant une autre amorce.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne basse vs LAST récent (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 46,597 | 44,368 | 51,005 | 57,362 | 0,000 |
| ALL | 43,474 | 44,744 | 46,243 | 47,346 | 51,554 | 51,500 | -9,319 |
| SAME | 47,881 | 44,991 | 49,916 | 47,884 | 47,981 | 51,497 | -8,636 |
| OPP | 44,804 | 47,995 | 51,052 | 50,604 | 51,274 | 50,185 | -11,671 |
| JOINT | 46,485 | 45,339 | 48,471 | 47,342 | 54,443 | 54,555 | -6,189 |
| ROT-SAME | 45,087 | 45,430 | 45,169 | 50,688 | 52,050 | 53,302 | -7,725 |
| ROT-OPP | 45,087 | 47,995 | 45,510 | 47,810 | 50,460 | 52,453 | -8,291 |
| LAG-SAME | 44,059 | 49,295 | 47,872 | 46,809 | 49,593 | 54,724 | -4,516 |
| COUNT | 50,583 | 53,471 | 50,441 | 50,000 | 52,885 | 57,573 | -0,980 |
| CONTRAST | 45,055 | 46,538 | 50,560 | 50,727 | 53,182 | 55,710 | -4,437 |

Sur 731 origines 2020/21, SAME diffère de ALL sur 95, du contrôle ROT-SAME sur 129 ; OPP diffère de sa rotation sur 139, et LAG-SAME sur 484 entrées. Aucun groupe inconnu sur DEV. JOINT 54,555 % contre ALL 51,500 % (borne descriptive +0,094 pp), mais LAST 57,362 %, 28 bonnes réponses nettes perdues, borne −6,189 pp. Le témoin COUNT atteint 57,573 %, +5 bonnes nettes et +0,211 pp, borne −0,980 pp : **le rang conditionnel ne devance pas le simple effectif du groupe**. CONTRAST 2018 50,727 % contre 44,368 %, borne +2,797 pp, mais 55,710 % récent, −11 bonnes nettes. ROT-SAME rivalise en 2018. Aucun transport ou gain durable. Les résultats restent exploratoires sur historique réutilisé.

4 096 fixtures, partition exacte des comptes et effectifs, stabilité sous transformations strictement croissantes des amplitudes. 60 évaluations, deux sorties identiques, référence Bitstamp D1 2012–21 strictement bornée. Aucun prix ou vecteur individuel publié, réserve fermée, pas de retuning ni promotion. TWIN non apparié.
