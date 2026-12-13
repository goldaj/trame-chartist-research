# VALID — l'échelle de normalisation n'explique pas l'écart entre contrastes

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Essai D1](../20261213_d1_dialect_contrast_ablation/REPORT.md)

**299 jours TRAIN / 172 doubles fermetures évaluées** : reproduction exacte de tous les résultats. Les facteurs de normalisation `max(1, écart type)` valent **1 dans chaque colonne** des deux témoins et du routeur. En supprimant simplement la division, toutes les prédictions correspondent exactement. La norme RMS brute est également identique pour le contraste simple et le contraste orienté, composante par composante (**0,220 / 0,181 / 0,247**).

L'hypothèse précise « l'amélioration nominale venait d'un changement d'échelle introduit par le normaliseur » est donc écartée. Il reste des changements de moyennes et de dépendances entre colonnes, ce qui fait partie de la nouvelle interaction ; ce n'est pas une preuve de performance du routage. Comme précédemment, à capacité égale le contraste orienté atteint **47,727 %** sur les 172 mêmes jours, non orienté **45,455 %**, TWIN **55,289 %** ; aucun nouveau bras ou réglage. Réserve fermée.