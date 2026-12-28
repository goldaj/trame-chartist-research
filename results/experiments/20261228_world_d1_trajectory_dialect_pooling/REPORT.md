# Dialecte des trajectoires : le partage augmente la couverture, pas la fiabilité BTC

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

Les deux quotients anonymes restent inchangés. NATIVE, PEERALL, PEERMASS, POOLMASS et ROTMATCH distinguent identité, masse et diversité des observations. Une moyenne des comptes entre actifs garde l'effectif total du NATIVE mais augmente les types de cas vus ; les actifs partagent des dates et ne constituent pas des observations indépendantes. Les 16 scores de direction NATIVE (deux grammaires × quatre actifs × deux fenêtres) et les témoins reproduisent ceux du lot antérieur.

| Bras | BTC 2019 | BTC 2020/21 | ETH 2020/21 | XRP 2020/21 | LTC 2020/21 |
|---|---:|---:|---:|---:|---:|
| LAST | 51,005 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 59,011 | 55,506 | 57,029 | 51,533 |
| TRAJ-NATIVE | 56,626 | 53,293 | 52,496 | 54,044 | 52,026 |
| TRAJ-PEERALL | 54,415 | 52,937 | 54,332 | 54,566 | 51,535 |
| TRAJ-PEERMASS | 54,415 | 52,937 | 54,332 | 54,566 | 51,535 |
| TRAJ-POOLMASS | 55,961 | 51,785 | 54,028 | 55,087 | 52,746 |
| TRAJ-ROTMATCH | 50,526 | 55,287 | 56,820 | 50,434 | 51,069 |
| DAY-NATIVE | 56,377 | 53,195 | 53,325 | 53,976 | 52,004 |
| DAY-PEERALL | 54,215 | 53,486 | 54,028 | 53,949 | 51,544 |
| DAY-PEERMASS | 54,215 | 53,486 | 54,028 | 53,949 | 51,544 |
| DAY-POOLMASS | 55,212 | 52,533 | 54,304 | 54,455 | 53,563 |
| DAY-ROTMATCH | 50,559 | 54,555 | 56,239 | 49,962 | 51,337 |

**BTC TRAJ : support TRAIN 227 → 405 cellules avec POOLMASS, cas DEV inconnus 129 → 74 (−42,6 %), mais BA 53,293 → 51,785 %.** DAY : 212 → 337 états, inconnus 104 → 46, BA 53,195 → 52,533 %. PEERALL et PEERMASS obtiennent les mêmes scores agrégés dans les 16 comparaisons de quotient/actif/fenêtre ; cela ne suffit pas à certifier identité des vecteurs. ROTMATCH TRAJ 55,287 % perd 15 bonnes réponses contre COUNT 59,011 %, borne −7,612 pp. ETH ROTMATCH TRAJ 56,820 % contre NATIVE 52,496 %, borne +1,666 pp, mais face à COUNT 55,506 % : +13 réponses nettes, borne −1,533 pp, et face à LAST borne négative. En 2019 54,912 % reste inférieur à LAST 56,510 %. Aucun transport confirmé. 

4 096 fixtures, 28 672 contrôles du quotient, 96 évaluations, deux sorties identiques, 16 empreintes validées. Tous les ajustements n'utilisent que les labels disponibles avant la fenêtre, cibles communes et données pré-2022. Ni données brutes ni vecteurs de prédiction publiés, réserve fermée. Pas de retuning, promotion ou comparaison appariée à TWIN.
