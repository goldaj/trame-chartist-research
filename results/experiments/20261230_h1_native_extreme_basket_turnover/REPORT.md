# Transport natif H1 du renouvellement du panier top3

**Verdict : non promu.** [Protocole gelé avant calcul](https://github.com/goldaj/trame-chartist-research/tree/0f0b480d7e2b16c77a8161396b4540f749b0c251/results/experiments/20261230_h1_native_extreme_basket_turnover). Reprise de la [grammaire J1](../20261230_d1_extreme_basket_turnover/REPORT.md) sans réglage supplémentaire. 16 nouveaux scores +4 rejeux, parité 4/4 BA du [parent](../20261230_h1_native_tetragram_boundary_arrow/REPORT.md). Les huit bras sont des alias décisionnels du témoin ajusté LAST dans chacune des deux fenêtres, malgré des codes de renouvellement différents. Aucune conclusion sur la réserve.

| Règle | Août–sept BA % | Nov–déc BA % | Borne gain LAST août/nov (pp) | Borne gain COUNT8 août/nov (pp) | Plafond dual août/nov % |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — | — |
| COUNT8 | 55,268 | 57,022 | — | — | — |
| CHANGE | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 54,954/57,019 |
| DELTA | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,048/57,221 |
| PAIR | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,156/57,385 |
| MODE | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,037/57,019 |
| JOINT | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,330/57,829 |
| OLD-PAIR | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,156/57,385 |
| ROT-PAIR | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 55,150/57,019 |
| LAG7-PAIR | 54,954 | 57,019 | 0,000/0,000 | -0,632/-0,157 | 54,954/57,314 |

1 335/1 335 soutenues TRAIN et CAL pour chacun des huit bras et chaque fenêtre. 788/1 335 paniers changés en août–sept (stable 547, entrée seule 273, entrée/expiration 229, expiration seule et remplacement ancien 286), 804/1 335 en nov–déc (531/301/194/309). 0/2 670 divergences PAIR vs OLD-PAIR. Tous R/D 0/0. Le plafond dual JOINT monte à 55,330 % et 57,829 % au mieux ; même le plafond soutenu est loin de 60. 16/16 alias LAST 54,954/57,019 %, 0/16 bornes positives LAST ou COUNT8, 0/16 BA ≥60 %. Les différences de sélection ne suffisent pas à changer une seule décision.

## Reproductibilité

Seize SHA vérifiés, même calendrier/coupures et origine, 4 215 TRAIN, 4 416 CAL, deux TEST de 1 335 heures. 19 683 fixtures ternaires ; 13 419 renouvellements et 14 616 divergences des deux départages sur ces fixtures, neuf rotations à amplitudes uniques additionnelles. 364 préfixes recalculés exactement, 1 000 bootstrap circulaires 24 h par fenêtre. Deux reprises à un thread : 2,643 et 2,903 s, sortie locale indentée identique SHA-256 `4dc557a5a32cbf766e0e7627ca2bcf8b854823681dd0188d3b73a25137c700da` ; JSON agrégé publié en sérialisation compacte équivalente. Commande `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018S1 BTC_H1_2018Q3 BTC_H1_2018Q4 BTC_H1_2019`. Données déjà qualifiées, uniquement 2018–19 ; aucun prix ou décision individuelle publié, aucune interaction compte/bot. CUT gelé 55,308 % H1 cité descriptivement, non apparié. Réserve 2022–26 fermée. Arrêter cette famille sans retuning ; l'information causale utile, et non le nombre de nouveaux tokens, reste le critère.
