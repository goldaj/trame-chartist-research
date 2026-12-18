# BTC J+1 — la trajectoire résiste-t-elle à sa plus forte impulsion ?

**Avant tout calcul :** sur l’heure par heure du dernier jour clos UTC, supprimer l’incrément logarithmique de clôture ayant la plus grande valeur absolue (premier en cas d’égalité). Recomposer la trajectoire restante à 23 incréments. Question : l’écart avec la trajectoire intacte révèle-t-il un signal que TWIN rate, plutôt qu’une sensibilité quelconque au retrait d’un point ?

- **Statique :** rendement net, variation totale, excursions max/min de la trajectoire intacte, et différence d’excursions de ses deux demi-fenêtres, tous normalisés par la variation totale sauf celle-ci.
- **Dominant compressé :** ajouter la différence des mêmes quatre champs de forme entre trajectoire compressée et intacte, avec pour les deux la variation totale intacte comme dénominateur fixe. Deux demi-fenêtres de tailles 11 et 12 pour le bras compressé.
- **Dominant masqué :** mettre à zéro le même incrément sans supprimer son rang, mêmes champs normalisés (moitiés 12/12).
- **Retrait aléatoire :** retrait compressé d’un incrément tiré uniformément par date, graine NumPy 28721 ; même modèle et même nombre de champs. Ce retrait change l’entrée seulement, jamais le label ni l’heure de prévision.
- **Références :** TWIN gelé et contrôle statique. Correction logistique à offset TWIN, normalisation TRAIN, pénalité ridge 0,003, intercept non pénalisé. Aucun réglage après observation.
- Cohorte Bitstamp strictement antérieure à 2022 : TRAIN 2017–19, MONITOR 2020–21 dans la convention du test des mèches. Lancer d’abord le précontrôle de minuit UTC. À partir du même hash logique de banque, exiger 1 092 observations TRAIN, 731 MONITOR et la correspondance des 731 cibles avec les clôtures indépendamment relues.
- Balanced accuracy totale et annuelle, changements bons et mauvais, borne inférieure 95 % du gain contre TWIN par bootstrap de blocs calendaires UTC contigus de 14 jours, 2 000 tirages, graine 28722 ; maximum 120 s CPU par exécution. Pour retenir une piste : battre TWIN et le témoin aléatoire dans chaque année, et borne strictement positive. Aucun résultat exploratoire ne confirme 60 % ni n’ouvre la réserve.
