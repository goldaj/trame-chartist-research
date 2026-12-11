# L’échec J+1 ne vient pas uniquement des intervalles longs

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote gelé](../20261211_d1_async_excursion_pilot/REPORT.md). Aucun changement de candidat ni de réglage, sur les mêmes 249 jours 2021.

| Intervalle de cotation | Jours | Réparées / ajoutées | Contribution au delta total |
|---|---:|---:|---:|
| 1–2 jours | 198 | 16 / 28 | −5,61 pp |
| ≥3 jours | 51 | 8 / 14 | −2,02 pp |

Les contributions utilisent le poids global d'une bonne classification dans chaque classe, et leur somme redonne −7,634 pp. Une hypothétique annulation parfaite des corrections sur les longues clôtures laisserait donc encore −5,61 points ; ce tableau n'est pas une validation d’un nouveau filtre. Les horizons restent sous leur objectif, aucune réserve ouverte.

Rejeu : `PYTHONPATH=. python results/experiments/20261211_valid_d1_async_subsets/check.py results/experiments/20261211_d1_async_excursion_pilot/check.py results/experiments/20261211_gram_async_excursion/check.py FICHIER_GBTC_BORNE`.