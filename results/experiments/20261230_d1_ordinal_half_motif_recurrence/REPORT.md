# Récurrence des motifs ordinaux de deux demi-fenêtres J+1

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json) · [Parent pour les témoins](../20261230_d1_ordinal_triplet_chirality/REPORT.md).

**Conclusion négative.** Les relations ordinales de deux demi-fenêtres consécutives ne donnent pas un alphabet suffisamment discriminant ni une orientation transférable. 12/12 BA des témoins reproduites, 48 nouveaux scores, 60 au total. 6/48 alias de LAST (TIE sur six fenêtres), 4/48 bornes positives LAST uniquement en 2015 où COUNT8 est meilleur, 2/48 positives COUNT8 uniquement des alias de LAST, 0/48 simultanément, 0/48 ≥60 %. REV est invariant par renversement simultané des demi-fenêtres, 6/6 alias d'AGREE, pas un témoin indépendant.

## BA sur les mêmes cibles (%)

| Période | n | LAST | COUNT8 | AGREE | TIE | TERMINAL | SIGNAGREE | JOINT | ROT | REV | LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 55,274 | 46,585 | 44,059 | 46,799 | 50,720 | 45,754 | 48,197 | 46,585 | 50,508 |
| 2016 | 366 | 46,932 | 54,954 | 49,112 | 46,932 | 46,639 | 46,447 | 49,469 | 44,551 | 49,112 | 44,267 |
| 2017 | 365 | 53,403 | 49,180 | 50,058 | 53,403 | 52,223 | 51,681 | 51,484 | 48,610 | 50,058 | 49,703 |
| 2018 | 365 | 55,632 | 51,347 | 48,151 | 55,632 | 49,686 | 51,267 | 47,198 | 51,671 | 48,151 | 49,428 |
| 2019 | 365 | 48,995 | 50,239 | 47,818 | 48,995 | 45,061 | 47,295 | 43,147 | 51,925 | 47,818 | 49,343 |
| 2020–21 | 731 | 57,362 | 52,992 | 51,377 | 57,362 | 53,529 | 55,067 | 48,176 | 50,561 | 51,377 | 48,522 |

## Analyse des erreurs et de la capacité

- AGREE 2020–21 : 51,377 % contre 57,362 % LAST et 52,992 % COUNT8, 144 réparations /169 dégradations ; classe 0 23R/139D, classe 1 121R/30D. Borne −9,712 points LAST. 731/731 jours en support dual, 0 cellule inédite ; le plafond rétrospectif libre et soutenu est exactement LAST. L'échec est directionnel et de capacité, pas une absence de données.
- Le rang terminal relatif (TERMINAL) obtient 53,529 % ; 78R105D et borne −6,938 points LAST. SIGNAGREE fait 55,067 %, avec 118R131D et borne −5,733 LAST. Il bat AGREE (borne +0,971) et ROT (+0,390) mais pas les références simples. 
- JOINT distingue 688 codes d'AGREE sur 731 (alphabet plus grand), support dual 610/731, 48,176 %, 188R258D, borne −13,696 LAST et −8,637 COUNT8. Plafond libre 58,900 % et dual 57,941 % ; l'appariement plus riche des formes n'augmente pas assez la capacité exploitable. 
- Max libre du lot 58,931 % JOINT 2019, réalisé seulement 43,147 % ; max dual 58,505 % ROT 2015, réalisé 48,197 % sous COUNT8 55,274 %. Aucun oracle de ces alphabets statiques ne permet d'atteindre 60 %. Les 4 gains relatifs contre LAST en 2015 restent sous COUNT8 (incluent rotation et retard). TIE reproduit LAST dans toutes les périodes, sans nouveau signal.
- Le dernier signe reste commun aux comparaisons ; la quantification affine séparée des demi-fenêtres rend AGREE invariant à leurs amplitudes relatives sans rendre sa relation au label stable. Ne pas retuner les seuils tiers ou la taille des moitiés sur ces mêmes données.

## Contrôles de reproduction

6 561 mots ternaires exhaustifs et contrôles indépendants des produits de différences, égalités, invariance affine croissante et renversement. 116 préfixes recalculés, 12/12 BA témoins parent. Deux exécutions V8, 5,536 s et 5,685 s, sorties identiques (FNV-1a 64 JSON compact `22c13215168aabe4`). Les agrégats distinguent support TRAIN et support dual (TRAIN/CAL), les plafonds sont rétrospectifs et non des prévisions. 

```sh
node run.js /chemin/vers/csv-BTC-tronque-lignes-1-3654.csv
```

[CSV épinglé](https://github.com/goldaj/trame-chartist-research/blob/17f987a290a2470940c07cc83e5f6fa05072f56a/research/data/reference/btcusd-bitstamp-d1-2012-2026H1.csv), seulement lignes 1–3654 (FNV 8bc16902c74ab2e0) : aucune lecture du reste, pas de réserve 2022–26. Pas de vecteur CUT/TWIN par origine apparié, comparaison aux témoins locaux. Aucun prix, poids ou résultat individuel publié, pas d'ordre ni PnL. 
