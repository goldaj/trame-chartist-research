# BTC 2021 : plafond des corrections limitées aux annonces CPI/salaires

Diagnostic avec connaissance des réponses, **pas une prévision**. Protocole gelé au commit `ffdb804715bd7f30cfc5273cefb48a0ba9995324`. Le script vérifie les empreintes des deux banques et aligne sur le **début** de la prévision : leurs timestamps indexent la fin de l’intervalle. La dernière origine théorique n’a pas d’intervalle terminé dans la banque autorisée, d’où 8 759 heures et 364 jours. Aucune valeur macro, aucun prix ou fichier de réserve chargé.

| Masque après annonce | Origines activables | Erreurs réellement réparables | Score de référence → plafond sur toute l’année |
|---|---:|---:|---:|
| H+1, 1 heure | 12 | 2 | 53,81 % → 53,84 % |
| H+1, 3 heures | 36 | 15 | 53,81 % → 53,98 % |
| H+1, 6 heures | 72 | 34 | 53,81 % → 54,20 % |
| H+1, 24 heures | 288 | 133 | 53,81 % → 55,33 % |
| J+1, première origine | 12 | 6 | 55,84 % → 57,49 % |

Les témoins décalés de sept jours plafonnent à 55,32 % et 55,44 % à 24 heures, et à 57,50 % et 56,11 % à J+1. Ce ne sont que deux repères de capacité, sans p-valeur. Même un oracle ne permet pas à ce masque seul d’atteindre 60 %. Cela n’exclut pas un état macro durable, un modèle ciblé sur ces fenêtres ou l’union d’autres familles d’annonces. Le protocole ne constitue ni une validation des reçus d’annonces ni une confirmation de performance.

Reproduction : `python run.py HOUR_BANK.npz DAY_BANK.npz` avec les banques privées de référence. L’agrégat public ne contient aucune prévision individuelle.
