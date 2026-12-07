# H1-291 — AUGMENT : rejouer un motif deux fois plus lent ne bat pas CUT

L'idée vient de l'augmentation rythmique : comparer la même phrase à deux vitesses. Le motif final de quatre heures est comparé en cosinus et en signes à trois motifs de huit heures réduits à quatre paires.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | — |
| AUGMENT | 55,7011 % | 0,245672 | 414 |
| Même vitesse | 55,6927 % | 0,245658 | 622 |
| Phrase inversée | 55,6292 % | 0,245663 | 393 |

−0,013 point vs CUT, IC95 % apparié [−0,082 ; +0,058] et 25/59 mois devant CUT ; le Brier est aussi en retrait. La version lente est légèrement devant les témoins bruts, non confirmée. Aucun gain directionnel établi.

43 800 origines 2017–21 ; fixture de motif reproduit exactement sous dilatation, échelle, trou, futur et labels test ; deux exécutions identiques. Protocole `2488c138fda134b959fe94095b19eee2a990a101`. Code `research/s3r_exotic/augment_h1_291.py` ; `python -m research.s3r_exotic.augment_h1_291 --out exotic291`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
