# VALID : la milliseconde ne suffit pas si les horloges sont décalées

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : `python check.py BTCUSDT-trades-2021-11-08.zip`. Empreinte vérifiée, même archive et mêmes événements par minute que [GRAM](../20261213_gram_handshake_trade_clock/REPORT.md). Deux exécutions donnent les mêmes compteurs.

| Décalage constant admissible du second flux | Minutes ambiguës / 1 440 | Comptes possibles élargis vs archive | Événement susceptible de changer de minute | Tester seulement les deux extrêmes manquerait des comptes |
|---|---:|---:|---:|---:|
| 0 ms | 9 | 0 | 0 | 0 |
| ±1 ms | 17 | 8 | 3 | 1 |
| ±5 ms | 32 | 23 | 9 | 4 |
| ±20 ms | 149 | 141 | 72 | 51 |
| ±100 ms | 548 | 543 | 181 | 245 |

Un ordre inter-côtés impose un intervalle de décalage. On teste l’intersection avec l’intervalle admis plutôt que deux offsets ou six erreurs indépendantes. La fixture confirme l’encadrement par réénumération des offsets entiers, et un exemple où les extrêmes sous-estiment la diversité. Sous ±100 ms simulés, 38,06 % des minutes sont ambiguës contre 0,63 % sans écart. Cela **ne mesure pas** un désalignement réel : les deux flux ont ici la même source d’exécution. Les cas qui peuvent changer de minute sont signalés séparément ; le protocole fige leur appartenance, donc ne couvre pas un rejeu causal d’arrivée. Avant déploiement d’un token à plusieurs sources, qualifier la synchronisation, les unités et le masque, pas seulement la précision affichée. Aucun modèle, cible ou score.
