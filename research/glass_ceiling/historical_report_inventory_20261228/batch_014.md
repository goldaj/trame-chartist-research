# Relecture étendue 014 — rangs 261–280

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 17 historiques de marché et trois qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 261. [20261207_s3r_d1_cipher](../../../results/experiments/20261207_s3r_d1_cipher/REPORT.md): Surprise de transition sur fenêtre historique séparée de la journée lue, contrôle unigramme et ordre permuté ; pas de gain.
- 262. [20261207_s3r_d1_clockface](../../../results/experiments/20261207_s3r_d1_clockface/REPORT.md): Rotation fixe des couples sinus/cosinus orthogonale, invariance de Ridge isotrope, témoin dégénéré vérifié ; déphasage variable serait distinct.
- 263. [20261207_s3r_d1_closeimprint](../../../results/experiments/20261207_s3r_d1_closeimprint/REPORT.md): Profil des dernières minutes versus fenêtres antérieures de longueur égale avec concordance M1/H1 ; pas de gain.
- 264. [20261207_s3r_d1_coastline](../../../results/experiments/20261207_s3r_d1_coastline/REPORT.md): Traversées et âge aux quartiles de la veille : fixture initialement invariante corrigée avant fit, pas de gain.
- 265. [20261207_s3r_d1_conductor](../../../results/experiments/20261207_s3r_d1_conductor/REPORT.md): Erreurs H1 effectivement résolues avant origine D1, couverture d'activation distincte des bascules ; pas de gain, horizons non indépendants.
- 266. [20261207_s3r_d1_counterleg](../../../results/experiments/20261207_s3r_d1_counterleg/REPORT.md): ETH/USD synthétique par multiplication de deux jambes, non coté directement ; opposition au ratio ETH/BTC distincte, pas de gain. Binance historique non réutilisé.
- 267. [20261207_s3r_d1_cpistate](../../../results/experiments/20261207_s3r_d1_cpistate/REPORT.md): Accélération CPI et contexte BTC : support étendu mais peu de décisions changées, pas de gain ; pas de consensus.
- 268. [20261207_s3r_d1_cpiwindow](../../../results/experiments/20261207_s3r_d1_cpiwindow/REPORT.md): Trajectoire après annonce CPI, horaire conventionnel non prouvé, témoins retardés ; faible activation décisionnelle, pas de gain.
- 269. [20261207_s3r_d1_daymosaic](../../../results/experiments/20261207_s3r_d1_daymosaic/REPORT.md): Carte haute résolution vs grossière et parités : plus de cellules ne conserve pas davantage de signal directionnel.
- 270. [20261207_s3r_d1_daystencil](../../../results/experiments/20261207_s3r_d1_daystencil/REPORT.md): Couloirs de jours précédents alignés géométriquement sans avantage directionnel ; témoins marges et rotation.
- 271. [20261207_s3r_d1_diaphrase](../../../results/experiments/20261207_s3r_d1_diaphrase/REPORT.md): Plan factoriel frontières fixes/adaptatives × ridge/mélange par rupture ; pas d'interaction attribuable, événement futur auxiliaire TRAIN seulement.
- 272. [20261207_s3r_d1_dither](../../../results/experiments/20261207_s3r_d1_dither/REPORT.md): Bruit partagé des prix et bruit indépendant des rendements distingués en fixture mais décisions identiques ; probabilités différentes.
- 273. [20261207_s3r_d1_dollarweek](../../../results/experiments/20261207_s3r_d1_dollarweek/REPORT.md): Dollar hebdomadaire FRED et cadence H.10, millésimes non établis et horizons non indépendants, pas de gain.
- 274. [20261207_s3r_d1_dovetail](../../../results/experiments/20261207_s3r_d1_dovetail/REPORT.md): Volume entier affecté à clôture horaire et non aux niveaux des transactions ; témoin uniforme meilleur descriptivement.
- 275. [20261207_s3r_d1_dstbridge](../../../results/experiments/20261207_s3r_d1_dstbridge/REPORT.md): Horloges civiles Londres/NY vs UTC été/hiver ; ni horaires boursiers ni effet directionnel confirmé.
- 276. [20261207_s3r_d1_dualdict](../../../results/experiments/20261207_s3r_d1_dualdict/REPORT.md): Dictionnaire de phrases nouvelles prix/volume : frontière différente mais permutation du volume et inventaire simple non dépassés.
- 277. [20261207_s3r_d1_dyckwalk](../../../results/experiments/20261207_s3r_d1_dyckwalk/REPORT.md): Retours à zéro sur chemin des signes, morceaux ouverts, témoin ordre tourné meilleur ; pas de gain.
- 278. [20261207_s3r_d1_ecbcalendar](../../../results/experiments/20261207_s3r_d1_ecbcalendar/REPORT.md): Calendrier BCE : page ancienne réécrite après amendement, date URL ne garantit pas millésime ; pas de fit.
- 279. [20261207_s3r_d1_ecbstress](../../../results/experiments/20261207_s3r_d1_ecbstress/REPORT.md): Décisions BCE 2020 et urgence séparée ; taux manquant non imputé, enveloppe PEPP distincte des achats effectifs ; retard simulé non preuve.
- 280. [20261207_s3r_d1_ecbtaper18](../../../results/experiments/20261207_s3r_d1_ecbtaper18/REPORT.md): Annonce conditionnelle du taper BCE, confirmation et rythme déclaré en cours distincts ; taux inchangés ne captent pas achats nets, pas de marché.

## Patterns utiles

- CLOCKFACE donne un contre-exemple formel aux témoins de rotation fixe : si la pénalité isotrope est invariante par rotation, le modèle est le même. DITHER donne un autre type d'alias : des probabilités qui changent mais pas les décisions.
- DAYMOSAIC/DAYSTENCIL/DUALDICT : représentation ou frontières distinctes, mais contrôles de contenu et de capacité nécessaires. DIAPHRASE a déjà testé séparément l'effet de la coupe et du mélange, sans interaction crédible ; ne pas reproduire.
- CONDUCTOR fait déjà le transfert des erreurs H1 résolues vers J1. Le nombre d'origines couvertes et la masse de décisions modifiées sont différents ; mêmes observations ne constituent pas une validation indépendante.
- ECBCALENDAR confirme qu'une URL d'époque peut conserver une date modifiée postérieurement. ECBSTRESS/ECBTAPER18 séparent événement, état, annonce conditionnelle, décision et mise en œuvre. Aucune nouvelle collecte ni assimilation d'une garde simulée à une réception historique.
