# H1-404 REPOWING — une source de dispersion en plus de la médiane

[Protocole](../../../research/s3r_exotic/PROTOCOL_404_REPOWING.md) · [Code](../../../research/token_grammar/repowing_h1.py) · [Mesures](metrics.json)

L'[export officiel des six séances SOFR du 13–20 septembre 2019](https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2019-09-13&endDate=2019-09-20) donne des quantiles ordonnés et volumes positifs ; champs de révision vides. Le déséquilibre d'ailes (p99−médiane)−(médiane−p1) varie entre **16 et 212 points de base** sur ce lot de transport. Ce lot ne représente pas un régime moyen et n'a pas servi à choisir un seuil. Aucun score BTC.

La [Fed de New York](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) distingue date de valeur, première publication et révisions éventuelles l'après-midi. Exemple de garde conventionnelle : la date de valeur vendredi 13 ne devient éligible qu'à **lundi 16, 19:00 UTC** (15 h New York). Ce n'est pas une heure observée ; il faut auditer les jours fériés, le changement d'heure et les révisions pour toute série étendue. Un seul appel, trois fixtures et deux sorties identiques. Réserve fermée.
