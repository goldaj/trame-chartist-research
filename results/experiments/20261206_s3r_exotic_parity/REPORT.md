# Cycle 75 · PARITY : les produits de signes asymétriques

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/8f45db0775548f1c035db807f53d054bd3520224/research/s3r_exotic/PROTOCOL_75_PARITY.md). Pour quatre retards, le token mesure des paires et deux triplets de signes « petite pause puis grande » ou « grande puis petite ». Leur différence change de signe quand on inverse le temps. Les témoins conservent les statistiques symétriques réelles mais remplacent cette différence par celle de signes décalés ou permutés.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,000 % |
| ORBIT-4 + heure | 55,011 % |
| PIVOT | 55,543 % |
| CUT | **55,714 %** |
| CUT + paires et triplets symétriques | 55,643 % |
| PARITY, quatre retards | 55,652 % |
| PARITY frugal | 55,647 % |
| Témoin par décalage | 55,647 % |
| Témoin par permutation | 55,650 % |

L’antisymétrie réelle ajoute seulement +0,009 point face au socle et +0,002 face au témoin permuté. Elle ne s’approche pas d’un gain stable face à CUT. Le fait que la fixture réagisse au sens du temps ne prouve pas qu’il existe une asymétrie prédictive utile sur le prix. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture retournement temporel et de signes, échelle, minutes futures et lacune, plus deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.parity --out exotic75`

**Suite possible :** changer d’échelle et de famille. Décrire le déplacement de quantiles de rendements horaires entre deux blocs successifs déjà clos, en distinguant translation commune et changement de forme et en comparant des groupes intercalés de même taille. Le but est de capturer un changement de régime, plutôt qu’une autre syntaxe des signes minute.
