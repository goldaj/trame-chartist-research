# D1-296 M2SEAM — distinguer la rupture M1 et le calendrier M2

[Protocole](../../../research/s3r_d1/PROTOCOL_296_M2SEAM.md) · [Code](../../../research/token_grammar/m2seam_d1.py) · [Mesures](metrics.json)

Dans les éditions [du 11](https://www.federalreserve.gov/releases/h6/20210211/) et [du 23 février 2021](https://www.federalreserve.gov/releases/h6/20210223/), novembre et décembre 2020 sont inchangés pour M2 ; croissance décembre **+0,438 %** dans les deux tables. Le M2 de janvier est **déjà présent le 11 février**, révisé de **−0,0036 %** le 23. Le M1 de janvier change de **+168,19 %** entre éditions avec la [nouvelle définition expliquée par la Fed](https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm) : ne pas coder ce saut de millésime comme une expansion réalisée de la monnaie. La première édition mensuelle ne suffit donc pas à dater la toute première valeur mensuelle. Avant tout fit, dédupliquer l'arrivée avec dates de communiqués hebdomadaires et séparer nouvelle observation, révision et rupture.

Le parseur initial a rejeté le balisage de la légende de février ; correction sur les nœuds texte, sans changer ni les deux pages ni le protocole et sans redemander la première. Deux GET et relecture locale identique. Aucun modèle, marché ni réserve ouverte.
