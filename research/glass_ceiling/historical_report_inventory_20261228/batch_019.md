# Relecture étendue 019 — rangs 361–380

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 17 historiques de marché et trois qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 361. [20261207_s3r_d1_scalereversal](../../../results/experiments/20261207_s3r_d1_scalereversal/REPORT.md): Plus gros déplacement opposé au signe du bloc, témoin majorité et décalage, pas de gain ; antécédent retrait/discordance d'amplitude.
- 362. [20261207_s3r_d1_seam](../../../results/experiments/20261207_s3r_d1_seam/REPORT.md): Écarts entre clôture et ouverture vs corps séparés, couture non nulle n'implique pas trou marché ; témoin permutation plus fort.
- 363. [20261207_s3r_d1_selene](../../../results/experiments/20261207_s3r_d1_selene/REPORT.md): Horloge synodique moyenne plutôt que phases observées, témoins périodes civiles, pas effet astronomique établi.
- 364. [20261207_s3r_d1_semaphore](../../../results/experiments/20261207_s3r_d1_semaphore/REPORT.md): Mot de trois prévisions passées sans labels réalisés, répétition vs marges et historique retardé, pas de gain.
- 365. [20261207_s3r_d1_shadowlink](../../../results/experiments/20261207_s3r_d1_shadowlink/REPORT.md): Persistance mèches adjacentes, témoins retard et demi-corps, pas amélioration.
- 366. [20261207_s3r_d1_sieveflow](../../../results/experiments/20261207_s3r_d1_sieveflow/REPORT.md): Taille moyenne calculée sur la bougie, ne décrit pas tailles individuelles ; tri par volume/temps, pas gain. Binance historique non réutilisé.
- 367. [20261207_s3r_d1_skybridge](../../../results/experiments/20261207_s3r_d1_skybridge/REPORT.md): Graphe visibilité au-dessus/dessous, témoin réordonnant milieu à terminal et marges fixes ; pas gain.
- 368. [20261207_s3r_d1_slidecode](../../../results/experiments/20261207_s3r_d1_slidecode/REPORT.md): Rang par rapport aux mêmes heures des jours précédents, témoins toutes heures et retard meilleurs, pas de gain.
- 369. [20261207_s3r_d1_softedge](../../../results/experiments/20261207_s3r_d1_softedge/REPORT.md): Cible d'entraînement amortie selon amplitude, cible binaire de test inchangée, pas de gain ; pas de recalibration post hoc.
- 370. [20261207_s3r_d1_strain](../../../results/experiments/20261207_s3r_d1_strain/REPORT.md): Ratio mouvement/flux inter-marchés non impact d'ordre, témoins sans quotient et rotation meilleurs ; Brier non direction.
- 371. [20261207_s3r_d1_stratum](../../../results/experiments/20261207_s3r_d1_stratum/REPORT.md): Tri des jours par amplitude × volume tardif, permutations et amplitude seule meilleurs, pas gain.
- 372. [20261207_s3r_d1_surface](../../../results/experiments/20261207_s3r_d1_surface/REPORT.md): Grille fine temps/niveau reconstitue sommes compactes, mais pas niveaux originaux ; largeur ne prouve pas utilité.
- 373. [20261207_s3r_d1_tangent](../../../results/experiments/20261207_s3r_d1_tangent/REPORT.md): Pente médiane robuste aux pointes en fixture mais droite ordinaire meilleure descriptivement, pas de gain.
- 374. [20261207_s3r_d1_tapepair](../../../results/experiments/20261207_s3r_d1_tapepair/REPORT.md): Bitfinex/Binance blocs appariés minces, trou non remplacé, absence d'horodatage de réception ; aucun fit ni réutilisation.
- 375. [20261207_s3r_d1_tapespring](../../../results/experiments/20261207_s3r_d1_tapespring/REPORT.md): Deux blocs supplémentaires concordance descriptive, heures non indépendantes et couverture insuffisante ; pause d'acquisition, aucun fit.
- 376. [20261207_s3r_d1_tapewinter](../../../results/experiments/20261207_s3r_d1_tapewinter/REPORT.md): Blocs historiques hiver, marge d'une seconde n'établit pas réception, trous conservés, pas de modèle ; aucune nouvelle collecte.
- 377. [20261207_s3r_d1_tollgate](../../../results/experiments/20261207_s3r_d1_tollgate/REPORT.md): Ratio frais réseau Coin Metrics/volume Bitstamp n'est ni part de marché ni coût par transaction ; garde conventionnelle, témoins meilleurs, droits historiques non réétablis.
- 378. [20261207_s3r_d1_tradeprint](../../../results/experiments/20261207_s3r_d1_tradeprint/REPORT.md): Taille moyenne volume/nombre Binance, mêmes comparateurs volume/nombre meilleurs et peu de bascules ; pas distribution ni numéraire commun.
- 379. [20261207_s3r_d1_tremor](../../../results/experiments/20261207_s3r_d1_tremor/REPORT.md): Vibration vs corde et rotation : fixture distincte sans gain ; trop peu de bascules pour cible historique.
- 380. [20261207_s3r_d1_triscope](../../../results/experiments/20261207_s3r_d1_triscope/REPORT.md): Fusion H1/D1/W1 de ratios, témoin duplication exact, H1+W1 meilleur ajout descriptif mais sous référence ; pas de promotion.

## Patterns utiles

- SCALEREVERSAL antécédent des discordances du plus gros mouvement, SEAM antécédent des coutures ouverture/corps, SEMAPHORE combine avis prévisionnels réellement passés sans résultats. Vérifier les contrôles correspondants avant toute nouvelle version.
- SURFACE/TRISCOPE : finesse et multirésolution ne prouvent pas nouveau signal. Témoin duplication exact dans TRISCOPE. SOFTEDGE compare supervision modifiée uniquement en TRAIN, sans changer l'événement évalué.
- SIEVEFLOW/TRADEPRINT/STRAIN distinguent agrégats, taille moyenne et effet d'un ordre individuel. Pas d'interprétation microstructurale au-delà des données, pas de réutilisation historique Binance ou Coin Metrics.
- TAPEPAIR/TAPESPRING/TAPEWINTER : concordance de quelques heures n'établit pas avance, réception ni indépendance. Les auteurs avaient arrêté les acquisitions faute de couverture suffisante ; ne pas relancer. SELENE approximation calendaire et non observation astronomique.
