# D1-300 ADSVINTAGE — taille du fichier incompatible avec le budget

[Protocole gelé](../../../research/s3r_d1/PROTOCOL_300_ADSVINTAGE.md) · [Outil](../../../research/token_grammar/adsvintage.py) · [Mesures](metrics.json)

L'unique demande à l'[archive officielle ADS All Vintages](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/ads) a dépassé le plafond de **8 Mio**, malgré la taille annoncée sur la page source. La lecture a été interrompue au premier octet au-delà du plafond : la taille réelle, le contenu et le format du corps n'ont pas été vérifiés. Aucun fichier de données n'a été conservé ; aucun second appel.

L'outil compte et lit les métadonnées ZIP/XLSX dans les limites fixées et n'ouvre aucune feuille. Quatre fixtures passent ; deux sorties identiques (seul le diagnostic réseau est rejoué à partir de la trace locale). Aucun millésime qualifié, aucune prédiction et aucun score BTC. TWIN reste le repère à 54,521 %, réserve fermée.

Suite distincte : chercher une archive officielle bornée ou vérifier si le serveur respecte une requête `Range` courte. Ne pas augmenter le plafond ni conclure qu'une date observée est une date de publication.
