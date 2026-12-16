# H+1 — Le 5 ans Treasury ne choisit pas mieux quand changer de grammaire

| Direction équilibrée BTC | 2020, 8 760 h | 2021, 8 760 h |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Hausse du 5 ans relatif au 2–10, sans marge | 56,317 % | 53,329 % |
| Hausse certifiée par marge de 2 pb | 56,768 % | 53,705 % |
| Même hausse à la séance précédente | 56,899 % | 54,002 % |

Le filtre nominal certifié autorise 336 et 840 heures, mais elles ne viennent que de 10 et 19 éditions respectivement. Il change 64 et 109 directions, dont 29 et 50 réparations. Le témoin à une séance de retard est devant les deux années ; sa hausse 2021 face à CUT (+0,195 point [0,043 ; 0,371]) n’est pas reproduite en 2020 et ne justifie pas de le promouvoir. Le vrai filtre reste sous CUT les deux années (−0,062 et −0,102 point). Le faible gain Brier 2020 est inversé en 2021.

Le résidu exact issu de cotations au pb est `(8*y5-5*y2-3*y10)/8`, avec marge >2 pb, issue d’un modèle d’arrondi et non de la connaissance des réponses. Les données nominales ne sont ni des taux réels ni des transactions. Sources et coupure du 6 décembre comme [le pilote J+1](../20261216_d1_treasury_bear_steepening_gate/REPORT.md). Rejeu `PYTHONPATH=. python check.py entrelacs.py chiral.py phase.py parent.py loader.py racine_trame`. Aucun fit, réserve fermée.
