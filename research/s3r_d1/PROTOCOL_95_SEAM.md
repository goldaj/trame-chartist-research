# D1-95 · SEAM : première heure versus reste du jour

Isoler, sur les cinq jours UTC clos, le rendement de la première heure (depuis la dernière clôture de la veille : pas un gap sans cotation). Diviser par la somme des amplitudes horaires du jour. Quatre champs : fraction signée le dernier jour, sa moyenne sur cinq jours, alignement signé avec le reste du jour, moyenne dudit alignement sur cinq jours. Alignement = fraction de l'heure × signe(mouvement sur les autres heures). Témoins : heure +1 et heure +12 à la place du repère, sinon mêmes calculs. TWIN seul troisième témoin.

Fixture : deux jours de même retour et amplitude totale avec inversion du signe à la couture ; unités et mutation future. 1 826 clôtures cibles 2017–21 Bitstamp, Ridge .1, seuil TWIN, cinq plis annuels croissants et embargo 20 j, test apparié mensuel 2 000 blocs (20261206), Brier et BA, 4/5 et borne .05/3. Aucun changement de cible ou de période réservée. Replay et publication des agrégats et du code seulement.
