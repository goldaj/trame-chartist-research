# GRAM — Un oracle lexical peut dépasser 60 % sans signal

Essai strictement synthétique, 32 répétitions. Chaque ligne compare les mêmes 4 096 origines MONITOR. Protocole gelé : `3dc95285f3ffd30b9de702c7b4ae0ab61d3575bd`.

| Données | Mots | Mots observés en TRAIN | Oracle MONITOR | Table causale | Avec repli |
|---|---:|---:|---:|---:|---:|
| iid | 4 | 100.00 % | 51.09 % | 50.48 % | 50.48 % |
| iid | 64 | 100.00 % | 55.08 % | 49.79 % | 49.79 % |
| iid | 1024 | 98.14 % | 69.32 % | 49.97 % | 50.44 % |
| iid | 4096 | 63.23 % | 83.81 % | 49.93 % | 50.48 % |
| signal | 4 | 100.00 % | 70.04 % | 70.04 % | 70.04 % |
| signal | 64 | 100.00 % | 70.04 % | 70.04 % | 70.04 % |
| signal | 1024 | 98.14 % | 75.21 % | 61.49 % | 69.83 % |
| signal | 4096 | 63.23 % | 86.52 % | 55.25 % | 70.04 % |

**Résultat.** Sous labels indépendants, 4 096 mots font monter l'oracle à 83,81 % et gardent la prévision causale à 49,93 %. Le franchissement de 60 % par l'oracle ne prouve donc pas même l'existence d'un signal. Avec du signal porté par l'alphabet parent, le repli causal retrouve 70,04 % ; la table fine seule perd près de 15 points. La monotonicité de l'oracle sous raffinement et l'absence d'effet de l'altération des labels futurs sur la table TRAIN sont vérifiées dans chaque répétition.

**Application à l'audit.** Distinguer une borne par union de réparations (capacité brute de la famille) d'un arbitre rétrospectif par mot (complexité d'estimation). Pour un vocabulaire extensible, rapporter fréquence des enfants, part des mots vus en TRAIN, performance du parent et oracle avec étiquettes permutées par blocs. Le témoin IID donne une démonstration de principe, pas une calibration des scores BTC ni une justification du seuil de huit observations en pratique.

Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py` (Python + NumPy).
