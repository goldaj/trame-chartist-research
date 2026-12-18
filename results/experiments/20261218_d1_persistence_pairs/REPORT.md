# Paires de persistance des reliefs BTC à J+1

**Pas de gain.** La hauteur et la durée de vie des creux et des bosses intrajournaliers ne battent ni TWIN ni les mêmes statistiques statiques. Le token ordonné fait mieux que son propre témoin permuté en agrégé, mais ce n'est pas une amélioration contre la référence.

| Variante | BA sur 731 jours | 2020 | 2021 | Corrections / erreurs contre TWIN |
|---|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — |
| Statique | 55,909 % | 55,849 % | 56,219 % | 48 / 53 |
| Persistance des reliefs | 54,632 % | 54,882 % | 54,574 % | 46 / 60 |
| Relief permuté | 54,031 % | 55,204 % | 53,170 % | 68 / 86 |

Relief réel − TWIN : −1,685 point, IC bloc hebdomadaire 95 % [−4,335 ; +0,897] ; −1,278 point contre le statique [−3,622 ; +1,169]. L'apport contre le placebo varie de signe entre années. Calcul effectué TRAIN sur 1 092 dates, étiquettes MONITOR reconstruites à l'identique depuis les clôtures ; trois lignes antérieures hors cohorte faute de fenêtre complète. Les reliefs sont des composantes d'un chemin échantillonné, pas le carnet d'ordres ni la topologie de toutes les bougies minute. Pas de promotion ni recherche de nouvelle échelle sur ce lot. Réserve fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Empreintes avant calcul : protocole `1be99b701ac4873acf7db6b11e42c3301d85cf3d548badbdb00bceaef1df0998` et code `85e24979248e32ad1c279f880f26fdb9f62193ee8acefa9369b6f56965c6b3fa`. Banque gelée vérifiée par le code ; données et prédictions privées non publiées.
