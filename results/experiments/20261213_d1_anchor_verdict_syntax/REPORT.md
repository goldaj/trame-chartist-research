# D1 · Le parcours des verdicts d’ancrage ne dépasse pas le témoin

[Protocole avant fit](PROTOCOL.md) · [Code](check.py). 23 signes comparent la dernière clôture horaire du jour achevé à chacune des précédentes, jamais à la cible suivante. **339/1 826** mots ont le même signe partout ; la rotation intérieure modifie les champs d’ordre sur **1 407/1 826** jours (77,1 %) sans toucher histogramme ni extrémités. Fixtures égalités, collision à marges égales, causalité d’un jour à l’autre et UTC réussies.

| Bras sur 1 826 jours | Précision équilibrée | Brier | Réparées / ajoutées vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Verdicts ordonnés | 52,859 % | 0,248217 | 195 / 225 |
| Même histogramme et extrémités, rotation | 53,427 % | 0,248226 | 138 / 159 |
| Histogramme + dernier signe | 52,885 % | 0,247886 | 30 / 59 |

Réel − TWIN : −1,661 pt (IC par blocs [−3,780 ; +0,432]). Réel − rotation : −0,568 pt [−2,152 ; +1,133]. Il y a assez de changements pour peser sur le score, mais davantage d'erreurs ajoutées que réparées. Pas d’amélioration ni d’attribution à l’ordre. Le test utilise un prix terminal déjà connu ; ne pas transporter ces lettres à l’intérieur d’une journée encore ouverte. Réserve fermée, aucune décision ni aucun prix individuel publié.
