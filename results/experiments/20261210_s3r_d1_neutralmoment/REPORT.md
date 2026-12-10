# D1-903 · LATENCE-MOMENT

Le moment robuste ferme **819** fenêtres contre 1 285 pour le moment naïf. Sur 1 826 jours, sa direction atteint **52,893 %** contre **54,521 % TWIN**, écart −1,627 point (IC mensuel apparié [−2,590 ; −0,698]). Le témoin sans coupe est à 52,876 %, sans garde à 53,012 % et celui où les signes concordent à 53,173 %. Exiger également la robustesse du cumul ferme 500 fenêtres et donne 52,842 %. Aucun gain sur TWIN. Cela ne constitue pas une confirmation hors période de l’essai H+1.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/7712168f9f4573854609c54c0feeb1c1a9424c71), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/neutralmoment_d1_903.py /tmp/trame-d903`. Aucun prix ou cas publié, aucune réserve.
