# H1 — L’âge des signes non annulés n’améliore pas la prévision

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Solde seul sans âge | 56,398 % | **53,958 %** |
| Annuler le signe le plus récent (LIFO) | 56,328 % | 53,861 % |
| Annuler le plus ancien (FIFO) | 56,390 % | 53,925 % |

La règle d’annulation change l’âge du solde sur **2 746 puis 2 623 heures**, sans changer le nombre ni le sens des signes qui survivent. Pour LIFO, **425 réparations/471 dégradations**, puis **803/800**. L’écart contre CUT ne dépasse pas +0,054 point sur le meilleur lot, et 2021 est sous le token sans âge. Le Brier LIFO varie de 0,245526 à 0,248190, contre 0,244244 et 0,248220 pour CUT ; le petit avantage ponctuel 2021 a un intervalle [−0,00055 ; +0,00067].

Même information brute, mais vocabulaire réalisé différent : 26 types LIFO, 16 FIFO, 10 sans âge. Le résultat ne permet pas de dissocier l’effet de l’âge de la moindre densité de données par type. La fixture et le contrôle exact du solde à chaque fenêtre passent ; 26 279 origines initiales, 8 760 par lot, apprentissage après clôture, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
