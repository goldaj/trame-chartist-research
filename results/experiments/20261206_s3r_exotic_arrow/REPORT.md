# Cycle 63 · ARROW : sens du temps dans les motifs ordinaux

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/532d8b052a3bd298b40e9fb03dd354e76a759225/research/s3r_exotic/PROTOCOL_63_ARROW.md). Le token sépare la fréquence totale de chaque paire de motifs (trois clôtures sans égalité) du déséquilibre entre les deux sens du temps. Échelles : 1, 3 et 9 minutes. Les témoins utilisent les mêmes fréquences non orientées ou permutent les cours intérieurs.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + sommes sans orientation | 55,66 % |
| ARROW frugal, 1 minute | 55,66 % |
| ARROW, 1/3/9 minutes | 55,64 % |
| Témoin à permutation intérieure | 55,65 % |

ARROW est à −0,074 point de CUT et ne le bat que sur deux des cinq années. Les déséquilibres signés ne font pas mieux que les sommes seules, et les neuf champs signés ne valent pas mieux que les trois du témoin frugal. Le critère préspecifié échoue. Ce résultat porte sur ces motifs et ces échelles; il n'établit pas si le marché dans l'ensemble est réversible.

BTC/USD Bitstamp, observations horaires closes, cinq plis annuels 2017–21; 43 800 origines, aucun jeu réservé ouvert. Vérifications de retournement, égalités, échelle, minutes futures et lacunes; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.arrow --out exotic63`

**Suite possible :** chercher si le prix et le volume se devancent ou se suivent en ajoutant un seul contraste signé sur leurs trajectoires, comparé à un décalage simple, à leur couplage instantané et au mélange des paires minute. Vérifier la distinction avec COUPLE et KNOT avant toute mise en œuvre.
