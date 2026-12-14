# VALID · La présence d'une fermeture explique presque tout l'écart de la tresse pondérée

Sur les mêmes **365 jours 2021**, le [pilote J+1](../20261214_d1_reversal_braid_three_hour/REPORT.md) est reproduit exactement : **57,475 %**, 34 réparations et 27 dégâts. À budget égal, le signe terminal seul fait **55,376 %**, sous **55,698 %** pour TWIN. Le même signe avec une valeur brute nulle quand la tresse est ouverte fait **57,194 %**, et ne diffère de la version pondérée que sur **une décision** : 34 réparations, 28 dégâts contre TWIN. Sans pondérer par le temps, le Brier est **meilleur** : 0,243629 contre 0,246353.

| Contraste de la tresse pondérée | Écart équilibré | Intervalle descriptif de mois UTC |
|---|---:|---:|
| Contre signe terminal seul | +2,098 points | [−0,284 ; +4,331] |
| Contre signe avec masque de fermeture | +0,281 point | [0,000 ; +0,909] |

Une seule décision ne valide pas le tempo de fermeture. Les 363 cibles d'ajustement restent en 2020 et le lot 2021 a déjà été observé pour le pilote, sans valeur confirmatoire. Principal garde-fou pour le prochain test : le centrage TRAIN peut déplacer la probabilité même lorsque le **champ brut** est nul ; « signe nul hors fermeture » n'est donc pas « TWIN inchangé hors fermeture ». Séparer ce déplacement de la correction effectivement opérée sur les fermetures avant de conclure à un effet du découpage. Réserve intacte ; aucune donnée par jour publiée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
