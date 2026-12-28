# Mémoire du parcours non commutatif à frontières fixes · J+1

[Protocole avant résultats](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 54 évaluations, 6 561 mots synthétiques, 52 488 préfixes; 12/12 scores LAST et CONTENT reproduits de la précédente expérience, 597 mots dont 343 avant cap. Deux replays identiques en 24 s au total.

Le parcours n'est pas réductible au simple histogramme : 77 groupes longueur/comptes de signes (dont préfixes) ont plusieurs OCC; même restriction aux 6 922 émissions synthétiques (avec répétitions dues aux préfixes), 31 groupes ambigus et 8 paires OCC/DEPTH distinctes. Exemple de deux mots de longueur 8 fermés au cap, (+-------) et (-+------), mêmes comptes et parités, respectivement 3 et 4 états visités (initial inclus). Le contenu de trajectoire est donc réellement différent à frontière et histogramme fixés.

| DEV | LAST | AGE | CONTENT | OCC | DEPTH | RETURN | SWITCH | PARITY | OCC-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 47,247 | 50,723 | 49,026 | 46,219 | 45,156 | 47,698 | 47,247 | 46,534 |
| 2016 | 53,068 | 49,560 | 49,991 | 48,938 | 49,258 | 47,775 | 52,262 | 48,800 | 49,689 |
| 2017 | 46,597 | 49,130 | 49,902 | 48,656 | 49,060 | 48,658 | 46,553 | 49,285 | 46,875 |
| 2018 | 44,368 | 55,699 | 53,065 | 52,843 | 52,931 | 50,417 | 45,929 | 55,193 | 51,072 |
| 2019 | 51,005 | 48,947 | 47,964 | 52,305 | 49,279 | 50,440 | 51,373 | 50,607 | 52,237 |
| 2020–21 | 57,362 | 55,260 | 49,603 | 53,234 | 54,613 | 55,508 | 54,778 | 56,222 | 51,126 |

**Conclusion : le contenu de chemin ne franchit pas le témoin LAST.** Sur 2020/21, OCC 53,234 %, DEPTH 54,613 %, RETURN 55,508 %, PARITY 56,222 %, LAST 57,362 %. Les bornes contre l'ancien CONTENT sont positives pour OCC (+0,542 pp), DEPTH (+0,752 pp), RETURN (+2,309 pp), SWITCH (+2,264 pp), PARITY (+2,618 pp) : amélioration d'un témoin faible, pas de signal contre le repère local. PARITY contre LAST : 65 réparations/69 nouvelles erreurs, borne −3,275 pp ; vs AGE borne −0,918 pp. OCC 2019 dépasse AGE (borne +0,196 pp) mais non LAST, et reste défavorable en 2020/21. OCC et OCC-LAG diffèrent sur 96/731 codes, sans borne positive contre LAST. Pas de preuve qu'une mémoire topologique du trajet améliore la prévision sur l'ensemble des périodes. L'âge seul dépasse le contenu S3 de départ en récent. Aucune promotion, pas de nouvelle sélection. 

Rejouer `node run.js <CSV borné, épinglé par le protocole>`. Agrégats uniquement. Réserve 2022–26 fermée.
