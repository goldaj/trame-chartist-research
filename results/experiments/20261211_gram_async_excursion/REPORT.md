# Coupe à deux horloges : la cote suivante ferme le parcours BTC

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py). Source d'horloge : [historique GBTC borné, 2019–2021](../20261211_d1_gbtc_quote_basis/REPORT.md). Les cours GBTC ne sont pas utilisés ; ce témoin n'apprend pas la décote. Clôtures H1 Bitstamp issues du fichier épinglé par triscope. Un segment clôt à 00:00 UTC après la nouvelle date de cotation ; aucune phrase n'est émise à 23:59:59 UTC. Six dates écourtées exclues à chaque extrémité et aucune clôture en 2022.

| Intervalle de cotation | Segments | Excursion ≠ signe terminal | Excursion modifiée par témoin inversé |
|---|---:|---:|---:|
| 1 jour | 590 | 82 | 165 |
| 2 jours | 1 | 0 | 0 |
| 3 jours | 133 | 31 | 47 |
| 4 jours ou plus | 19 | 2 | 5 |
| Total | 743 | 115 (15,48 %) | 217 (29,21 %) |

L'excursion diffère du signe terminal environ **23,31 %** des trois-jours, contre **13,90 %** des un-jour. Ce n'est pas une preuve d'effet week-end : durée et calendrier sont confondus. L'ordre des deux extrêmes ne change pas dans ce témoin sur ces 743 segments : le renversement des rendements échange minimum et maximum et renverse le temps, ce qui compense deux signes lorsque les extrêmes sont uniques. Ce témoin n'identifie donc pas la valeur propre du champ ordre. Contrôle séparé requis sur cette ablation avant un pilote.

Réexécution : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python results/experiments/20261211_gram_async_excursion/check.py FICHIER_GBTC_BORNE`. Aucun label ni score ; tests unitaires directs, contrôle préfixe et même signe terminal sous témoin. Pas de nouvelle entrée au registre canonique, ni d'ordre ou de modification du bot.