# J+1 — la dispersion de TWIN est proche sur les trois relectures

Référence gelée : **54,521 %**, 1 826 décisions (843 baisses ou égalités, 983 hausses). Groupement aux dates des origines UTC, pas aux dates de l'échéance ; une origine se trouve sur la veille du premier jour d'évaluation. Les mois de bord peuvent être partiels.

| Rééchantillonnage | Blocs | Intervalle descriptif central 95 % | Quantile bas 5 % |
|---|---:|---:|---:|
| Binomial stratifié par classe | jours | 52,139–56,809 % | 52,614 % |
| Par semaine UTC | 262 | 52,348–56,755 % | 52,678 % |
| Par mois UTC | 61 | 52,365–56,583 % | 52,665 % |

Les blocs ne rendent pas forcément l'intervalle plus large ici ; la variation est faible pour cette référence sur ce corpus. Ne pas choisir la méthode a posteriori et ne pas extrapoler à un correcteur rare dont les gains peuvent se concentrer sur quelques mois. Cette comparaison ne confirme aucun candidat et ne transforme pas les années explorées en échantillon indépendant. Le protocole de confirmation reste une borne basse à 95 % sur **un lot neuf**.

Reproduction : `python d1_reference_block_uncertainty.py` depuis la racine des sorties gelées. Aucun nouveau fit, accès à la réserve ni données individuelles publiées.
