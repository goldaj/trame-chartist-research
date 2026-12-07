# H1-296 DRYADMAP : un corpus plus large, pas encore un signal causal

[Protocole documentaire](../../../research/s3r_exotic/PROTOCOL_296_DRYADMAP.md) à `d0fc6a16d3f8e5dc8032b221322ee27f054b7533`. Aucun fichier de marché téléchargé ni entraînement.

| Source primaire | Observations | Décision |
|---|---|---|
| [Aisot Bitstamp BTC/USD](https://huggingface.co/datasets/AisotTechnologies/aisot_btc_lob_trades) | Quatre mois 2018, snapshots par minute, mais 16,4 Go affichés, demande de compte et de coordonnées, avis de non-dissémination. | Ne pas demander l’accès automatiquement ni contourner la restriction. |
| [Dryad, Hautsch–Scheuch–Voigt](https://doi.org/10.5061/dryad.q2bvq83rn) | Snapshots par minute 2018–19 ; base annoncée 27,41 Go, meilleurs prix 533,94 Mo sans taille annoncée pour ces quotes. La fiche décrit 25 niveaux dans le texte et 20 dans le schéma. | Pas de téléchargement massif. Chercher un extrait officiel documenté et vérifier le temps de réception ; ne pas assimiler meilleure quote et profondeur. |
| [Dérivés du même dépôt](https://datadryad.org/dataset/doi:10.5061/dryad.q2bvq83rn) | Latences horaires 522,76 Ko, flux et soldes horaires 6,19 Mo. | Séparer flux et latence ; qualifier la génération avant un petit lot. Pas de jointure de la table de régression prête à l’emploi. |

## Risque mesurable dans le pipeline de réplication

Dans [le code d’agrégation des auteurs](https://github.com/voigtstefan/building_trust_takes_time/blob/main/3_construct_hourly_exchange_pair_regression_sample.R), blob `a8e8215d9e4730764afc599e3e6cc68c985c70d7`, la clé des soldes est diminuée d’un jour avant la jointure. Sous la convention naturelle timestamp = date de la mesure, une ligne marquée mardi serait ainsi associée aux observations du lundi ; ce n’est donc pas une disponibilité établie. La même table standardise deux champs de latence sans sous-ensemble chronologique explicite. Le [script de collecte Glassnode](https://github.com/voigtstefan/building_trust_takes_time/blob/main/0_scrap_glassnode_data.R), blob `e1a9f37ba0d8b0a3882ea2a4e4111eec3340b565`, utilise des flux horaires et un solde quotidien d’ancrage, sans conserver ici un horodatage de publication ou une version historique des étiquettes. N’utiliser ni ces soldes décalés ni la régression dérivée comme variables de prévision. Pour la latence mesurée, vérifier notamment si l'heure groupe les confirmations ou les annonces ; une durée n’est connue qu'à la confirmation.

Prochain test utile : une lecture documentaire des définitions temporelles et un échantillon de métadonnées publiques, puis seulement si admissible une petite série brute et un témoin de retard. La taille et la couverture sont des indications de la fiche, non des mesures locales. Aucun score, aucune ouverture de réserve.
