# GRAM · Un écart calculé avec une valeur ancienne n’a pas toujours un signe connu

| Traitement de la source lente, 1 911 chemins fictifs | Signes émis | Erreurs parmi eux |
|---|---:|---:|
| Reporter le dernier point tel quel | 1 911 | 422, dont 70 de signe opposé |
| Conserver l’âge et certifier par borne de mouvement | 594 (31,08 %) | 0 |
| Admettre une observation intermédiaire déjà reçue | 924 (48,35 %) | 0 |

La dernière ligne récupère **330 signes** sans invalider les 594 déjà certifiés. À trois ticks d’ancienneté, elle passe de 324 à 558 certificats sur 1 323 situations ; à un tick, il n’y a pas d’observation intermédiaire autorisée et le compteur reste à 90 sur 147. Le neutre fait partie de l’alphabet et n’est pas assimilé à « inconnu ».

Exemple : source rapide à +1 et dernière valeur lente à 0, âgée de deux ticks. Reporter la lente donne un écart positif ; permettre deux variations unitaires donne un intervalle [−1,+3], donc pas de signe certain. Si une première variation à −1 est connue avant l’origine, l’intervalle se réduit à [+1,+3] et le signe devient certifiable.

Cette preuve est conditionnelle à une **vraie borne** sur les variations cachées. Des quantiles de marché ne sont pas de telles bornes ; au mieux ils donnent une règle probabiliste à évaluer, pas des certificats. Pour le token monde, garder observation, âge et masque de disponibilité distincts, et ne pas traiter le report de valeur comme un état synchronisé. Aucun backtest ni accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
