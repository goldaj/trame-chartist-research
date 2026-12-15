# GRAM : huit désaccords récents ne veulent pas toujours dire huit jours récents

Dans une fixture de 240 jours, une règle apprend quelle alternative a raison avant un changement au jour 120. Les réponses entrent dans la file seulement après deux dates. Toutes les phases du déclencheur sont testées : à k = 16, les chiffres ci-dessous cumulent 16 variantes de phase, pas 56 erreurs dans une seule série.

| Un désaccord tous les… | Âge max de la plus vieille observation dans la règle à huit | Corrections / dégradations de la file, bon → mauvais | Même règle avec âge ≤60 j |
|---|---:|---:|---:|
| 4 jours | 32 j | 88 / 16 | 88 / 16 |
| 8 jours | 64 j | 56 / 32 | 0 / 0 |
| 16 jours | 128 j | 0 / 56 | 0 / 0 |

À k = 16, les événements sont suffisamment rares pour que la file complète ne devienne utilisable **qu’après** le retournement ; elle commence donc directement par s’appuyer sur l’ancien régime. Le garde-fou calendaire évite ces erreurs, mais il efface également du signal : dans le miroir mauvais → bon, il élimine les 40 corrections que la file à événements aurait saisies. Avec une cadence de quatre jours, le seul témoin des 60 derniers jours est même plus lent à désapprendre que la file : 32 dégradations contre 16. Ce n’est donc ni une règle universelle d’ajout de garde, ni une justification pour choisir 60 jours sur le marché.

Mieux représenter la mémoire du routeur : **nombre de cas, âge, changements de modèle et régime supposé doivent rester distingués**. Celui qui comptait seulement les huit désaccords [a effectivement décroché en 2021 dans un replay distinct](../20261215_valid_d1_disagreement_clock_router/REPORT.md), mais les fixtures ne prouvent pas que ce mécanisme explique l’année réelle ; elles fournissent un contre-exemple à vérifier.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [métriques](metrics.json), dont les cadences 1/2 jours et témoins fixes. Aucune mesure de marché ou lecture de réserve.
