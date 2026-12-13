# J+1 · COIN-MASSE en or ne passe pas le seuil de couverture

[Protocole](PROTOCOL.md) avant calcul et contrôle UTC réussi. BTC/USDT et PAXG/USDT Binance, entrées horaires ; calendrier des origines TWIN uniquement. Les archives sont celles déjà vérifiées par [H1-1010](../20261210_s3r_exotic_hiddenmass_gold/REPORT.md). Les cibles TWIN n’ont pas été chargées et aucun modèle n'a été ajusté.

| Lot | Jours complets | Au moins une coupe : USD / ratio / ratio or retardé | Jours coupés dans les 3 bras | Coupe déplacée, présente sous les deux numéraires |
|---|---:|---:|---:|---:|
| TRAIN | 106 | 28 / 41 / 44 | **11** | 1 |
| MONITOR 2021 | 351 | 134 / 140 / 150 | **44** | 12 |

En comptant aussi apparitions et disparitions, BTC/USDT et le ratio diffèrent sur 50 journées TRAIN et 177 journées MONITOR. Ces nombres ne doivent pas être lus comme autant de vraies frontières déplacées. La règle gelée demande 40 jours TRAIN communs ; **11 ne suffisent pas**. Ne pas faire passer 106 jours complets ou 318 fragments de sept heures pour 40 jours de fermetures communes. Appliquer le test à une source or plus longue seulement si elle vérifie sa propre horloge et son propre type de prix ; ne pas recoller PAXG rétroactivement. Pas de score ni de réserve.

Rejeu en copie configurée avec les sources et archives épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python /chemin/vers/run.py`.
