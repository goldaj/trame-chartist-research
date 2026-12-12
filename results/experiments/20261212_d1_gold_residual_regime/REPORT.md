# D1 : le signe résiduel or–taux ne change aucune direction

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 66 origines TRAIN et 350 appariées en test, 365 avec repli. Source PAXGUSDT Binance, distincte du prix spot de l’or ; TIPS US à 10 ans, garde historique hypothétique au lendemain 06:00 UTC, pas de variation traversant le changement de méthode du 6 décembre 2021. Contrôle D1 et préfixe réussi.

| Bras | Précision équilibrée sur mêmes 350 jours | Brier | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 56.356 % | 0.249367 | 0 / 0 |
| add | 54.902 % | 0.249565 | 5 / 10 |
| gold_sign | 54.608 % | 0.249553 | 7 / 13 |
| old_residual_sign | 53.203 % | 0.250126 | 18 / 29 |
| residual_sign | 54.902 % | 0.249560 | 5 / 10 |

**Conclusion.** 51 signes de l’or changent après retrait de la droite TRAIN, mais **aucune des 350 décisions** ne change par rapport à la version additive sans signe. Le Brier progresse très légèrement face à l’additif, pas face à TWIN. Écart directionnel vs TWIN −1,454 pt (IC95 mensuel [−3,672 ; +0,544]). À 365 dates avec repli, 54,307 % vs 55,698 %. Le témoin vieilli change davantage les décisions et fait moins bien, mais le bras actuel n’améliore pas la référence. Pas de nouvelle promotion ni d'inférence de rentabilité.

Rejouer depuis la racine des données qualifiées sur un seul fil CPU : `python chemin/check.py <archives officielles TIPS> <archives Binance PAXGUSDT>`. Empreintes sources et matrices dans les agrégats ; 13 blocs mensuels dont un bord selon date d’origine, mêmes origines pour les comparaisons. Retirer une droite se calcule sur TRAIN uniquement et ne signifie pas que les mouvements de PAXG sont causés par le taux réel, ni que ce résultat vaille pour tous les régimes. Réserve fermée.
