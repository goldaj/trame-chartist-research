# D1 — le premier franchissement renseigne sur la trajectoire, mais ne relève pas TWIN

Pour ce test, le modèle apprend **quel seuil (+100 ou −100 pb) est franchi en premier sur les clôtures horaires**, ou si aucun ne l’est. Il prédit cette classe à partir de la seule fenêtre passée, puis traduit la probabilité en signe du prochain minuit. Les probabilités de hausse du prochain minuit estimées en TRAIN par classe du premier seuil sont **28,4 % / 55,0 % / 77,6 %** (seuil inférieur / aucun / supérieur). Ce renseignement est fort **si on connaît déjà** la classe future ; il ne valide pas la possibilité de la prévoir.

| Cohorte | TWIN | Ajustement binaire | Ajustement par franchissement | Franchissements permutés |
|---|---:|---:|---:|---:|
| 2020, 366 jours | 56,70 % | 54,72 % | 55,40 % | 55,34 % |
| 2021, 364 jours | 55,84 % | 55,85 % | 55,02 % | 54,76 % |

Le modèle auxiliaire répare 4 puis 9 erreurs et en crée 8 puis 12 ; le Brier du signe se dégrade. Sa propre perte logarithmique de classe est un peu meilleure que la constante (0,949 contre 0,972 en 2020 ; 0,789 contre 0,826 en 2021), mais le témoin permuté à l’intérieur des mois et du signe final fait presque aussi bien, même mieux la première année (0,933 puis 0,796). La classe « aucune » devient rare (42 puis 7). Les résultats n’établissent pas de gain directionnel.

Le pont suppose que connaître la classe intermédiaire suffit à résumer le lien entre entrées et signe final. Ce n’est pas garanti, et sa moyenne estimée en TRAIN peut dériver. Ne pas retoucher la barrière sur ces périodes. Distinguer une éventuelle prédiction de trajectoire d’une prédiction du signe final. Garde UTC et mutation future des entrées passées testées. Cibles reconstituées exactement, 1 092 dates TRAIN, aucun prix ou signe par cas publié, aucune réserve. [Protocole](PROTOCOL.md), [chiffres](metrics.json), [lecteur H1](../20261215_h1_cross_venue_close_shape/check.py), [base D1](../20261215_d1_paired_halfday_dominance/check.py). Rejeu : `python check.py <cache> <sorties TWIN> <lecteur H1> <code D1>`.
