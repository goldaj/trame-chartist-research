# Proxy GBTC : le signe de décote est constant, pas la profondeur

Rejouer les **208 séances admissibles** du [proxy GBTC](../20261211_gram_gbtc_discount_release/REPORT.md), sans lire de cible. Aux bandes de mesure hypothétiques, inclure deux approximations 24 h et stresser le dénominateur de ±0,5 %, ±1 % ou ±2 %. Ce ne sont pas des intervalles de marché garantis.

- Au seuil zéro, **208/208** séances restent en décote sous ±1 %. Même à ±2 %, 206 restent en décote et 2 deviennent indéterminées, aucune en prime. Le signe binaire ne fournit donc aucune variation de régime dans le lot.
- Au seuil descriptif −10 %, le choix spot contre moyenne 24 h change l'état dans **16/208** séances ; les deux approximations 24 h divergent dans **2/208**. Avec ±1 %, **23/208** séances restent indéterminées ; 150 sous le seuil et 35 au-dessus.
- La profondeur porte une structure, mais dépend des conventions. Ne pas sélectionner une coupure selon un score sur ces mêmes labels ; préférer une représentation continue testée contre prix filtré et témoin d'âge, ou bandes figées sur un lot indépendant.

Rejouer `PYTHONPATH=. python audit.py <run.py du proxy> cache-gbtc.json`. Aucun prix ou donnée par séance redistribué. Aucun fit ni score.
