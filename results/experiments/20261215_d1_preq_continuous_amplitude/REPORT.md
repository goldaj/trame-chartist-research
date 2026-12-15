# J+1 — Tester la taille du mouvement sans classes d’amplitude

Sur les mêmes jours que le test à quatre tokens, la cible devient la **valeur absolue du log-rendement clôture à clôture**, sans définir « petit » ou « grand ». La boucle compare une distribution empirique figée, une mise à jour des amplitudes déjà closes sur 90 jours et la même fenêtre dont les deux distributions par sens sont mélangées avec la probabilité TWIN. La direction réelle ne sert jamais à choisir une distribution lors de la prévision.

| Période | CRPS figé | CRPS 90 jours | CRPS 90 jours conditionnel | MAE de la médiane 90 jours / conditionnel |
|---|---:|---:|---:|---:|
| 2018–19 (730 j) | 152,50 | 146,82 | 147,01 | 200,21 / 200,38 |
| 2020–21 (731 j) | 142,28 | 141,59 | 141,77 | 192,90 / 193,43 |

Unités : points de base du log-rendement ; plus bas est mieux. La fenêtre active améliore le CRPS de 5,68 puis 0,70 points par rapport au figé, mais les deux intervalles incluent zéro. Conditionner sur la probabilité de sens ne réduit pas le CRPS ; la médiane est légèrement moins précise en 2020–21 (+0,53 point d’erreur, IC [0,12 ; 0,99]). Fenêtre effective 70–90 clôtures, aucun groupe de sens vide.

Garder le compteur 90 jours comme contrôle d’amplitude aussi en continu. L’expérience mesure la taille du mouvement, pas une réussite sur la hausse ou la baisse. Aucun changement de CUT/TWIN, ni réserve. [Protocole avant mesure](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
