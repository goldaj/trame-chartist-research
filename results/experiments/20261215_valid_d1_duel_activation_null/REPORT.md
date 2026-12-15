# VALID — le calendrier des duels a un résultat intéressant, limité à 2021

Parmi les jours où TWIN suivait le mouvement passé et pouvait effectivement être inversé, réattribuer au hasard le même nombre de bascules à l’intérieur de chaque mois et signe TWIN donne ce contraste, **sans changer le sens du correcteur** :

| Année | Jours éligibles | Bascules | Gain sur TWIN | Nul médian | Part du nul ≥ gain |
|---|---:|---:|---:|---:|---:|
| 2020 | 167 | 33 | −0,50 pt | −1,06 pt | 39,73 % |
| 2021 | 127 | 25 | +1,44 pt | −0,76 pt | **3,42 %** |

Le découpage additionnel ouvré/week-end donne 40,80 % / 3,58 %. Le témoin à paires tournées ne donne pas un résultat comparable en 2021 : 27,07 % du nul égalent/dépassent son gain avec mois et signe, 51,02 % avec ouvré/week-end. En 2021, l’amélioration observée vient donc d’un choix de dates qui mérite un second test, pas d’une direction différente à date égale.

**Ne pas traiter 3,42 % comme preuve confirmatoire.** La distribution est calculée exactement sous l’hypothèse conditionnelle de redistribution, mais la dépendance temporelle peut rester et le diagnostic a été formulé après le premier résultat 2021. L’intervalle par mois du gain sur TWIN dans l’expérience initiale incluait zéro, le signe ne se transfère pas à 2020 et le score n’atteint pas 60 %. Conserver le seuil 8/12 tel quel pour un nouveau lot chronologique pré-2020, sans ajustement ; un véritable test indépendant reste à préspécifier.

Fixture hypergéométrique 4/2/2 et reproduction des réparations/préjudices vérifiées. [Protocole](PROTOCOL.md), [chiffres](metrics.json), [lecteur H1](../20261215_h1_cross_venue_close_shape/check.py), [lecteur D1](../20261215_d1_paired_halfday_dominance/check.py). Rejeu : `python check.py <racine cache historique> <prévisions TWIN gelées> <check.py H1> <check.py D1>`. Aucun cas individuel ni réserve.
