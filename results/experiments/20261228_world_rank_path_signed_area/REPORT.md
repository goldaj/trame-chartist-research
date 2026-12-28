# Transport monde de l'aire rang-prix/volume J1

[Protocole avant fit](PROTOCOL.md). Seize fichiers Bitstamp contrôlés par SHA-256, 59 049 fixtures ternaires, 47 510 aires non nulles et neuf couples reproduits comme le pilote D1, 27 triplets de vote vérifiés. Premier lancement arrêté avant fit (chemin ETH mal orthographié), relance sur les mêmes fichiers épinglés. Deux sorties identiques SHA-256 `d14da770035eb087d7601f741a2fa46c8a1e908384f89865041557ec5d51853f`. 72 évaluations historiques sur les quatre actifs, même calendrier, sources 2018–2021. Aucun prix ou résultat par cas publié.

| Actif / fenêtre | LAST | COUNT | AREA | ASSOC | COUNT-AREA | COUNT-ASSOC | COUNT-PEER | RETARD | UNANIMITY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,968 | 52,267 | 51,005 | 52,548 | 52,321 | 52,933 | 48,848 | 53,348 |
| BTC 2020–21 | 57,362 | 59,011 | 53,887 | 57,362 | 55,548 | 56,571 | 58,201 | 53,364 | 58,860 |
| ETH 2019 | 56,510 | 53,396 | 55,766 | 56,510 | 53,719 | 53,513 | 52,071 | 54,649 | 53,699 |
| ETH 2020–21 | 55,271 | 55,506 | 55,491 | 55,271 | 55,740 | 55,782 | 55,575 | 53,323 | 56,583 |
| XRP 2019 | 58,100 | 56,267 | 48,069 | 53,869 | 56,440 | 57,232 | 54,729 | 55,362 | 55,913 |
| XRP 2020–21 | 56,684 | 57,538 | 56,684 | 56,684 | 55,564 | 54,803 | 57,547 | 56,844 | 57,424 |
| LTC 2019 | 53,709 | 53,086 | 50,150 | 53,709 | 52,643 | 52,500 | 52,065 | 55,616 | 54,992 |
| LTC 2020–21 | 53,245 | 51,533 | 53,245 | 48,730 | 54,254 | 51,839 | 52,862 | 52,995 | 53,072 |

BTC 2020/21 : COUNT 59,011 % reproduit le repère du monde ; COUNT-PEER 58,201 % contre COUNT-PEER-LAG 53,364 %, gain descriptif +4,838 points, borne +1,666 ; mais borne −3,066 pp et 45 réparations/45 dégradations contre COUNT. UNANIMITY 58,860 %, sous COUNT. Ni l'aire locale ni la composition ne transportent le gain 2017.

LTC 2020/21 : COUNT-AREA 54,254 % vs COUNT 51,533 %, +2,720 pp, 33 réparations/12 dégradations et borne +1,272. Comparé à COUNT-ASSOC 51,839 %, borne +0,694 ; mais contre LAST 53,245 % borne −1,007 et contre retard des pairs 52,995 %, borne −0,898. En 2019 COUNT-AREA 52,643 % vs COUNT 53,086 %. UNANIMITY 53,072 % avec borne +0,349 vs COUNT, mais sous LAST. Le signal est donc un effet relatif local, pas un transport robuste. ETH et XRP ne confirment pas ce gain contre leurs contrôles forts.

Aucun modèle promu. Ne pas traiter les actifs alignés comme observations indépendantes. Les dates ont déjà été explorées et TWIN n'est pas apparié. Ni 60 % confirmé ni réserve ouverte. Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_D1 LTC_D1`. [Métriques](metrics.json).
