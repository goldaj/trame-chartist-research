# VALID — le gain des pivots synchrones dépend de l’entraînement

Les pivots D1-934 battent TWIN **4 années sur 5** avec entraînement long, mais la **durée seule les bat aussi sur ces mêmes quatre années**. En entraînement court les deux ne dépassent TWIN qu'en 2020.

Sur l'échantillon complet, le modèle avec contenu et le modèle réduit à la durée diffèrent 11 fois en long (**5 corrections, 6 erreurs nouvelles**) et 27 fois en court (**17 corrections, 10 erreurs nouvelles**). Les champs de contenu aident le témoin faible en court, mais le bloc court reste à 53,987 % contre 54,521 % pour TWIN. En long, les champs réduisent le score de 55,003 % à 54,944 %. La grammaire n'améliore donc pas simultanément la durée et TWIN sur les deux entraînements.

Comparaison sans fit sur les 1 826 dates communes, décision au prior d'origine, double rejeu à l'identique, réserve fermée. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_syncpivot_year.py`.
