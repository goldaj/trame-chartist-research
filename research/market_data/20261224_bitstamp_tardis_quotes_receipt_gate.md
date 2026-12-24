# H+1 — Qualification d'une mesure de liquidité horodatée à la réception

**24 décembre 2026 — audit documentaire et protocole avant acquisition. Aucun score.** Réserve 2022–2026 fermée. Cible inchangée : Bitstamp BTC/USD, prochaine heure UTC.

## Nouvelle hypothèse

La liquidité du meilleur bid/ask (écart relatif et déséquilibre des tailles) contient éventuellement une information distincte du prix/volume des bougies. Elle doit être disponible avant l'origine, pas après. Les essais de flux signé et de résidu inter-places ont déjà échoué à battre CUT sur leurs lots; la simple répétition de ces entrées n'est pas justifiée. Le rapprochement Kraken/Tardis publié le 13 décembre concernait les exécutions, pas cette sonde sur les cotations Bitstamp.

## Source et limites

- [Documentation Bitstamp Tardis](https://docs.tardis.dev/historical-data-details/bitstamp) : historique annoncé à partir du 30 mars 2019, échantillon BTCUSD quotes du 1er juillet 2019. Premier jour de chaque mois gratuit sans clé.
- [Documentation des CSV](https://docs.tardis.dev/downloadable-csv-files) : journal de messages WebSocket, dates de fichiers selon l'arrivée chez le collecteur, ordre de capture préservé; un fichier historique publié le lendemain n'est pas en lui-même un signal disponible la veille. Le champ de réception constitue une approximation de disponibilité chez ce collecteur, non une preuve de réception par un autre agent. Ne pas traiter les heures de premier jour comme échantillons aléatoires de tout le mois. Droits de redistribution non qualifiés : ne publier aucun enregistrement brut.
- [Kraken OHLCVT](https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data) : l'archive complète actuelle inclut 2022–26; les incréments listés sont 2026. Ne pas télécharger. La qualification Kraken déjà documentée le 19 décembre n'est pas à refaire.

## Porte d'entrée figée

Une seule journée exploratoire : 2019-07-01 UTC, paire BTCUSD, type quotes. Un seul fichier public documenté, sans authentification ni contournement; aucune donnée à partir de 2022. Limites: 20 Mio transférés au plus, 40 s acquisition, 1 thread, 60 s au calcul. Si taille, accès, intégrité gzip ou schéma invalide: arrêt, publier motif, pas de changement de date opportuniste. SHA256 des octets conservés, lignes brutes non publiées.

Vérifier colonnes, symboles, monotonie du champ local_timestamp par ordre des lignes, bornes du jour UTC et nombre de cotations invalides (prix ou tailles non positifs, bid supérieur à ask), et nombre de clôtures horaires possédant une dernière cotation admissible reçue strictement avant l'origine (âge <= 60 s). Comparer, uniquement en agrégat, au témoin utilisant l'horloge de l'exchange; compter les origines où le choix du message diffère et celles où le timestamp d'échange précède l'origine alors que la réception ne la précède pas. Ne pas compléter les données absentes par des messages futurs. Pas de modèle, d'étiquette de direction, de sélection de seuil, ni de score dans cette porte.

Une qualification positive permettra seulement de proposer une nouvelle étude préréglée sur les premiers jours de mois entre avril 2019 et décembre 2021, TRAIN / DEV séparés, même masque et mêmes origines pour CUT, ablation de prix seul, placebo de calendrier et de réception, sans abstention. L'échantillon de premiers jours reste trop parcellaire pour une validation indépendante de 60 %. Aucun changement des références CUT/TWIN.

**Statut :** documentation consultée; acquisition et calcul non exécutés.