# Couverture miroir à J+1 : attendre un motif est presque aussi fréquent après permutation

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). 1 826 jours Bitstamp 2017–21, **108 histogrammes** de 24 signes. Le compteur exact des mots sans motif miroir rejoint l'énumération exhaustive des mots à longueur 4 et 8. Pour chaque vrai jour, le témoin conserve les nombres de −/0/+ et ne change que leur ordre, uniformément ; aucun modèle prédictif ajusté.

| Année | Jours sans token (observé) | Attente après permutation |
|---|---:|---:|
| 2017 | 9 | 7,59 |
| 2018 | 9 | 13,90 |
| 2019 | 14 | 14,43 |
| 2020 | 16 | 14,43 |
| 2021 | 6 | 4,37 |
| Total | **54 (2,96 %)** | **54,72 (3,00 %)** |

Écart de fréquence « sans fermeture » **−0,039 point**, IC 95 % apparié par mois **[−0,949 ; +0,869]**. La forte couverture ne démontre donc pas une organisation temporelle intéressante : une permutation au même histogramme ferme au moins une fois aussi souvent dans ce lot. Ce résultat ne dit rien sur l'heure ni le nombre exact de fermetures, sur des états dépendants des marchés ou sur la capacité prédictive d'une autre famille de motifs. Il renforce l'usage de témoins structurels avant de réinvestir dans le même parseur.

Rejeu avec `twin_input.py` de la [reconstruction TWIN](../20261212_valid_twin_reference_replay/REPORT.md), depuis la racine des entrées gelées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py`. Aucun label directionnel passé au parseur, aucune réserve ni sortie par date.