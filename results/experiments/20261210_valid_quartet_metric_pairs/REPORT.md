# VALID · Décisions appariées des quatre phrases
Contre CUT/TWIN, le token complet corrige **59** décisions et en dégrade **67** à H+1 ; à J+1, 45 et 63. Contre la durée seule, 19 corrections et 18 erreurs nouvelles à H+1, puis 7 et 19 à J+1. À frontière identique, la géométrie comparée aux poids déphasés déplace 93 décisions à H+1 (50/43) et 48 à J+1 (23/25). Le changement du découpage avec déphasage déplace beaucoup plus de décisions (211 H+1, 105 J+1), mais le petit avantage horaire de ce témoin n’est pas stable sur le TRAIN alternatif. Ne pas confondre comptes bruts et précision équilibrée.

Le premier audit n'a pas ouvert les sorties horaires temporaires : elles n'étaient plus présentes. Deux rejeux des scripts et entrées d'origine les ont recréées ; les métriques horaires correspondent octet pour octet au fichier publié, les deux audits sont identiques. Aucun nouveau choix de paramètres, aucune réserve ni prévision par date publiée.

`python research/trame_parallel/valid_quartet_metric_pairs.py <H1-predictions-locales> <D1-predictions-locales>`
