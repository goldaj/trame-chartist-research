# WORLD — l’horloge déplace souvent l’édition SOMA

À H+1, joindre la date de l’opération dès minuit local donnerait une édition différente de l’archive horodatée sur **16 267/43 800** origines (37,1 %) et différente du garde-fou nocturne sur **29 992/43 800** (68,5 %). À J+1, les deux premiers alignements coïncident au cutoff UTC retenu ; le garde-fou du lendemain reste plus conservateur sur **1 249/1 826** dates. On observe 1 250 éditions utilisables à H+1, 1 249 à J+1, et aucun âge >96 h avec ce masque ; les répétitions horaires ne sont donc pas 43 800 publications indépendantes.

Ces différences concernent la disponibilité potentielle, pas une performance prédictive. [Protocole corrigé avant rejeu](https://github.com/goldaj/trame-chartist-research/commit/1e48d3d0599c1d8a258315576c66278c3c81a13a), source officielle déjà épinglée, deux sorties, réserve fermée. Seule correction : accepter les trous préexistants de l’horloge horaire plutôt que les prendre pour une erreur de cohorte.
