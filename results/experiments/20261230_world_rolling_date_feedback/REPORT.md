# Retour de clôture multi-actifs par date — résultat négatif

Protocole [préenregistré](PROTOCOL.md) au commit `0b27a5f03917191959d3a1d85987135310dda16c`. Données identiques au parent [support en dates distinctes](../20261230_world_unique_date_support/REPORT.md), sans nouvelle source ni accès à la réserve. Mémoire de 148 dates, mise à jour après clôture, dates de MONITOR 2019 et 2020–21 indépendamment réinitialisées. Pour le témoin SHIFT, étiquette de sept dates plus tôt dans le segment et sept premières contributions neutralisées. Aucun objectif à plusieurs tokens.

## BTC : le retour causal apporte du support, pas le gain nécessaire

| Code / univers | BA 2019 | BA 2020–21 | Support 2020–21 |
|---|---:|---:|---:|
| COUNT natif | 53,115 % | 56,182 % | 555/731 |
| COUNT pair apparié | 48,362 % | 50,670 % | 567/731 |
| COUNT trois pairs | 50,173 % | 53,967 % | 671/731 |
| BODY-POS trois pairs | 53,148 % | 55,125 % | 629/731 |
| VOL-RANK natif | 53,381 % | 57,010 % | 484/731 |
| SPAN-RANK trois pairs | 54,494 % | 54,999 % | 587/731 |

SPAN-POOL-ONLINE en 2019 répare 38 cas et en dégrade 26. Borne de gain LAST +0,758 point, mais −0,364 COUNT, −0,390 gelé et −3,582 contre SHIFT. En 2020–21, 36 réparations et 55 dégradations ; borne LAST −3,821. Le meilleur bras ONLINE récent BTC (VOL natif) reste sous LAST (57,362 %) et COUNT, avec seulement 1 réparation / 4 dégradations. Augmenter le support de COUNT de 555 à 671 ne crée pas de transfert.

## Autres actifs, témoins et décision

Sur 384 nouvelles mesures (96 vrais ONLINE, 96 gelées, 96 retardées et 96 décalées), 14 bornes positives LAST, une seule parmi ONLINE ; deux bornes positives LAST+COUNT mais **aucune ONLINE** : ETH 2019 COUNT-NATIVE-SHIFT (58,880 %, témoin) et SPAN-POOL-FROZEN (58,254 %). Aucun ONLINE ne passe simultanément LAST, COUNT, gelé, retard et SHIFT. Aucun bras atteint 60 % même ponctuellement ; maximum 59,088 % ETH 2019 COUNT-POOL-SHIFT (borne absolue 55,912 %). Maximum ONLINE XRP 2019 VOL natif 58,100 %, exactement LAST (0 changement). Pas de promotion ; ne pas retenir après coup le meilleur seuil ou l'actif favorable. Une mémoire simple de 148 dates ne valide pas l'utilité d'un retour en temps réel ; cela ne réfute pas d'autres apprentissages causaux ou de nouvelles informations.

## Reproduction et intégrité
- 16 SHA d'entrée vérifiés dans `run.py`, 96/96 BA identiques au parent, 64 fixtures date-cellule supplémentaires, 188 préfixes des codes et 4 608 préfixes de décisions ONLINE/contrôles identiques. Deux reprises indépendantes mono-CPU (26,157 et 26,771 s), SHA-256 du JSON agrégé complet `dfce2d7602f74011fe5798000200d7200bb91d74b8005cb2af34f8505a496676`.
- Exécution : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21` ; chaque dossier contient les JSON annuels vérifiés, pas de redistribution. Fichier [metrics.csv](metrics.csv) : 384 agrégats, unités fractions, fenêtre 2020 = 2020–2021. Aucun prix, vecteur individuel, poids ajusté, ordre ni PnL. La virgule flottante est déterministe dans ces deux exécutions mais un futur audit exact des égalités peut améliorer la robustesse numérique. CUT/TWIN par origine indisponibles : témoins locaux seulement, gelés descriptifs CUT 55,308 % H1 / TWIN 56,317 % J1. Réserve 2022–26 fermée.
