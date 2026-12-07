# D1-314 BLOCKDAY — le témoin de même durée fait mieux que les blocs

[Protocole](../../../research/s3r_d1/PROTOCOL_314_BLOCKDAY.md) · [Code](../../../research/token_grammar/blockday_d1.py) · [Mesures](metrics.json)

| Bras | 1 826 origines, repli TWIN | 346 origines ajustables |
|---|---:|---:|
| TWIN | 54,521 % | 58,191 % |
| Trois segments de 144 blocs | 54,698 % | 59,165 % |
| Trois intervalles de 24 h | 54,571 % | 58,452 % |
| Horloge fixe, même durée totale | 54,970 % | 60,596 % |
| Durées seules | 54,521 % | 58,191 % |

481 origines éligibles, 12 mois avec origines ajustables. Face à TWIN : +0,178 point (IC95 mensuel [−0,666 ; +1,074]), 47 décisions changées. Face à durée égale : −0,271 point (IC95 [−0,582 ; +0,007]). Le 60,596 % est celui du **témoin**, sur le **sous-ensemble de couverture**, pas un résultat global, une preuve de l'effet blocs ou un objectif journalier atteint. Brier de l'horloge de blocs 0,247468 contre 0,247736 pour TWIN, écart directionnel non établi.

Relectures CPU exactes ; trous statiquement exclus au même endroit pour tous les bras, deux horloges comparées, aucun appel ni jeu réservé ouvert. Passer à une nouvelle famille plutôt que régler la taille des segments sur ces résultats.
