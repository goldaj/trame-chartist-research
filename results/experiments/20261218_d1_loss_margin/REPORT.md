# TRAME J+1 : poids de perte selon l'amplitude connue après clôture

**La pondération nuit à ce modèle.** Augmenter le poids des grandes bougies uniquement pendant l'entraînement donne 53,259 % de BA, contre 55,909 % pour la même correction sans poids et 56,317 % pour TWIN, sur les mêmes 731 jours BTC. Accentuer, au contraire, les bougies proches de zéro donne 54,426 %. Aucune bougie du test n'est écartée, repondérée ou utilisée comme variable d'entrée à sa propre origine.

| Variante | BA sur 731 jours | 2020 | 2021 | Corrections / erreurs contre TWIN |
|---|---:|---:|---:|---:|
| TWIN | 56,317 % | 56,652 % | 55,698 % | — |
| Correction uniforme | 55,909 % | 55,849 % | 56,219 % | 48 / 53 |
| Accent sur grandes amplitudes | 53,259 % | 51,524 % | 55,522 % | 46 / 68 |
| Accent sur petites amplitudes | 54,426 % | 54,947 % | 53,626 % | 55 / 72 |

Grande amplitude − correction uniforme : −2,651 points, IC apparié hebdomadaire 95 % [−4,957 ; −0,345]. Petite amplitude − correction uniforme : −1,483 point [−3,634 ; +0,772]. Sur 1 092 dates TRAIN, les effectifs de Kish sont 1 092, 839 et 744 respectivement. L'inversion des poids n'égalise pas leur concentration ; le test ne permet pas de trancher entre perte d'effectif utile, déséquilibre de régime et pertinence de l'amplitude. La médiane absolue TRAIN vaut 0,01957 en log-rendement. Pas de promotion ni recherche d'un autre seuil sur le même lot ; réserve fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Empreintes avant calcul : protocole `ed3ccbdadbfcd21095e2994e7fedaff102bee561c392928e7dea1035c8a8a0df` et code `626737b44fd0261f742df91497adb49235134618b488237d0052d25384af94b4`. Pas de prix ni de prédiction privée publiés.
