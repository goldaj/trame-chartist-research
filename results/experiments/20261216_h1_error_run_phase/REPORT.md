# H1 — La durée d’une suite d’erreurs ne permet pas de corriger CUT

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,830 % | 53,807 % |
| Nombre d’erreurs récentes seul, avec dernière issue | 55,751 % | 53,578 % |
| Durée du run + nombre + dernière issue | 55,241 % | 53,517 % |
| Durée après rotation témoin | 55,112 % | 53,452 % |

Sur 8 760 origines par lot, la durée de série déclenche 434 corrections / 571 dégradations en 2020 et 830 / 857 en 2021. Écart au CUT : −1,59 point en 2020 (intervalle par mois [−2,41 ; −0,89]), −0,29 en 2021 ([−1,44 ; +0,96]). Les erreurs de probabilité augmentent aussi : Brier 0,246479 / 0,249353 contre 0,244244 / 0,248220 pour CUT. Le témoin sans durée fait mieux dans les deux lots. La durée est calculée sur les six dernières réponses et décrite par trois classes, pas l’ensemble de la série. Le code conserve des clés de sortie historiques (`margins` = sans durée, `agreement` = durée, `rotated_order` = témoin).

Contrôle de causalité : alternance d’étiquettes à partir d’une heure factice laisse la prévision de cette heure inchangée. Aucun accès à la réserve ni changement de CUT. Commande : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, parents [épingle](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
