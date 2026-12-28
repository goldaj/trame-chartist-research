# Relecture étendue 018 — rangs 341–360

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 19 historiques de marché et une qualification sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 341. [20261207_s3r_d1_periscope](../../../results/experiments/20261207_s3r_d1_periscope/REPORT.md): Énergie signe/absolue par moitié, contraste linéairement redondant avec deux champs : dimension nominale≠degrés indépendants.
- 342. [20261207_s3r_d1_permutone](../../../results/experiments/20261207_s3r_d1_permutone/REPORT.md): Répétitions de permutations de triplets disjoints, égalités sans lettre mais dénominateur fixe, marges et rotation meilleurs ; pas gain.
- 343. [20261207_s3r_d1_phasekey](../../../results/experiments/20261207_s3r_d1_phasekey/REPORT.md): PHASEKEY corrige CLOCKFACE rotation fixe dégénérée par rotation variable indépendante du prix ; normes conservées, produits entre observations différents. Candidat original toujours non validé.
- 344. [20261207_s3r_d1_phaselock](../../../results/experiments/20261207_s3r_d1_phaselock/REPORT.md): Alignement de phase gabarit et Brier, sans preuve de direction ni supériorité au fixe.
- 345. [20261207_s3r_d1_phasewall](../../../results/experiments/20261207_s3r_d1_phasewall/REPORT.md): Financement à cadence native et délai prudent, couverture non uniforme ; pas un carnet ni liquidation, pas de gain.
- 346. [20261207_s3r_d1_policymix](../../../results/experiments/20261207_s3r_d1_policymix/REPORT.md): Inflation/emploi : jointure disponible seulement à la dernière des deux publications, trous 2020, pas surprise économique ni effet causal.
- 347. [20261207_s3r_d1_productbank](../../../results/experiments/20261207_s3r_d1_productbank/REPORT.md): Produits explicites et colonnes dupliquées changent beaucoup de décisions : largeur nominale modifie pénalité Ridge, Brier≠direction.
- 348. [20261207_s3r_d1_quadshift](../../../results/experiments/20261207_s3r_d1_quadshift/REPORT.md): Interversion b/c échange termes et change seulement signe d'un champ, Ridge symétrique annule : témoin algébriquement redondant, pas réplication.
- 349. [20261207_s3r_d1_quantloss](../../../results/experiments/20261207_s3r_d1_quantloss/REPORT.md): Quantification avant/après diffère de compression réversible à précision identique ; décisions distinctes sans équivalence ni gain statistique.
- 350. [20261207_s3r_d1_quarry](../../../results/experiments/20261207_s3r_d1_quarry/REPORT.md): Sélection de coefficients stables par signe entièrement TRAIN mais pas de gain ; contrôles taille et récence.
- 351. [20261207_s3r_d1_queuewalk](../../../results/experiments/20261207_s3r_d1_queuewalk/REPORT.md): Activité transactions/bloc et frais/transaction, délai conventionnel non première publication ; aucun gain.
- 352. [20261207_s3r_d1_quilt](../../../results/experiments/20261207_s3r_d1_quilt/REPORT.md): Coutures rang prix/volume, pas flux initiateur, contrôles non dépassés robustement.
- 353. [20261207_s3r_d1_rankfall](../../../results/experiments/20261207_s3r_d1_rankfall/REPORT.md): Paires de rendements et renversement modifiant rangs signés à marges égales ; aucune attribution.
- 354. [20261207_s3r_d1_relayvolume](../../../results/experiments/20261207_s3r_d1_relayvolume/REPORT.md): Volume de veille même cadence et témoins frais/décalage, peu de capacité de correction effective ; pas gain.
- 355. [20261207_s3r_d1_repospan](../../../results/experiments/20261207_s3r_d1_repospan/REPORT.md): SOFR deux lignes avec quantiles non numériques, série rejetée selon protocole ; valeur manquante non zéro, aucune nouvelle acquisition.
- 356. [20261207_s3r_d1_restnote](../../../results/experiments/20261207_s3r_d1_restnote/REPORT.md): Reprise après mesure calme, définition spécifique prix et six heures, pas pause volume ni rythme d'événement ; témoin agité meilleur.
- 357. [20261207_s3r_d1_retrograde](../../../results/experiments/20261207_s3r_d1_retrograde/REPORT.md): Flèche du temps ordinale, témoin sans sens meilleur ; ne pas assimiler à réversibilité physique.
- 358. [20261207_s3r_d1_retuning](../../../results/experiments/20261207_s3r_d1_retuning/REPORT.md): Surprise de frais réseau à charge mesurée : appariement meilleur que frais seuls mais permutation/rotation non dépassée, délai non vintage.
- 359. [20261207_s3r_d1_rheostat](../../../results/experiments/20261207_s3r_d1_rheostat/REPORT.md): Contraste de variation et efficacité par fenêtre comparée à veille, témoins activité non modulée/décalée ; pas gain.
- 360. [20261207_s3r_d1_scaleecho](../../../results/experiments/20261207_s3r_d1_scaleecho/REPORT.md): Sommes multi-échelles vs énergie H1, même score agrégé que témoin amplitudes mais décisions différentes ; pas gain.

## Patterns utiles

- PHASEKEY a déjà réparé le témoin orthogonal CLOCKFACE par clé calendaire variable, sans valider le candidat. QUADSHIFT autre témoin seulement signe inversé, PERISCOPE contraste linéairement redondant. Ce sont des contrôles algébriques, pas des réplications indépendantes.
- PRODUCTBANK montre la différence entre duplication brute modifiant la pénalité implicite et duplication à échelle compensée (PATCHWORK). QUANTLOSS distingue quantification avec perte et compression réversible. SCALEECHO montre que deux scores identiques ne prouvent pas identité des décisions.
- QUARRY stabilité de signes de coefficients, RETUNING surprise à charge appariée, RESTNOTE et PHASELOCK ne suffisent pas à transporter une amélioration. Ne pas retoucher les seuils après score.
- POLICYMIX règle correctement l'arrivée selon la dernière publication et conserve les trous. REPOSPAN garde les valeurs non numériques comme absences ; pas de relance répétitive des archives ni assimilation de la garde au premier horaire public.
