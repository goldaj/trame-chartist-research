# H1-79 · AFTERSHOCK : volume après un choc de prix

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/e40af1dbeb452de1ff145d85bcbb7596358b170f/research/s3r_exotic/PROTOCOL_79_AFTERSHOCK.md). Le choc est identifié au prix, comme dans CUT. Le token ajoute le poids du volume restant et sa répartition entre poursuite et mouvement opposé. Les témoins redistribuent le même volume minute sans modifier les prix ni l’emplacement du choc.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| AFTERSHOCK frugal | 55,65 % |
| AFTERSHOCK, volumes réels | 55,62 % |
| Témoin par rotation | 55,64 % |
| Témoin par permutation | 55,63 % |

Le volume post-choc ne dépasse CUT dans aucune des cinq années et ne devance pas les volumes redistribués. Le critère préspecifié échoue. Cela ne contredit pas une contribution possible du volume à d’autres tâches, notamment la prévision d’amplitude.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture de frontière, échelle, échantillon futur, lacune et zéro volume; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -m research.s3r_exotic.aftershock --out exotic79`

**Suite possible H1-80 :** tester la distance relative du prix à un couloir de prévision causal, en distinguant franchissement et retour dans la zone, avec une largeur et un centre appris seulement sur des valeurs passées. Comparer à un couloir de même largeur, mais fondé sur la médiane des mêmes points sans leur ordre.
