# H1-402 MARGINCAL — plus de décisions changent, avantage non établi

[Protocole](../../../research/s3r_exotic/PROTOCOL_402_MARGINCAL.md) · [Code](../../../research/token_grammar/margincal_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée | Décisions changées |
|---|---:|---:|
| CUT | 55,714 % | 0 |
| Logistique, intercepte seul | 55,723 % | 264 |
| Ridge sur 12 champs | 55,672 % | 2 320 |
| Logistique pondérée sur la marge, 12 champs | 55,778 % | 3 543 |

Sur 43 800 origines, le décodeur change 8,09 % des décisions. Écart face à CUT : +0,064 point (IC95 mensuel [−0,233 ; +0,365]) ; face à Ridge +0,106 point [−0,074 ; +0,305]. Brier 0,245481 contre 0,245642 ; Ridge reste plus bas descriptivement (0,245453). La marge pondérée ouvre davantage de possibilités de décision, mais l'essai ne confirme pas de gain ni de remplacement de CUT. N'a pas réglé le seuil sur EVAL et aucune réserve n'est ouverte.

Tests de signal artificiel et invariance au futur ; deux exécutions CPU exactes.
