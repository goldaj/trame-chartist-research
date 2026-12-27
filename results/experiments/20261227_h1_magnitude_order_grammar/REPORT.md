# H+1 · Rangs de magnitude : résultats exploratoires

[Protocole avant calcul](PROTOCOL.md). 8755 TRAIN en 2018, 2918 DEV sur quatre mois de 2019, mêmes cas pour six bras. 16 fichiers natifs vérifiés ; pas de réserve 2022–26. Fixtures PASS et deux sorties identiques.

| Bras | BA | Accuracy | Cellules ≥20 | Replis LAST | Δ vs LAST (pp) | Borne 5% (pp) | Δ vs SIGN (pp) | Borne 5% (pp) | Réparations / dégradations vs SIGN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56.021 % | 55.997 % | 2 | 0 | 0.000 | 0.000 | 0.935 | 0.084 | 131 / 99 |
| SIGN | 55.086 % | 54.901 % | 16 | 0 | -0.935 | -1.796 | 0.000 | 0.000 | 0 / 0 |
| RANK | 56.008 % | 55.826 % | 48 | 0 | -0.013 | -0.820 | 0.922 | -0.227 | 210 / 183 |
| PEAK | 56.021 % | 55.997 % | 8 | 0 | 0.000 | 0.000 | 0.935 | 0.084 | 131 / 99 |
| JOIN | 55.224 % | 55.141 % | 235 | 892 | -0.797 | -2.352 | 0.138 | -1.456 | 387 / 380 |
| REVERSE | 53.750 % | 53.667 % | 235 | 930 | -2.271 | -3.762 | -1.336 | -2.818 | 323 / 359 |

**Conclusion** : le signe seul (56,021 %) égale PEAK, qui ne change aucune décision face à LAST ; RANK est quasiment à égalité, JOIN est plus faible, et environ 30,57 % des origines JOIN se replient sur LAST. Le témoin REVERSE est encore moins bon, mais cette baisse ne suffit pas à démontrer l'intérêt du vrai ordre, puisqu'il ne bat pas le témoin simple. Ne pas augmenter le nombre de symboles pour compenser la rareté des cellules. Aucun score CUT apparié ni promotion ; le score historique de CUT 55,308 % est sur d'autres dates.

Rejouer : `python run.py dossier_2018_01_06 dossier_2018_07_09 dossier_2018_10_12 dossier_2019 > metrics.json`. Les fichiers JSON natifs sont nommés année-mois. [Code](run.py), [agrégats](metrics.json), SHA256 métriques `62a5bdbbc68a35191a173fb34d64fb17a16f19ff75d6c6d49b407034b38db58b`. Aucun prix brut, poids ou résultat individuel publié.
