# H1 : séparer le signe CUT et l’amplitude améliore les probabilités du prochain token

[Protocole](PROTOCOL.md) · [rejeu](check.py) · [métriques](metrics.json) · [scripts amont](../20261215_h1_preq_exact_earlier_replication/REPORT.md). Chaque cohorte a 17 520 h ; CUT garde sa décision native à chaque origine.

| Cohorte / grammaire | CUT + amplitude figée | CUT + amplitude actualisée | Précision directionnelle, inchangée |
|---|---:|---:|---:|
| 2018–19 / Mouvement | 43,09 % | 43,26 % | 57,27 % |
| 2018–19 / Récurrence | 43,17 % | 43,19 % | 57,27 % |
| 2020–21 / Mouvement | 35,63 % | 36,14 % | 55,31 % |
| 2020–21 / Récurrence | 35,64 % | 36,34 % | 55,31 % |

Le top-1 principal (Mouvement 2018–19) n’augmente que de **+0,17 point**, IC apparié mensuel **[−0,25 ; +0,62]**. Mais sa **log-loss baisse de 1,24627 à 1,21624**, baisse appariée **[+0,01280 ; +0,04853]**. Elle provient intégralement de l’amplitude conditionnelle, puisque la direction est tenue constante. Sur 2020–21, les top-1 des deux grammaires gagnent respectivement +0,51 et +0,69 point, petits gains exploratoires. Le témoin CUT + amplitude TRAIN (27,35 puis 25,43 %) montre que l’information dans la distribution d’amplitude compte même sans adaptation en ligne. Un recentrage de la marge CUT ne domine pas systématiquement.

Pour le prochain token : garder cette factorisation comme contrôle de référence, non comme source d’un gain de direction ; elle améliore les probabilités attribuées au résultat sans changer une seule décision CUT. Aucune mesure de latence de réception dans cet essai. Réserve 2022–2026 fermée.
