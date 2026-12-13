# VALID · La coupe résistante aux trous couvre assez d’heures, sans avantage d’ordre établi

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Règle, 8 760 heures de 2021 | Coupes/acceptations | Erreurs CUT accessibles | Plafond sans aucune dégradation |
|---|---:|---:|---:|
| Suppression unitaire | 7 311 | 3 387 | 92,488 % |
| Trou contigu | 4 182 | 1 981 | 76,439 % |
| Sous-ensemble arbitraire | 3 947 | 1 862 | 75,081 % |
| Trou contigu appliqué à l’ordre permuté | 4 192 | 1 949 | 76,065 % |

CUT sur ces mêmes heures : **53,807 %**. Ces plafonds ne sont pas des scores : le tableau suppose que toutes les erreurs accessibles seraient réparées. Malgré une couverture proche, permutation et ordre réel n’émettent tous deux que sur **3 143** heures, et au même premier instant sur **1 408**. Cela distingue bien les frontières, pas la qualité du choix d’une correction.

À durée **strictement fixée à neuf** (acceptation à la neuvième lettre, indépendamment de la première coupe), la règle réelle couvre **913** erreurs, contre **901,25 attendues** sous ordre uniforme conditionnel à chaque histogramme. Plafond descriptif **64,233 % réel contre 64,100 % attendu** : la différence ne démontre ni sélection exploitable ni significativité. Une piste suivante raisonnable est un test ciblé où la règle doit faire mieux que **durée + histogramme + marge CUT** à coût et occasions égales, et où les absences restent CUT. Ne pas choisir une taille de trou sur ce lot.

8 758 fenêtres M1 complètes, deux hors support qui restent au repère. Données disponibles uniquement jusqu'à origine −5 min, empreintes vérifiées, deux replays identiques et aucun fit ni accès à la réserve. Rejouer : `python run.py ARCHIVE_M1_2021 ARCHIVE_CUT`.
