# Aire orientée entre actif et marché de pairs · WORLD J+1

[Protocole gelé avant exécution](PROTOCOL.md) · [Code](run.py) · [Agrégats complets](aggregates.json) · Parent [rangs relatifs](../20261230_world_pairwise_rank_persistence/REPORT.md).

**Conclusion exploratoire négative :** différencier le sens du chemin relatif des actifs n'améliore pas une décision causale suffisamment pour franchir le plafond. 24/24 BA des témoins parents rejouées, 64 nouvelles évaluations, 88 scores au total ; 0/64 borne positive face à LAST, 5/64 face à COUNT (dont deux alias de LAST), 0/64 positives face aux deux, aucun score à 60 %. 26/64 reproduisent exactement les décisions de LAST. REV est une permutation algébrique des catégories AREA et reproduit exactement les décisions de AREA dans 8/8 fenêtres ; ne pas le compter comme témoin statistiquement indépendant.

## BA sur les mêmes cibles (%)
| Actif | Période | n | LAST | COUNT | RES-Q | AREA | LOCAL | SIGN | HALF | JOINT | REV | ROT | LAG7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51,005 | 51,651 | 51,005 | 47,913 | 53,931 | 46,945 | 48,263 | 51,005 | 47,913 | 47,530 | 51,005 |
| BTC | 2020–21 | 731 | 57,362 | 57,365 | 57,362 | 56,124 | 51,298 | 54,390 | 55,998 | 57,362 | 56,124 | 55,741 | 57,362 |
| ETH | 2019 | 365 | 56,510 | 52,652 | 53,818 | 56,588 | 53,161 | 55,019 | 56,639 | 53,994 | 56,588 | 56,510 | 56,510 |
| ETH | 2020–21 | 731 | 55,271 | 57,356 | 52,546 | 54,442 | 53,680 | 51,005 | 54,343 | 53,583 | 54,442 | 55,271 | 55,271 |
| XRP | 2019 | 365 | 58,100 | 56,267 | 50,558 | 52,624 | 58,100 | 58,100 | 58,100 | 52,391 | 52,624 | 58,100 | 58,100 |
| XRP | 2020–21 | 731 | 56,684 | 55,998 | 49,312 | 50,745 | 56,684 | 56,684 | 56,684 | 50,502 | 50,745 | 56,684 | 56,684 |
| LTC | 2019 | 365 | 53,709 | 54,557 | 53,498 | 53,709 | 50,953 | 52,057 | 54,204 | 53,709 | 53,709 | 49,212 | 53,709 |
| LTC | 2020–21 | 731 | 53,245 | 51,372 | 52,735 | 53,245 | 51,061 | 51,879 | 52,076 | 53,245 | 53,245 | 53,723 | 53,245 |

## Mécanisme de l'échec

- BTC 2019, LOCAL 53,931 % contre LAST 51,005 % et COUNT 51,651 % : 38 réparations, 27 dégradations ; les bornes différentielles restent négatives (−2,046 et −2,742 points). En 2020–21, LOCAL 51,298 % contre LAST 57,362 %, 127 réparations et 170 dégradations, borne −10,745. Les deux classes sont dégradées (58R/85D et 69R/85D). 
- BTC récent, AREA 56,124 % : 614/731 origines de support appris, 11 réparations de classe 0 contre 23 dégradations de classe 1, borne −2,245 LAST. SIGN perd davantage. JOINT modifie 729 codes par rapport à AREA (alphabets de tailles différentes), 580/731 origines en support, mais **aucune décision distincte de LAST** ; plafond rétrospectif soutenu 57,744 %. Le témoin LAG7 est aussi un alias exact.
- ETH 2019, AREA 56,588 % et HALF 56,639 % : les bornes positives face à COUNT ne passent pas LAST. Sur 2020–21, ces gains ne persistent pas. XRP 2019, LOCAL 58,100 % est un alias de LAST ; plafond soutenu 58,499 %, maximum du lot.
- LTC 2019, HALF présente un plafond libre de 60,548 % mais seulement 141/365 origines en support TRAIN et plafond soutenu 55,601 %. Réalisé 54,204 %, borne −2,898 LAST. C'est l'écart de capacité exploitable qui importe : ni le code plus fin ni son oracle libre ne justifient un nouveau seuil choisi après coup.

## Contrôles et reproductibilité

Les 16 empreintes des fichiers bruts ont été vérifiées par le code ; 6 561 configurations ternaires de 4 jours sur chaque série, antisymétrie, renversement, facteur positif et absence, 188 préfixes recalculés. TRAIN 148 dates. Deux exécutions mono-CPU, 3,021 s puis 2,981 s ; sorties identiques (cmp, SHA-256 `c255b280d3c5ac3d9dafd78dfc81e54c99722c49953f7fda2f8240d91d6e2258`). Python 3.12.16, NumPy 2.3.5. Les agrégats contiennent les hashes, tailles, BA, différences, R/D par classe, support et plafonds, sans prix ni prédictions par origine.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21
```

Arguments = répertoires qualifiés des fichiers annuels Bitstamp USD déjà disponibles, vérifiés par SHA. Pas de nouvel accès externe, aucune redistribution. Analyse DEV, aucun ajustement sur évaluations, aucun ordre, aucun PnL. CUT/TWIN appariés par origine indisponibles pour ces fenêtres : comparaison aux témoins locaux seulement. Ne pas retuner cette famille sur ces mêmes périodes. Réserve 2022–26 fermée.
