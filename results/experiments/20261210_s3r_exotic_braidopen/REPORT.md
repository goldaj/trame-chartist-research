# H1-954 · BRAIDOPEN : les files d’attente ne dépassent pas CUT
La grammaire n'attend plus la double lecture complète. Elle résume à chaque préfixe 5 à 9 les files de lettres non appariées, censurées par le maximum de dix lettres. Le décodeur applique ses corrections sur les **43 800 origines**. 12 605 fenêtres conservent une file à la neuvième lettre ; cela ne signifie pas que le mot fermera.

| Variante, entraînement long | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| BRAIDOPEN | 55,658 % |
| Histogramme, extrémités, transitions sans files | 55,657 % |
| Files calculées avec l’ordre intérieur permuté | 55,692 % |
| Correction si une file subsiste à neuf | 55,680 % |

643 décisions changent ; écart primaire de −0,056 point, IC [−0,168 ; +0,052]. Brier 0,24564062 contre 0,24564200 (plus bas = meilleur) : un très faible écart sans gain directionnel. La couverture seule ne suffit pas. Le [pilote à la fermeture](../20261210_s3r_exotic_braidsquare/REPORT.md) ne gagnait pas davantage ; ne pas compter cette comparaison comme une nouvelle grammaire.

Oracle par partitions sur 256 mots, deux répétitions identiques. Réserve fermée. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/braidopen_h1_954.py /tmp/braidopen954`.
