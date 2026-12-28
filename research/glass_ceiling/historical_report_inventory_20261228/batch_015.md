# Relecture étendue 015 — rangs 281–300

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 15 historiques de marché et cinq qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 281. [20261207_s3r_d1_ensemblewall](../../../results/experiments/20261207_s3r_d1_ensemblewall/REPORT.md): Financement comme arbitre du désaccord : couverture théorique bien supérieure aux bascules utiles, réparations et dégradations proches ; pas de gain établi.
- 282. [20261207_s3r_d1_erasehour](../../../results/experiments/20261207_s3r_d1_erasehour/REPORT.md): Fragilité par omission d'une heure : signature complète et témoin simple, ordre des omissions sans avantage.
- 283. [20261207_s3r_d1_errorcarry](../../../results/experiments/20261207_s3r_d1_errorcarry/REPORT.md): Quantification avec report du résidu d'arrondi conserve certains petits déplacements, mais arrondi simple au moins aussi bon ; nom de travail DITHER distinct du bruit partagé.
- 284. [20261207_s3r_d1_ethphase](../../../results/experiments/20261207_s3r_d1_ethphase/REPORT.md): Couplage ETH/BTC et BTC/USD : témoin sans couplage meilleur, peu de bascules ; archives Binance historiques non réutilisées.
- 285. [20261207_s3r_d1_ethsupply](../../../results/experiments/20261207_s3r_d1_ethsupply/REPORT.md): Endpoint Ethereum refuse historique ancien, aucun accès d'état ni série qualifiée ; distinguer date bloc et première publication, ne pas relancer cette route.
- 286. [20261207_s3r_d1_feartwist](../../../results/experiments/20261207_s3r_d1_feartwist/REPORT.md): Pente de volatilité implicite et retournement, délai conventionnel non vintage ; contrôle décalé meilleur, pas de gain.
- 287. [20261207_s3r_d1_fedday](../../../results/experiments/20261207_s3r_d1_fedday/REPORT.md): Réaction à annonce Fed décroissante, fenêtre après heure conventionnelle, horaires réels non tous vérifiés, pas de gain.
- 288. [20261207_s3r_d1_fedsheetshock](../../../results/experiments/20261207_s3r_d1_fedsheetshock/REPORT.md): Qualification H.4.1 : rupture format en crise, paires contiguës seulement, bilans et composantes non indépendants ; pas de fit.
- 289. [20261207_s3r_d1_feedback](../../../results/experiments/20261207_s3r_d1_feedback/REPORT.md): Mémoire des résidus signés des prévisions résolues, aux deux côtés du prior ; pas de gain et témoin retardé nécessaire.
- 290. [20261207_s3r_d1_fermata](../../../results/experiments/20261207_s3r_d1_fermata/REPORT.md): Pause prix-volume avec confirmation après la pause, prix seul aussi bon ; pas de gain.
- 291. [20261207_s3r_d1_fiatweather](../../../results/experiments/20261207_s3r_d1_fiatweather/REPORT.md): Dollar large Fed et inverse EUR/USD avec délai conventionnel, interactions dégradent, pas de décomposition ni millésime confirmé.
- 292. [20261207_s3r_d1_firstpeak](../../../results/experiments/20261207_s3r_d1_firstpeak/REPORT.md): Ordre des extrêmes avec permutation préservant extrémités, départ médian change les étiquettes sans réentraînement ; aucun gain, ne pas mélanger cibles.
- 293. [20261207_s3r_d1_fog](../../../results/experiments/20261207_s3r_d1_fog/REPORT.md): Demi-vie et fenêtre fixe comparées sur mêmes informations, historique uniforme meilleur descriptivement.
- 294. [20261207_s3r_d1_footclock](../../../results/experiments/20261207_s3r_d1_footclock/REPORT.md): Archives CFTC : pied et contrat vérifiés, contenu d'une URL daté différemment, édition postérieure à 2021 exclue ; ni minute ni millésime prouvés.
- 295. [20261207_s3r_d1_footclock20a](../../../results/experiments/20261207_s3r_d1_footclock20a/REPORT.md): Qualification CFTC premier semestre 2020, erreur réseau conservée comme trou et non interpolée, date pied non horodatage initial ; aucun fit.
- 296. [20261207_s3r_d1_footclock21b](../../../results/experiments/20261207_s3r_d1_footclock21b/REPORT.md): Qualification séquentielle CFTC, exclusion édition 2022 et manquants préservés, rapport≠jour de marché ; aucun fit.
- 297. [20261207_s3r_d1_fouriermap](../../../results/experiments/20261207_s3r_d1_fouriermap/REPORT.md): Base Fourier non linéaire vs mêmes projections et entrées : nombre de colonnes ne garantit pas capacité ou pénalisation identiques.
- 298. [20261207_s3r_d1_fundingecho](../../../results/experiments/20261207_s3r_d1_fundingecho/REPORT.md): Financement réglé et prime du dérivé Binance, marge horaire et numéraire distinct ; pas de gain. Source historique non réutilisée.
- 299. [20261207_s3r_d1_fxbridge](../../../results/experiments/20261207_s3r_d1_fxbridge/REPORT.md): FX de midi New York utilisé pour conversion quotidienne, garde conventionnelle ; ni cotation de clôture UTC ni vintage garanti, pas de gain.
- 300. [20261207_s3r_d1_haarloom](../../../results/experiments/20261207_s3r_d1_haarloom/REPORT.md): Détails Haar signés vs amplitudes et parité, témoin amplitude nominalement mieux sans test principal ; aucune promotion.

## Patterns utiles

- ERASEHOUR et ERRORCARRY montrent que robustesse du code à une omission et représentation des résidus d'arrondi sont déjà explorées. Le rayon exact calculé aujourd'hui porte sur la table TRAIN, pas sur l'effacement d'une heure d'entrée.
- ENSEMBLEWALL/FEEDBACK/FOG : corrections et pondérations récentes ne suffisent pas sans amélioration attribuable. FOURIERMAP/HAARLOOM séparent représentation, nombre de paramètres et pénalité effective.
- FIRSTPEAK démontre le danger de changer les marques de la cible : une mesure avec étiquettes différentes n'est pas comparable à une amélioration sur cible fixe.
- CFTC/ETHSUPPLY/H.4.1 : URL, date de pied ou de bloc ne démontrent ni première réception ni stabilité des éditions. Préserver les trous et ne pas reprendre d'acquisitions répétitives. FXBRIDGE et FEARTWIST illustrent taux de référence/retard conventionnel plutôt que prix synchronisé ou millésime certifié.
