# D1-322 REPODISCORD — les ailes SOFR n'améliorent pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_322_REPODISCORD.md) · [Code](../../../research/token_grammar/repodiscord_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Médiane seule | 53,623 % |
| Ailes seules | 54,080 % |
| Additif | 54,148 % |
| Médiane × ailes | 54,140 % |
| Contrôle ancien d'une semaine | 53,986 % |

1 826 origines, 1 296 éligibles, 1 172 ajustées et 800 dates de valeur distinctes. Interaction face à TWIN : −0,381 point (IC95 mensuel [−1,547 ; +0,710]), 107 décisions changées. La version additive reste devant, et aucun avantage établi sur les témoins. Brier 0,247753 contre 0,247736.

Écart maximal de quatre jours entre dates de valeur ; garde simulée de six jours, aucun état historique d'époque certifié. Aucun trou imputé ni date de réserve ouverte, deux sorties CPU identiques. Ce diagnostic ne teste pas l'effet d'annonce.
