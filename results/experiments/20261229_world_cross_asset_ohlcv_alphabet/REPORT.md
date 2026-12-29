# Monde J+1 · Un oracle à 100 %… que le hasard reproduit

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 48 évaluations prédictives, 32 oracles prévus, 800 diagnostics de permutations ajoutés après constat du plafond parfait (non confirmatoires), deux rejeux finaux identiques, 16 SHA, 9 fixtures et 184 préfixes (frais et retardé). TRAIN jan–juin 2018, reste 2018 inutilisé ; 2019 et 2020–21 même cible et support, 365 puis 731 jours pour chaque actif. Les donneurs sont cette fois des observations d'actifs distincts, pas simplement des coefficients transférés.

| Actif / fenêtre | LAST | COUNT | OWN | PEERS | JOINT | LAG | Oracle OWN+COUNT | Oracle union | Corrections inédites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 45,337 | 52,418 | 52,152 | 52,682 | 49,809 | 96,111 | 100,000 | 14/179 |
| BTC 2020–2021 | 57,362 | 52,943 | 52,710 | 55,199 | 52,864 | 51,632 | 97,543 | 100,000 | 18/315 |
| ETH 2019 | 56,510 | 51,904 | 52,013 | 50,006 | 52,621 | 44,724 | 92,152 | 98,942 | 25/159 |
| ETH 2020–2021 | 55,271 | 51,169 | 54,912 | 54,496 | 55,035 | 51,817 | 93,105 | 99,116 | 43/331 |
| XRP 2019 | 58,100 | 53,899 | 55,090 | 53,054 | 58,454 | 49,351 | 95,784 | 100,000 | 16/154 |
| XRP 2020–2021 | 56,684 | 51,982 | 51,284 | 54,581 | 54,956 | 47,716 | 96,919 | 100,000 | 22/318 |
| LTC 2019 | 53,709 | 54,032 | 54,572 | 56,532 | 56,787 | 52,583 | 96,389 | 100,000 | 13/169 |
| LTC 2020–2021 | 53,245 | 55,104 | 51,923 | 50,993 | 52,291 | 52,385 | 94,948 | 100,000 | 39/343 |

**BTC** 2020–21 PEERS55,199 % vs LAST57,362 %, 123R141D, borne −6,062 pp. JOINT52,864 %, retard51,632 %. Les 18 erreurs inédites au-delà OWN+COUNT complètent un oracle à 100 %, pas le prédicteur. Sur 2019 et 2020–21 BTC, XRP et LTC, union oracle exactement 100 % ; pour ETH 98,942/99,116 %. Aucun modèle réel n'atteint 60 %, aucun gain transporté contre LAST. 

## Contrôle postérieur explicitement étiqueté

Lorsque l'oracle complet a atteint 100 %, nous avons vérifié que les 22 vecteurs (LAST, COUNT et 20 experts OHLCV) sont tous distincts dans chaque fenêtre, aucun constant et aucune paire exactement complémentaire. Cela ne suffit **pas** à prouver la compétence du pool. Nous avons ensuite, sans modifier un seul fit ni prédicteur, permuté indépendamment les 21 vecteurs autres que LAST dans chaque TEST, 100 fois avec graine fixe par actif/fenêtre. Chaque permutation conserve la distribution marginale des décisions, détruit leur alignement temporel ; ce témoin n'est pas une stratégie causalement exécutable. L'oracle peut choisir une voix en connaissant la réponse. Résultat : **799/800 oracles permutés à 100 %** (seul LTC récent descend à 99,870 % une fois). Pour BTC, 200/200 parfaits aussi. La couverture 100 % est donc saturée par la multiplicité des experts et **ne prouve pas l'existence d'un signal exploitable**. Ne plus privilégier un pool uniquement au plafond libre : prochain critère utile, gain de couverture contre témoin même cardinalité et dépendance/masque, puis sélection hors échantillon. Diagnostic après score, pas un test préenregistré supplémentaire. 

Réserve fermée. Rejouer `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`; aucune donnée par origine ni poids publié.
