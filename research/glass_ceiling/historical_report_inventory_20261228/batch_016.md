# Relecture étendue 016 — rangs 301–320

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports intégralement lus, SHA conformes, 12 historiques de marché et huit qualifications sans backtest. Aucun score ancien reproduit, ni acquisition ni réserve.

- 301. [20261207_s3r_d1_heatband](../../../results/experiments/20261207_s3r_d1_heatband/REPORT.md): Chocs après accalmie, témoin sans condition calme meilleur ; fréquence et amplitude ne confirment pas gain.
- 302. [20261207_s3r_d1_hourglass](../../../results/experiments/20261207_s3r_d1_hourglass/REPORT.md): Migration de masse d'amplitude entre sessions et sens, témoins signes seuls/intercalage plus forts ; pas de gain.
- 303. [20261207_s3r_d1_impactrank](../../../results/experiments/20261207_s3r_d1_impactrank/REPORT.md): Appariement rang volume/rendement distingué à marges égales ; prix et volume même barre, pas impact causal ni gain.
- 304. [20261207_s3r_d1_isobars](../../../results/experiments/20261207_s3r_d1_isobars/REPORT.md): Tranches de masse approchée égale, contribution fractionnaire intrabar interpolée et non observée ; pas de gain.
- 305. [20261207_s3r_d1_jobrevision](../../../results/experiments/20261207_s3r_d1_jobrevision/REPORT.md): Révision emploi BLS recoupe variation initiale du même mois, ne pas confondre révision et nouvelle observation ; heure d'embargo non diffusion effective.
- 306. [20261207_s3r_d1_kite](../../../results/experiments/20261207_s3r_d1_kite/REPORT.md): Transitions direction-volume vs seules marges et parité, syntaxe distincte mais marges meilleures.
- 307. [20261207_s3r_d1_krakenblock](../../../results/experiments/20261207_s3r_d1_krakenblock/REPORT.md): Pagination Kraken inclusive à la frontière : protocole initial rejette recouvrement, aucun bloc qualifié ; ne pas relancer.
- 308. [20261207_s3r_d1_krakencost](../../../results/experiments/20261207_s3r_d1_krakencost/REPORT.md): Coût de couverture en pages, page pleine non bloc complet ; pas de collecte ni fit, ne pas rogner la cible.
- 309. [20261207_s3r_d1_krakenpage](../../../results/experiments/20261207_s3r_d1_krakenpage/REPORT.md): Pilote Kraken page unique pleine, historique complet non qualifié ; pas d'inférence sur signe ni nouvelle acquisition.
- 310. [20261207_s3r_d1_ladder](../../../results/experiments/20261207_s3r_d1_ladder/REPORT.md): Sous-suites monotones non contiguës, permutations intérieures, fréquences adjacentes ; aucune attribution à ordre.
- 311. [20261207_s3r_d1_landmark](../../../results/experiments/20261207_s3r_d1_landmark/REPORT.md): Séjour après franchissement seuils fixés avant origine, témoin FIRSTPASS recalculé distinct du repère ; pas de gain.
- 312. [20261207_s3r_d1_latch](../../../results/experiments/20261207_s3r_d1_latch/REPORT.md): Mémoire de dernière excursion à prix final identique, journée entièrement clôturée ; pas gain.
- 313. [20261207_s3r_d1_lattice](../../../results/experiments/20261207_s3r_d1_lattice/REPORT.md): Compression de riches extensions : grande variance conservée ne garantit pas direction ni supériorité au témoin aléatoire.
- 314. [20261207_s3r_d1_leadswap](../../../results/experiments/20261207_s3r_d1_leadswap/REPORT.md): Avance/retard Bitstamp/Binance comparé en rapports et rotation, aucune preuve d'avance intrahoraire ; historique Binance non réutilisé.
- 315. [20261207_s3r_d1_loopspool](../../../results/experiments/20261207_s3r_d1_loopspool/REPORT.md): Aire prix-activité et amplitude, peu de bascules et témoin rotation non dépassé.
- 316. [20261207_s3r_d1_m2calendar](../../../results/experiments/20261207_s3r_d1_m2calendar/REPORT.md): Index H.6 dynamique, absence de liens statiques ne signifie pas absence archive ; aucun marché.
- 317. [20261207_s3r_d1_m2firstlot](../../../results/experiments/20261207_s3r_d1_m2firstlot/REPORT.md): Trois éditions hebdomadaires, révisions mêmes mois et absence du mois suivant ; publications non indépendantes, pas de fit.
- 318. [20261207_s3r_d1_m2manifest](../../../results/experiments/20261207_s3r_d1_m2manifest/REPORT.md): Calendrier H.6 : fréquence change en 2021, éditions hebdomadaires non assimilables à nouvelles observations mensuelles ; qualification seulement.
- 319. [20261207_s3r_d1_m2seam](../../../results/experiments/20261207_s3r_d1_m2seam/REPORT.md): Rupture définition M1 distincte de M2 et révisions de millésime ; première édition mensuelle ne date pas la première valeur ; qualification seulement.
- 320. [20261207_s3r_d1_macrocross](../../../results/experiments/20261207_s3r_d1_macrocross/REPORT.md): Interactions dollar/VIX sur dates communes et garde D+10, pas de millésime certifié ni gain.

## Patterns utiles

- KITE/LADDER/LANDMARK/LATCH : différentes syntaxes distinguent des trajectoires à marges ou terminal égaux sans garantir de gain. IMPACTRANK ne prouve pas l'impact causal ; ISOBARS fractionne une quantité par interpolation, non à partir de transactions observées.
- LATTICE sépare variance reconstruite, gain de direction et performance face à une projection aléatoire. HEATBAND/HOURGLASS illustrent les témoins simples plus forts.
- JOBREVISION/M2FIRSTLOT/M2MANIFEST/M2SEAM : une édition n'est pas une nouvelle observation ; la rupture de définition ne doit pas devenir un rendement réalisé. Une garde horaire n'est pas une première mise à disposition.
- KRAKENBLOCK/PAGE/COST documentent précisément le coût et la frontière inclusive des pages ; ne pas reprendre d'acquisitions répétitives. LEADSWAP ne prouve pas de leadership intrahoraire et la source Binance reste historique uniquement.
