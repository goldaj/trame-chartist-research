# H+1 au T4 2018 : la fenêtre courte et récente gagne en point
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Même témoin par quantiles, **2 194 heures communes du T4** et labels locaux exacts. Entrées préparées sans sortir du trimestre ni consommer une bougie future.

| TRAIN | Exemples | Balanced accuracy |
|---|---:|---:|
| T1 | 2 100 | 53,33 % |
| T2 | 2 100 | 54,19 % |
| T3 | 2 100 | 55,45 % |
| T1 + T2 | 4 200 | 54,13 % |
| T2 + T3 | 4 200 | 54,83 % |
| T1 + T2 + T3 | 6 300 | 54,13 % |

À taille de **4 200**, remplacer T1 par T3 (plus récent) remonte le point de **54,13 % à 54,83 %**. Ajouter T1 à T2+T3, jusqu'à 6 300 exemples, le ramène à **54,13 %** : 88 corrections pour 106 dégradations, borne appariée négative de **−1,55 point**. L'entraînement avec T3 seul (2 100) obtient le meilleur point descriptif (**55,45 %**), sans le présenter comme modèle choisi ou comparaison confirmatoire. La fenêtre la plus longue ne bat aucun des deux témoins selon le seuil prévu.

Le [T3](../20261219_h1_q3_training_duration/REPORT.md) avait donné un petit avantage descriptif à l'entraînement combiné, sans confirmation. Le résultat suivant inverse ce récit : plus de données ne suffit pas ; leur époque et leur composition comptent. Aucun score CUT causal revendiqué en 2018 et aucun accès à la réserve 2022–26.

Rejeu en un fil BLAS/OMP/MKL : `python run.py S1 T3 T4 BANQUE_H1_GELÉE.npz` ; deux sorties identiques. Ne pas choisir les fenêtres après avoir vu ce tableau.
