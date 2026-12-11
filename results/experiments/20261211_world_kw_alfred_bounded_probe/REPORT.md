# WORLD · Sonde ALFRED Kim–Wright bornée

Suite à [la qualification de l’archive](../20261211_world_kw_alfred_archive_start/REPORT.md). Trois GET seulement, arrêt à 9 secondes chacun. Série THREEFYTP10, dates d’observation bornées au 20–26 mai 2016, vintages 27 mai, 7 juin et 1er décembre de 2016. Toute sortie avec des dates hors bounds serait rejetée avant usage. Résultat : trois expirations, aucun octet CSV, pas de hash ni constat de variation. Ce résultat décrit la route depuis ce cloud, pas une absence d’archive.

`curl --fail --location --silent --show-error --max-time 9 'https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=THREEFYTP10&cosd=2016-05-20&coed=2016-05-26&vintage_date=2016-05-27'` (changer uniquement la date du vintage pour les deux autres). Pas de nouvelle série, pas de score. Laisser en qualification jusqu’à une route indépendante, pas de répétition automatique de ces mêmes URL. Réserve fermée.
