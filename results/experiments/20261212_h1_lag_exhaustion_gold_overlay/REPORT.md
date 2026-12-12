# H+1 : la lettre du retard éliminé ne fait pas mieux que CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Lecteur d’archives](packet_input.py) · [Mesures](METRICS.json). **2 869 origines TRAIN** (2020) ; **8 759 origines MONITOR** (2021), dont **8 725** à support commun. Le témoin PAXG retardé peut utiliser fin décembre 2020, contrairement au précontrôle borné à 2021. Une heure de marge, pas d’abstention.

| Bras sur 8 759 origines | Précision équilibrée | Corrections / nouvelles erreurs | Brier |
|---|---:|---:|---:|
| CUT | **53,813 %** | — | 0,248218 |
| Retards fixes, lettre + âge | 53,794 % | 51 / 53 | 0,248176 |
| Mêmes frontières, âge seul | 53,780 % | 50 / 53 | **0,248168** |
| PAXG retardé de 24 h | 53,734 % | 43 / 50 | 0,248209 |
| Rôles inversés | 53,718 % | 39 / 47 | 0,248218 |

L’ajout de lettre vaut **+0,014 point** contre les mêmes frontières sans lettre (IC hebdomadaire 95 % **−0,157 à +0,179**), mais **−0,019 point** contre CUT (IC **−0,251 à +0,208**). Aucun gain de direction ; pas de promotion. Le Brier légèrement meilleur apparaît déjà chez le témoin d’âge, pas seulement avec la lettre. Les repères H+1 toutes années ne changent pas.

Rejeu : ajouter le [parseur](../20261212_gram_lag_exhaustion_boundary/check.py) comme `parent.py`, puis `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python chemin/check.py ARCHIVE_CUT_LOCALE DOSSIER_PAXG`. Empreintes du repère, source BTC et archives PAXG dans les agrégats. Contrôles de préfixe, étiquettes et repli passés ; BTC/USD Bitstamp, PAXG/USDT Binance, ni or physique ni perpétuel. Données [Binance Vision](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), dérivés agrégés de recherche non commerciale, CC BY-NC-SA 4.0. Aucun prix, cas ou réserve publié.
