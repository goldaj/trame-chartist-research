# J+1 — le vote des plateaux ne bat pas TWIN, même à masque égal

Sur **729 jours** 2020–21 appariés, 312 votes typés et 412 témoins naïfs, dont 275 en commun et 20 oppositions. Dernière heure fin t−1h et vérifications UTC passées.

| Règle avec repli | Précision sur les 729 jours | Réparations / dommages |
|---|---:|---:|
| TWIN | **56,473 %** | référence |
| Typé, masque propre | 53,883 % | 70 / 89 |
| Naïf, masque propre | 54,594 % | 100 / 111 |
| Typé, masque commun | 54,863 % | 64 / 76 |
| Naïf, masque commun | 55,317 % | 64 / 72 |

Sur le même masque, écart typé moins naïf −0,454 point, IC95 descriptif par mois [−1,532 ; +0,427]. Ni le typé ni son témoin ne rejoint TWIN. La séparation des minutes est valable pour la syntaxe, pas un gain directionnel.

Deux plafonds utiles : toutes les erreurs sur le **masque d'activation** incluent 200 dates et donneraient 65,327 % global ; mais seuls **112** jours ont effectivement une correction proposée par l'un ou l'autre bras, soit un **oracle de menu de 60,572 %**. Cet écart est calculé après lecture des cibles ; atteindre vraiment 60 % demanderait de retenir plus de 90 % de la masse réparable du menu sans dommage, et plus encore avec des erreurs nouvelles. Le meilleur bras exécuté fait **54,063 %** avec le masque commun, contre TWIN global **54,521 %**. Aucun candidat à promouvoir.

Reproduction : `python d1_typed_neutral_vote.py` depuis la racine des sorties gelées, avec les modules de [lecture des heures](../20261214_h1_typed_neutral_common_and_native/REPORT.md), du [parseur](../20261214_gram_typed_neutral_stutter/REPORT.md) et les [empreintes 2020–21](../20261214_d1_flat_trade_state_transfer/REPORT.md). Aucun prix individuel ni réserve ouverte.
