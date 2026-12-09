# H1-811 INSURANCECLOCK · Le solde à minuit ne se lit pas à minuit
 
Le [billet BitMEX du 22 mars 2020](https://www.bitmex.com/blog/bitmex-insurance-fund-your-questions-answered) distingue les dates de graphique libellées **00 h UTC** du relevé public annoncé à **13 h 01 UTC**. Sur une grille horaire, une publication attestée à 13 h 01 ne deviendrait admissible qu’à **14 h**, pas à l’ouverture du jour. Le lien entre date de valeur d’une ligne API, date de publication et première réception n’est pas recoupé : **ne pas joindre à la date du graphique**.
 
L’épisode documenté illustre une baisse réalisée de **6,9 % du pic** du fonds, masquable par un relevé de fin de journée. Un solde en bitcoin mesure la marge disponible pour absorber des liquidations, pas leur volume ni leur impact sur le BTC/USD. Deux chemins synthétiques peuvent fermer au même solde avec des minima différents.
 
Les deux requêtes fixées vers l’[API publique](https://docs.bitmex.com/api-explorer/get-insurances) ont renvoyé **403**. Aucun relevé quotidien brut vérifié, aucune preuve de disponibilité intrahoraire ou de couverture du témoin. Le graphique intrajournalier publié après l’épisode ne peut pas servir de variable d’époque. Pas de contournement ni de nouvelle tentative ; pas de BTC/USD lu, aucun score, réserve fermée, aucun ordre.
 
[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Calcul](audit.mjs) : `node audit.mjs`, deux sorties identiques.
