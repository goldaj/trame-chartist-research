# D1 — le désaccord Tokyo/New York ne corrige pas TWIN

USD/JPY bid sur deux clôtures avec des fenêtres de 24 h strictes : 79 divergences sur 201 jours qualifiés en 2020, et 87/200 en 2021. Avec retour à TWIN hors divergence, suivre le sens de New York donne **55,04 % contre 56,70 %** sur les 366 prévisions de 2020, puis **55,24 % contre 55,84 %** sur les 364 de 2021. Réparations/préjudices : 18/25 puis 15/17. Le bras Tokyo fait 55,13 % puis 51,14 %. Le Brier des deux bras se dégrade sur les panels complets.

Sur l’intersection avec le témoin retardé d’un jour (148/147 jours), NY actuel fait 56,48 % et 59,19 %, face au retardé 54,73 % et 53,10 %. Mais TWIN est meilleur dans les deux cas (57,31 % et 61,26 %). Le 61,26 % est **la référence sur un sous-ensemble choisi par disponibilité**, pas une validation du seuil. Intervalles par mois et Brier dans [metrics.json](metrics.json), différences exprimées en points. L’inversion préserve la distance au seuil en logit, pas la calibration.

Test préspécifié, garde de minuit trois fixtures passée. Horodatage EST fixe selon [HistData](https://www.histdata.com/f-a-q/data-files-detailed-specification/), réception non mesurée, source bid non centralisée. Changements uniquement sur les signes FX opposés. [Protocole](PROTOCOL.md). Rejeu : `python check.py <archives HistData> <sorties TWIN épinglées>`. Aucune réserve ni publication par cas.
