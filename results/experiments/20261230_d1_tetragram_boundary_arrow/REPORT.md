# J+1 · flèche binaire des tétragrammes contre le témoin de frontière

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json) · [Fixture historique](../20261214_gram_binary_arrow_boundary/REPORT.md).

**Conclusion négative.** Les tétragrammes transportent une information de représentation distincte des trigrammes de bord, sans bénéfice directionnel robuste. 12/12 BA des témoins reproduites, 48 nouveaux scores, 60 avec rejeux. 6/48 bornes positives LAST (dont BOUND3 deux fois, REV alias, retard une fois), toutes inférieures à COUNT8 ; 0/48 positives COUNT8, 0/48 ≥60 %. REV est une permutation exacte des codes, 6/6 alias d'ARROW4.

## BA sur les mêmes cibles (%)
| Fenêtre | n | LAST | COUNT8 | A4 | B4 | ARROW4 | BOUND3 | JOINT | ROT | REV | LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 44,508 | 46,102 | 47,366 | 51,351 | 46,818 | 44,888 | 47,366 | 48,995 |
| 2016 | 366 | 46,932 | 54,954 | 48,736 | 48,013 | 49,780 | 54,212 | 50,064 | 46,493 | 49,780 | 46,932 |
| 2017 | 365 | 53,403 | 49,180 | 49,184 | 50,090 | 51,748 | 52,343 | 52,008 | 48,688 | 51,748 | 51,898 |
| 2018 | 365 | 55,632 | 51,347 | 48,389 | 54,504 | 48,283 | 55,600 | 47,620 | 49,670 | 48,283 | 48,359 |
| 2019 | 365 | 48,995 | 50,239 | 51,408 | 50,657 | 50,661 | 53,136 | 51,540 | 51,527 | 50,661 | 52,670 |
| 2020–21 | 731 | 57,362 | 52,992 | 54,764 | 56,390 | 55,689 | 51,269 | 54,077 | 55,082 | 55,689 | 50,353 |

- BOUND3 récent 51,269 % versus LAST 57,362 %, 109 réparations/137 dégradations, borne −9,007 points ; classe 0 11R116D, classe 1 98R21D. Plafond libre et soutenu exactement LAST.
- ARROW4 récent 55,689 % (borne +1,098 points contre BOUND3), mais −4,301 points LAST et −0,955 COUNT8. 89R99D (cl0 31R48D, cl1 58R51D), 731/731 support dual. Plafond 57,441 %, code distinct du témoin de frontière sur 395/731 dates.
- B4 56,390 %, borne +1,465 versus BOUND3, −3,784 LAST et −0,092 COUNT8 ; meilleure BA récente parmi les candidats, mais pas de gain confirmé. A4 54,764 %, 69R93D. JOINT distingue 721 codes de BOUND3 (alphabet différent), support dual 673/731 ; 54,077 %, 58R82D, borne −6,093 LAST. Plafond libre 58,894 %, dual 58,425 %.
- Maximum libre 59,247 % JOINT 2015 (réalisé 46,818 %) ; maximum dual 59,181 % ROT 2015 (44,888 % réalisé). Aucun de ces alphabets statiques ne permet d'atteindre 60 % même en lisant les réponses à l'avance avec son code. 
- Les 4 096 mots synthétiques confirment l'identité de frontière des deux trigrammes, et 816 présentent un différentiel de tétragrammes non nul malgré les deux différences de frontière nulles. Il s'agit d'une capacité de distinction, pas d'une préférence pour un signe futur. Les règles à longueur fixe ne constituent pas une réévaluation du parseur événementiel historique.

## Reproduction
4 096 mots binaires exhaustifs (identité de frontière, comptes indépendants, inversion, complément, contre-exemple historique), 116 préfixes recalculés, 12/12 témoins exacts, deux exécutions V8 5.129 et 4.862 s, agrégats identiques FNV-1a 64 `95d17a1c91874f94`. 

`node run.js /chemin/vers/csv-BTC-tronque-lignes-1-3654.csv`

Données BTC pré-2022 seulement, [CSV épinglé](https://github.com/goldaj/trame-chartist-research/blob/17f987a290a2470940c07cc83e5f6fa05072f56a/research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv), lignes 1–3654. Aucun prix, vecteur individuel, accès réserve ou transaction. Pas de modèle promu ; ne pas retuner les fenêtres ou les seuils sur ce lot.
