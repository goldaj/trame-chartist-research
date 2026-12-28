# Priors des trajectoires : certificat sur tous les états, pas seulement DEV

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Cohorte et résultats d'origine](../../../results/experiments/20261228_world_d1_three_day_trajectory_quotient/REPORT.md) · [Condition suffisante](../20261228_equal_mass_prior_decision_invariance/REPORT.md)

**Zéro décision différente sur les 11 776 comparaisons exactes**, pour 2 TRAIN × 4 actifs × 2 quotients. La condition suffisante couvre 11584 états ; les 192 autres (64 chacun pour DAY LTC avant 2019, DAY XRP et DAY LTC avant 2020) sont également vérifiés exactement par produits croisés. Zéro égalité au seuil dans les deux priors, zéro différence dans les cellules occupées ou inédites. Cela établit l'identité des deux fonctions de décision figées sur leur alphabet entier ; davantage de dates avec ces mêmes paramètres ne changeraient pas ce constat. Les probabilités restent potentiellement différentes.

| Cible | TRAIN avant | Déséquilibre | TRAJ sûrs / 960 | DAY sûrs / 512 | Différences (total) |
|---|---:|---:|---:|---:|---:|
| BTC | 2019 | 6 | 960 | 512 | 0 |
| ETH | 2019 | 24 | 960 | 512 | 0 |
| XRP | 2019 | 26 | 960 | 512 | 0 |
| LTC | 2019 | 48 | 960 | 448 | 0 |
| BTC | 2020 | -5 | 960 | 512 | 0 |
| ETH | 2020 | 37 | 960 | 512 | 0 |
| XRP | 2020 | 51 | 960 | 448 | 0 |
| LTC | 2020 | 53 | 960 | 448 | 0 |

La masse commune est 4, les priorités positives par cellule sont 4/k et w/1024. Les deux expressions entières strictes correspondent exactement à la comparaison des fréquences normalisées. Les deux quotients sont distincts et ne sont **pas** déclarés équivalents entre eux. Aucun résultat de performance supplémentaire, aucun nouveau fit, aucune lecture de réserve. Ce certificat ne couvre pas un autre lissage, une autre masse ou un réentraînement.

4 096 fixtures, 28 672 contrôles du quotient, 11 776 comparaisons de décision. Deux sorties identiques (cmp). Les 16 empreintes SHA-256 sont vérifiées ; sources Bitstamp natives avant 2022 déjà disponibles, aucune acquisition ni publication des données. Reproduire : arguments des six répertoires du lot de trajectoires, `OPENBLAS_NUM_THREADS=1 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`. Seuls comptes agrégés et absence de bascules publiés.
