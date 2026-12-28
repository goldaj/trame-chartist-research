# Persistance du consensus multi-actifs : âge de la composition

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/e7548f8f48cb73a7759095c21c0eb288dad88752/results/experiments/20261228_world_d1_peer_consensus_persistence/PROTOCOL.md). 64 évaluations, 4096 fixtures (1824 avec changement d'identité à compte constant au moins une fois), 356/721 TRAIN et 365/731 DEV. Ages plafonnés à4 jours, classes 1/2–3/≥4. Les marges anonymes ne gardent pas la liste des pairs ; l'indice de persistance individuelle en garde une partie. Vérification âge de même nombre de hausses ≤ âge de majorité, permutation des identités et inversion des signes.

| Actif | DEV | LAST | COUNT | BREADTH-RUN | MAJ-RUN | PEER-AGE | OWN-RUN | JOINT | LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,106 | 51,223 | 52,434 | 51,720 | 52,170 | 51,309 |
| ETH | 2019 | 56,510 | 53,396 | 53,983 | 51,847 | 51,975 | 50,367 | 52,357 | 55,148 |
| XRP | 2019 | 58,100 | 56,689 | 57,466 | 56,946 | 55,075 | 57,790 | 55,777 | 57,798 |
| LTC | 2019 | 53,709 | 53,724 | 49,962 | 53,483 | 55,833 | 52,147 | 53,476 | 50,691 |
| BTC | 2020–21 | 57,362 | 59,011 | 54,194 | 51,791 | 52,790 | 54,482 | 53,268 | 52,064 |
| ETH | 2020–21 | 55,271 | 55,506 | 57,496 | 57,579 | 56,942 | 56,874 | 56,887 | 56,652 |
| XRP | 2020–21 | 56,684 | 57,538 | 56,339 | 54,704 | 54,617 | 56,706 | 53,423 | 56,693 |
| LTC | 2020–21 | 53,245 | 51,533 | 52,280 | 54,110 | 52,372 | 53,591 | 52,203 | 51,925 |

BA en %. BTC récent BREADTH-RUN54,194 contre COUNT59,011 %, 94R/138H, −44 nettes, borne−8,312pp. Le nombre de hausses persiste alors que les identités changent seulement 14 jours sur731, âge anonyme différent de majorité144/731 et de LAG304/731. Les nouveaux états changent le contenu sans gain.

ETH BREADTH-RUN57,496 contre COUNT55,506 %, +1,990pp, 27R/11H, +16 nettes, borne+0,594pp; également +2,226pp et +21 nettes contre LAST55,271 %, borne+0,342pp. MAJ-RUN57,579 %, borne+0,276pp contre COUNT. Mais en2019 BREADTH-RUN53,983 contre LAST56,510 et COUNT53,396 (borne négative vsCOUNT), MAJ-RUN51,847. Donc gain local sur ETH sans transport temporel ou BTC; pas de promotion. 
   
Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. 16 archives Bitstamp déjà qualifiées, SHA vérifiés; étude non commerciale, aucune archive supplémentaire ni export brut. Grille UTC, pas de première réception réelle attestée, TEST exploratoire réutilisé. TWIN gelé non apparié, aucun 60 % confirmé, réserve fermée.
