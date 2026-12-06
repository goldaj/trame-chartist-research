# Cycle 61 · ECLIPSE : apparier les phases de deux heures closes

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/39ffefb96cd10c3d39dd98810135dc09c22316ae/research/s3r_exotic/PROTOCOL_61_ECLIPSE.md). Chaque heure est décrite par quatre variations de 15 minutes rapportées à sa propre variation absolue totale. Le token teste l'accord signé et l'écart de chaque paire de phases. Les témoins décalent l'heure précédente tout en gardant les deux descriptions originales accessibles au modèle.

| Comparaison | Précision directionnelle équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT et formes séparées | 55,68 % |
| ECLIPSE apparié | 55,68 % |
| Décalage d'un quart d'heure | 55,68 % |
| Décalage d'une demi-heure | 55,67 % |

ECLIPSE est à **−0,030 point** de CUT (IC 95 % apparié **−0,080 à +0,026**), et ne le bat que sur une des cinq années. L'appariement exact apporte +0,009 point face aux formes seules et +0,007/+0,014 point face aux deux rotations, sans séparation statistique. Le Brier de 0,245637 n'améliore pas celui de PIVOT (0,245599). Le test préspecifié échoue : ne pas remplacer CUT ni interpréter une différence d'arrondi comme un effet.

BTC/USD Bitstamp, cinq plis annuels 2017–21, 43 800 origines, deux heures M1 raccordées partout sur ces plis. Aucune réserve ouverte; aucune confirmation indépendante. Fixture de phases, échelle, fermeture et lacune, plus deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [Métriques et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.eclipse --out exotic61`

**Suite :** tester l'ordre temporel de franchissements de niveaux issus de l'heure précédente : ouverture, médiane, clôture, avec mêmes niveaux mais ordre effacé comme témoin. Ce mécanisme conserve la position relative du prix entre deux heures, que la normalisation indépendante d'ECLIPSE élimine.
