# Relecture étendue 020 — rangs 381–400

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 15 historiques de marché et cinq qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 381. [20261207_s3r_d1_tropical](../../../results/experiments/20261207_s3r_d1_tropical/REPORT.md): Max-plus du segment directionnel pénalisé en longueur, mêmes marges et ordre différent en fixture, pas de gain.
- 382. [20261207_s3r_d1_twinshore](../../../results/experiments/20261207_s3r_d1_twinshore/REPORT.md): Distributions hausse/baisse, centres signés et chevauchement, témoin réordonné meilleur ; pas de sélection après score.
- 383. [20261207_s3r_d1_twopress](../../../results/experiments/20261207_s3r_d1_twopress/REPORT.md): Stress macro et chaîne séparés, fusion/interactions inférieures ; ne pas assimiler aux autres actifs, données anciennes décalées.
- 384. [20261207_s3r_d1_twosidesource](../../../results/experiments/20261207_s3r_d1_twosidesource/REPORT.md): Minute de transactions signées Bitfinex, timestamps égaux et identifiants vérifiés, pas d'exhaustivité externe ni fit ; numéraires distincts, pas reprise.
- 385. [20261207_s3r_d1_twoworlds](../../../results/experiments/20261207_s3r_d1_twoworlds/REPORT.md): Calibration de confiance selon côté de volatilité, témoin sans état distingue simple calibration, aucun gain.
- 386. [20261207_s3r_d1_viewdrift](../../../results/experiments/20261207_s3r_d1_viewdrift/REPORT.md): Vues Wikimedia FR/EN retardées, agrégats rétrospectifs et délai non millésime ; pas d'effet établi.
- 387. [20261207_s3r_d1_vowels](../../../results/experiments/20261207_s3r_d1_vowels/REPORT.md): Écart direction/amplitude et produit, phase décalée meilleure, Brier non direction.
- 388. [20261207_s3r_d1_wakemeter](../../../results/experiments/20261207_s3r_d1_wakemeter/REPORT.md): Mémoire d'erreurs observées, respect du retard et lacune, témoin non signé Brier meilleur, pas direction.
- 389. [20261207_s3r_d1_watershed](../../../results/experiments/20261207_s3r_d1_watershed/REPORT.md): Topographie de bassin, voisinage dépend de résolution, pas carnet ni cause ; témoin simple meilleur.
- 390. [20261207_s3r_d1_winding](../../../results/experiments/20261207_s3r_d1_winding/REPORT.md): Tour prix-volume vs aire, dispersion non appariée, peu de bascules ; pas gain.
- 391. [20261207_s3r_d1_zigday](../../../results/experiments/20261207_s3r_d1_zigday/REPORT.md): Couverture lexicale sur formes retirées du TRAIN correcteur, mais direction moins bonne ; pas test chronologique indépendant ni deux horizons indépendants.
- 392. [20261207_s3r_d1_zugpause](../../../results/experiments/20261207_s3r_d1_zugpause/REPORT.md): Pauses des deux signes, témoins conservent accents et changent phrasé ; fixture initiale dégénérée corrigée avant fit, pas gain.
- 393. [20261207_s3r_exotic_ambigut](../../../results/experiments/20261207_s3r_exotic_ambigut/REPORT.md): Première/dernière limite sur mot déjà observable, moyenne de deux décodeurs, témoin transporté conserve durée ; ambiguïté sans gain.
- 394. [20261207_s3r_exotic_annulus](../../../results/experiments/20261207_s3r_exotic_annulus/REPORT.md): Résidus résolus autour d'une cellule et voisinage permuté, pas avantage ; embargo et partitions conservés.
- 395. [20261207_s3r_exotic_arcbend](../../../results/experiments/20261207_s3r_exotic_arcbend/REPORT.md): Transfert ARCBEND sans réglage de J1 à H1, pas de gain ni collecte.
- 396. [20261207_s3r_exotic_archipelago](../../../results/experiments/20261207_s3r_exotic_archipelago/REPORT.md): Repères non recouvrants denses près origine, même début/fin, normalisation racine durée conventionnelle ; pas gain.
- 397. [20261207_s3r_exotic_arrivalfix](../../../results/experiments/20261207_s3r_exotic_arrivalfix/REPORT.md): Journaux observateurs blocs : profondeur incluant le bloc ou six successeurs distincte, heure arrondie différente, pas première réception mondiale ni fit.
- 398. [20261207_s3r_exotic_arrivalspan](../../../results/experiments/20261207_s3r_exotic_arrivalspan/REPORT.md): Couverture bornée journal de blocs, trous et plus longue séquence ne sont ni indépendance ni choix après score ; pas marché.
- 399. [20261207_s3r_exotic_attentionpair](../../../results/experiments/20261207_s3r_exotic_attentionpair/REPORT.md): Wikimedia format deux articles, vues pas personnes uniques/prix/sentiment, aucune heure historique de disponibilité ni fit.
- 400. [20261207_s3r_exotic_attentiontape](../../../results/experiments/20261207_s3r_exotic_attentiontape/REPORT.md): Wikimedia couverture longue diffère fort du pilote, ratio non constant et date de consultation non disponibilité ; aucune acquisition nouvelle.

## Patterns utiles

- ZIGDAY est un résultat important sur le plafond : une grammaire de types couvre les formes inédites, mais le gain lexical n'est pas un gain de direction ; le sous-groupe n'est pas test indépendant. AMBIGUT avait déjà moyenné deux lectures concurrentes sans gain, à frontières transportées.
- TWOPRESS mélange ancien macro/chaîne sans apporter de gain, TWOWORLDS distingue calibration simple et interaction, WAKEMETER supervision résolue non suffisante. TROPICAL et TWINSHORE ont témoins de contenu et ordre plus informatifs que marges seules.
- ARRIVALFIX : convention de profondeur et disponibilité observée sont distinctes ; ARRIVALSPAN couverture tronquée et trous explicites sans première réception globale. ATTENTIONPAIR/TAPE montre que la petite période de qualification n'est pas représentative du ratio long. VIEWDRIFT confirme absence de gain du simple retard conventionnel. Aucune reprise d'acquisition.
- Les rapports H1 commencent dans ce segment, ne pas confondre transfert H1/J1 et validations indépendantes.
