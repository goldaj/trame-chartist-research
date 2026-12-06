# Cycle 76 · ESTUARY : déplacement de la distribution des rendements

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/20e61b74c0914c59c614aa88e6454d1cd8f5d787/research/s3r_exotic/PROTOCOL_76_ESTUARY.md). Deux blocs horaires successifs sont comparés par quantiles. Le token sépare la translation de la médiane des changements de forme autour de celle-ci. Les témoins utilisent les mêmes rendements et les mêmes effectifs, mais en groupes intercalés ou mélangés.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + médiane et dispersion regroupées | 55,65 % |
| ESTUARY frugal, translations seules | 55,58 % |
| ESTUARY, 15 champs | 55,55 % |
| Témoin par groupes intercalés | 55,50 % |
| Témoin par mélange | 55,50 % |

La version complète ne dépasse ni CUT ni son socle sans séparation des deux blocs. Les résultats par année divergent : elle dépasse CUT en 2017 et 2018 mais perd plus d’un demi-point en 2020 et en 2021. Les changements de forme ne font pas mieux que les translations seules. Le critère préspecifié échoue : ne pas interpréter le petit écart aux témoins comme un avantage général.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture translation/déformation, permutation conservant le multiensemble, échelle, échantillon futur et lacune, plus deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.estuary --out exotic76`

**Suite possible :** transformer la trajectoire minute close en graphe de visibilité horizontale. Deux points se voient si aucun point intermédiaire n’atteint leur plus faible niveau. Comparer les arêtes, degrés et portées sur les courbes vues du haut et du bas, face aux mêmes clôtures réordonnées. Cela encode les obstacles entre points plutôt que les distributions de rendements.
