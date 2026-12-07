# Analyses et preuves expérimentales

Ce répertoire centralise l'index, les analyses nouvelles et l'archivage durable. Les rapports historiques restent au chemin d'origine pour ne pas briser les références. Aucun fichier de résultats brut n'a été reconstitué à partir d'une simple synthèse.

## Recherche parallèle sur la direction D1
- [01 COMPASS-D1](experiments/20261206_s3r_d1_compass/REPORT.md) : 53,52 % sur 1 826 clôtures cibles 2017–21, pas de 70 % atteint. Programme quotidien distinct des résultats H1.
- [02 QUARTER](experiments/20261206_s3r_d1_quarter/REPORT.md) : 53,43 % ; quatre retours frugaux à 53,53 %, aucun gain établi.
- [03 WEAVE](experiments/20261206_s3r_d1_weave/REPORT.md) : 53,64 % contre 53,70 % pour le témoin de phase; aucun gain établi.
- [04 CONTEXT](experiments/20261206_s3r_d1_context/REPORT.md) : 52,82 % contre 53,27 % en additif ; Brier descriptivement meilleur.
- [05 THRESHOLD](experiments/20261206_s3r_d1_threshold/REPORT.md) : 53,36 % ; pas d’avantage sur la position finale seule.
- [06 PULSE-D1](experiments/20261206_s3r_d1_pulse/REPORT.md) : 53,65 % contre 53,53 % en six heures ; frugal 53,72 %, gain non établi.
- [07 ECHO-D1](experiments/20261206_s3r_d1_echo/REPORT.md) : 53,40 % ; pas d’avantage sur le produit directionnel quotidien.
- [08 STREAK](experiments/20261206_s3r_d1_streak/REPORT.md) : 53,60 % ; l’ordre des épisodes ne bat pas le témoin permuté.
- [09 MASS](experiments/20261206_s3r_d1_mass/REPORT.md) : 53,43 % ; le meilleur 53,98 % vient du témoin redistribué.
- [10 LEDGER-D1](experiments/20261206_s3r_d1_ledger/REPORT.md) : audit de 61 vecteurs, 31 directions distinctes ; aucun gain simultané face à COMPASS-D1.
- [11 SHOCK-D1](experiments/20261206_s3r_d1_shock/REPORT.md) : 53,23 % ; découpage par choc sans gain sur COMPASS-D1.
- [12 STRATUM](experiments/20261206_s3r_d1_stratum/REPORT.md) : 53,53 % ; les rangs récents ne battent pas les quatre mesures sans rang.
- [13 SHELF](experiments/20261206_s3r_d1_shelf/REPORT.md) : 53,87 % ; le 54,39 % du témoin décalé empêche l’attribution.
- [14 BEACON](experiments/20261206_s3r_d1_beacon/REPORT.md) : 53,25 % ; la zone mobile ne bat ni le repère immobile ni COMPASS-D1.
- [15 COUPLING](experiments/20261206_s3r_d1_coupling/REPORT.md) : 53,18 % ; le volume intrajournalier aligné n’aide pas, avec couverture complète des 1 826 jours.
- [16 TWIN](experiments/20261206_s3r_d1_twin/REPORT.md) : 54,17 % ; additif 54,52 %, écart exploratoire non confirmé.
- [17 TWIN-CHECK](experiments/20261206_s3r_d1_twin_check/REPORT.md) : 54,52 % reproduits ; bat les rangs retardés mais pas COMPASS-D1 avec certitude.
- [18 RELAY](experiments/20261206_s3r_d1_relay/REPORT.md) : 53,41 % ; la persistance du volume n’améliore pas la direction.
- [19 KNOTDAY](experiments/20261206_s3r_d1_knotday/REPORT.md) : 54,17 % ; les fermetures imbriquées ne battent pas leurs témoins ni TWIN additif.
- [20 LEDGER-PLUS](experiments/20261206_s3r_d1_ledger_plus/REPORT.md) : 132 vecteurs, 68 directions distinctes; aucun gain simultané face à COMPASS-D1 ou TWIN additif.
- [21 LEXNULL](experiments/20261206_s3r_d1_lexnull/REPORT.md) : garde-fou synthétique du vocabulaire ; 70,32 % en réutilisant les labels, 50 % sur un échantillon indépendant.
- [22 LEXICON](experiments/20261206_s3r_d1_lexicon/REPORT.md) : 51,06 % à 512 mots ; les fréquences lissées ne dépassent pas TWIN additif.
- [23 RESIDUAL](experiments/20261206_s3r_d1_residual/REPORT.md) : la correction par 64 mots retombe à 50,14 % ; TWIN additif reste à 54,52 %.
- [24 CAPACITY](experiments/20261206_s3r_d1_capacity/REPORT.md) : 54,60 % au meilleur checkpoint contre 54,52 % Ridge ; 52,61 % pour grand et long, aucun gain établi.
- [25 WEEKSHAPE](experiments/20261206_s3r_d1_weekshape/REPORT.md) : tirer parti de j−7 et j−14 donne 51,24 %, TWIN garde 54,52 %.
- [26 CONCORD](experiments/20261206_s3r_d1_concord/REPORT.md) : 52,87 % pour les continuations pondérées par volume, sous les témoins.
- [27 HOURGLASS](experiments/20261206_s3r_d1_hourglass/REPORT.md) : 54,37 % contre 54,52 % pour TWIN ; déplacer le volume dans le temps n’aide pas.
- [28 ANALOG](experiments/20261206_s3r_d1_analog/REPORT.md) : 50,44 % avec 32 voisins mélangés à TWIN, aucun gain robuste.
- [29 LAYERS](experiments/20261206_s3r_d1_layers/REPORT.md) : les niveaux 60/120/240 jours font 53,80 % contre 54,52 % pour TWIN.
- [30 LAYERCHECK](experiments/20261206_s3r_d1_layercheck/REPORT.md) : le léger avantage Brier des 120 jours n’est pas robuste ; direction 54,30 %.
- [31 FOREWEIGHT](experiments/20261206_s3r_d1_foreweight/REPORT.md) : 52,28 % en privilégiant l’historique récent contre 54,52 % avec TWIN uniforme.
- [32 PARALLAX](experiments/20261206_s3r_d1_parallax/REPORT.md) : 52,56 % pour la droite projetée, sous TWIN et les deux témoins.
- [33 MIRRORDAY](experiments/20261206_s3r_d1_mirrorday/REPORT.md) : 54,28 % contre 54,52 % pour TWIN ; seul le témoin sans signe est battu robustement.
- [34 SEQUENCE](experiments/20261206_s3r_d1_sequence/REPORT.md) : huit jours ordonnés 50,35 %, permutés 50,74 %, TWIN 54,52 %.
- [35 RELIC](experiments/20261206_s3r_d1_relic/REPORT.md) : 55,23 % pour l’âge des extrêmes de 30/90 jours, gain non établi.
- [36 RELICCHECK](experiments/20261206_s3r_d1_reliccheck/REPORT.md) : 55,23 % reproduits, avance brute sur les témoins non affines mais gain non établi.
- [37 TIDELOCK](experiments/20261206_s3r_d1_tidelock/REPORT.md) : 54,82 % pour la modulation des signaux courts, sous le témoin à 54,92 %.
- [38 FIRSTPASS](experiments/20261206_s3r_d1_firstpass/REPORT.md) : 53,17 % pour le franchissement préfixé, sous TWIN 54,52 %.
- [39 CENSOR-D1](experiments/20261206_s3r_d1_censor/REPORT.md) : 51,17 % après retrait des trois dernières heures, contre 54,52 % avec TWIN plein.
- [40 TAIL-D1](experiments/20261206_s3r_d1_tail/REPORT.md) : restauration frugale à 53,14 % après censure à 51,17 %, sous TWIN 54,52 %.
- [41 LASTPRINT-D1](experiments/20261206_s3r_d1_lastprint/REPORT.md) : 52,83 % avec la médiane de clôture contre 54,52 % pour TWIN.
- [42 SILLS](experiments/20261206_s3r_d1_sills/REPORT.md) : 53,35 % pour la cassure du territoire de la veille contre 54,52 % pour TWIN.
- [43 ENVELOPE](experiments/20261206_s3r_d1_envelope/REPORT.md) : 54,00 % pour les bornes horaires natives, contre 54,52 % pour TWIN.
- [44 ANCHORMARK-D1](experiments/20261206_s3r_d1_anchormark/REPORT.md) : lisser le départ réduit l’écart plein–censuré de +3,35 à +1,16 point, objectif inchangé.
- [45 MAGNITUDE-D1](experiments/20261206_s3r_d1_magnitude/REPORT.md) : le décodeur continu calibré atteint 50,04 % contre 54,52 % pour TWIN.
- [46 PATHDECAY-D1](experiments/20261206_s3r_d1_pathdecay/REPORT.md) : écart plein–censuré stable autour de 3,3 points depuis la clôture vraie ; profil différent depuis la médiane.
- [47 CLOCKSKEW-D1](experiments/20261206_s3r_d1_clockskew/REPORT.md) : 54,29 % contre 54,52 % pour TWIN et 55,37 % pour le témoin tourné, non promu.
- [48 PUNCTUATION-D1](experiments/20261206_s3r_d1_punctuation/REPORT.md) : 53,52 % contre 54,52 % pour TWIN ; aucun gain annuel.
- [49 PHASEMAP-D1](experiments/20261206_s3r_d1_phasemap/REPORT.md) : 53,99 % en comparant les mêmes phases UTC contre 54,52 % pour TWIN.
- [50 LEDGER50-D1](experiments/20261206_s3r_d1_ledger50/REPORT.md) : 336 vecteurs, 171 décisions distinctes ; aucun gain robuste face aux références après comparaison simultanée.
- [51 CROSSLEVEL-D1](experiments/20261206_s3r_d1_crosslevel/REPORT.md) : transfert de 24 prévisions H1 à 52,35 % contre 54,52 % pour TWIN.
- [52 CROSSMASK-D1](experiments/20261206_s3r_d1_crossmask/REPORT.md) : le masque seul reproduit la baisse du transfert ; pas de gain robuste pour les résumés H1.
- [53 ENERGYPATH-D1](experiments/20261206_s3r_d1_energypath/REPORT.md) : 53,94 % pour l’horloge de variation contre 54,52 % pour TWIN.
- [54 TWINTASK-D1](experiments/20261206_s3r_d1_twintask/REPORT.md) : 53,48 % avec une deuxième tête d’amplitude, sous 54,52 % pour TWIN Ridge.
- [55 QUANTILEMAP-D1](experiments/20261206_s3r_d1_quantilemap/REPORT.md) : les déplacements de quantiles horaires donnent 52,88 % contre 54,52 % pour TWIN.
- [56 PATHMEMORY-D1](experiments/20261206_s3r_d1_pathmemory/REPORT.md) : la persistance du signe donne 53,62 % contre 54,52 % pour TWIN.
- [57 GAPDAY-D1](experiments/20261206_s3r_d1_gapday/REPORT.md) : les sauts d’ouverture signés à 54,36 % battent le témoin non signé, pas TWIN 54,52 %.
- [58 VENUE-D1](experiments/20261206_s3r_d1_venue/REPORT.md) : 1 533 jours appariés ; avantage plein–censuré +4,66 points Binance, +3,59 Bitstamp.
- [59 BASIS-D1](experiments/20261206_s3r_d1_basis/REPORT.md) : 54,81 % avec écarts entre places, contre 54,40 % avec TRAIN égal ; gain non établi.
- [60 BASISCORR-D1](experiments/20261206_s3r_d1_basiscorr/REPORT.md) : corriger TWIN sans le réentraîner donne 53,87 % contre 54,52 %.
- [61 TAKERFLOW-D1](experiments/20261206_s3r_d1_takerflow/REPORT.md) : le volume initié à l’achat donne 54,02 %, sans gain qualifié sur TWIN.
- [62 TRADEMASS-D1](experiments/20261206_s3r_d1_trademass/REPORT.md) : taille moyenne à 54,49 %, au niveau du TWIN à TRAIN égal ; nombre seul 54,71 %, descriptif.
- [63 DOUBLEMARK-D1](experiments/20261206_s3r_d1_doublemark/REPORT.md) : le mélange des labels Bitstamp et Binance donne 54,22 % contre 54,52 % pour TWIN.
- [64 COTRAIN-D1](experiments/20261206_s3r_d1_cotrain/REPORT.md) : deux courbes à TRAIN donnent 54,17 % contre TWIN 54,52 %.
- [65 BINANCEMARK-D1](experiments/20261206_s3r_d1_binancemark/REPORT.md) : l’écart plein–censuré passe de +4,66 à +1,51 points si seul le départ Binance est lissé.
- [66 AGREEMENT](experiments/20261206_s3r_d1_agreement/REPORT.md) : 54,38 % vs TWIN 54,52 %, la synchronisation horaire Binance–Bitstamp n’améliore pas la direction du jour suivant.
- [67 COMPRESS](experiments/20261206_s3r_d1_compress/REPORT.md) : 53,03 % avec l’entropie et la syntaxe des signes, contre 54,52 % pour TWIN.
- [68 MOSAÏQUE](experiments/20261206_s3r_d1_mosaic/REPORT.md) : les triangles de revisite donnent 54,36 %, sous TWIN 54,52 % et le témoin rebranché 54,41 %.
- [69 CHIRAL](experiments/20261206_s3r_d1_chiral/REPORT.md) : les paires qui changent sous réflexion donnent 54,23 %, sous TWIN 54,52 %.
- [70 CONTREPOINT](experiments/20261206_s3r_d1_counterpoint/REPORT.md) : le désaccord des deux lectures donne 53,35 % contre TWIN 54,52 % et témoin décalé 54,15 %.
- [71 TRANSPORT](experiments/20261206_s3r_d1_transport/REPORT.md) : le déplacement temporel des hausses et baisses donne 53,33 %, sous les témoins et TWIN 54,52 %.
- [72 WAVEPACKET](experiments/20261206_s3r_d1_wavepacket/REPORT.md) : 53,74 %, 53,39 % et 48,46 % à 4, 16 et 64 champs effectifs, tous sous TWIN 54,52 %.
- [73 EUROVIEW](experiments/20261206_s3r_d1_euroview/REPORT.md) : 1 826 jours EUR/USD synchrones ; 54,53 % contre 54,52 %, aucun gain établi.
- [74 SANDPILE](experiments/20261206_s3r_d1_sandpile/REPORT.md) : les cascades de grains donnent 52,72 %, sous TWIN 54,52 % et le témoin sans propagation.
- [75 EUCLIDRHYTHM](experiments/20261206_s3r_d1_euclidrhythm/REPORT.md) : les accents 6 ou 9 fois par jour donnent 53,96 %, sous TWIN 54,52 %.
- [76 BLOCKCLOCK](experiments/20261206_s3r_d1_blockclock/REPORT.md) : l’activité Bitcoin agrégée donne 53,73 % contre TWIN 54,52 % ; pas de gain.
- [77 CIRCULATION](experiments/20261206_s3r_d1_circulation/REPORT.md) : les cycles orientés donnent 54,02 % contre TWIN 54,52 % ; pas de gain.
- [78 ECHOAFTER](experiments/20261206_s3r_d1_echoafter/REPORT.md) : les répliques de prix donnent 54,529 % contre TWIN 54,521 %, différence non établie.
- [79 SHADOW](experiments/20261206_s3r_d1_shadow/REPORT.md) : le résidu de trajectoire donne 53,27 % contre TWIN 54,52 % ; pas de gain.
- [80 FUNDING](experiments/20261206_s3r_d1_funding/REPORT.md) : les taux réglés du perpétuel donnent 54,26 % contre TWIN 54,52 %, un seul pli ajustable.
- [81 WEEKTURN](experiments/20261206_s3r_d1_weekturn/REPORT.md) : les interactions de week-end donnent 52,50 % contre TWIN 54,52 %.
- [82 LEDGER80](experiments/20261206_s3r_d1_ledger80/REPORT.md) : 196 vecteurs, 106 décisions distinctes ; aucun gain simultané face à TWIN.
- [83 SILENTDAY](experiments/20261206_s3r_d1_silentday/REPORT.md) : le modèle prévoit mieux les impulsions de volume ; 53,80 % en direction, sous TWIN 54,52 %.
- [84 ERRORMEMORY](experiments/20261206_s3r_d1_errormemory/REPORT.md) : 53,02 % contre 54,52 % ; les erreurs résolues récentes ne font pas mieux.
- [85 GAPMORPH](experiments/20261206_s3r_d1_gapmorph/REPORT.md) : 54,11 % contre 54,52 % ; les trous entre impulsions n'améliorent pas la direction.
- [86 PRIVATECLOCK](experiments/20261206_s3r_d1_privateclock/REPORT.md) : 54,47 % contre 54,52 % ; les quarts de volume ne battent pas TWIN.
- [87 ERASER](experiments/20261206_s3r_d1_eraser/REPORT.md) : 54,16 % contre 54,52 % ; les influences par retrait ne font pas mieux qu’une lecture linéaire.
- [88 METAMER](experiments/20261206_s3r_d1_metamer/REPORT.md) : 54,29 % contre 54,52 % ; les écarts entre distributions horaires n'améliorent pas la direction.
- [89 ROUGHNESS](experiments/20261206_s3r_d1_roughness/REPORT.md) : 53,42 % contre 54,52 % ; l’énergie par signe aux échelles 3 h/6 h ne bat pas TWIN.
- [90 GRAFT](experiments/20261206_s3r_d1_graft/REPORT.md) : 54,42 % contre 54,52 % ; les prévisions H1 passées ne battent pas TWIN en D1.
- [91 BIFURCATE-D1](experiments/20261206_s3r_d1_bifurcate/REPORT.md) : 54,537 % contre 54,521 % ; écart non robuste et Brier détérioré.
- [92 RANKHARP](experiments/20261206_s3r_d1_rankharp/REPORT.md) : 53,98 % contre 54,52 % ; les rangs et leurs queues n'améliorent pas la direction.
- [93 JIGSAW](experiments/20261206_s3r_d1_jigsaw/REPORT.md) : 53,47 % contre 54,52 % ; l’accord des formes ne dépasse pas le signe terminal.
- [94 RESOLUTION](experiments/20261206_s3r_d1_resolution/REPORT.md) : +1 point injecté détecté dans 14–26 % des simulations à 60 mois ; diagnostic, pas de nouveau modèle.
- [95 SEAM](experiments/20261206_s3r_d1_seam/REPORT.md) : 54,36 % contre 54,52 % ; isoler la première heure UTC ne bat pas TWIN.
- [96 CROSSCUT](experiments/20261206_s3r_d1_crosscut/REPORT.md) : 119 champs, 30 % des décisions changent, 53,71 % contre 54,52 % pour TWIN.
- [97 CARDINAL](experiments/20261206_s3r_d1_cardinal/REPORT.md) : 54,47 % contre 54,52 % ; les cartes prix–volume ne battent pas TWIN.
- [98 FEARLAG-D1](experiments/20261206_s3r_d1_fearlag/REPORT.md) : 54,11 % contre 54,52 % ; le VIX retardé ne bat pas TWIN.
- [99 PRISM-D1](experiments/20261206_s3r_d1_prism/REPORT.md) : 53,17 % contre 54,52 % ; les trois spécialistes ne battent pas TWIN.
- [100 CENTURY-D1](experiments/20261206_s3r_d1_century/REPORT.md) : 293 profils de décisions distincts, aucun gain robuste face à TWIN ; 197 changent trop peu de décisions pour 70 %.
- [101 ETHLEAD](experiments/20261206_s3r_d1_ethlead/REPORT.md) : ETH/BTC retardé 53,15 % contre 54,52 % pour TWIN.
- [102 RELIEF](experiments/20261206_s3r_d1_relief/REPORT.md) : la coupure adaptative donne 54,18 % contre 54,52 % pour TWIN.
- [103 QUARRY](experiments/20261207_s3r_d1_quarry/REPORT.md) : 52,49 % contre 54,52 % ; les signes de coefficients stables ne battent pas TWIN.
- [104 TANGENT](experiments/20261207_s3r_d1_tangent/REPORT.md) : la pente médiane donne 54,15 % contre 54,52 % pour TWIN.
- [105 LATCH](experiments/20261207_s3r_d1_latch/REPORT.md) : la mémoire de la dernière excursion donne 53,23 % contre 54,52 % pour TWIN.
- [106 DITHER](experiments/20261207_s3r_d1_dither/REPORT.md) : 54,50 % contre 54,52 % pour TWIN et mêmes décisions que le témoin indépendant.
- [107 ACCORD](experiments/20261207_s3r_d1_accord/REPORT.md) : la localisation du désaccord d’amplitude entre places donne 54,16 % contre 54,52 % pour TWIN.
- [108 TESSELLA-D1](experiments/20261207_s3r_d1_tessella/REPORT.md) : les rangs par volatilité changent 287 décisions et donnent 53,85 % contre 54,52 % pour TWIN.
- [109 TREMOR](experiments/20261207_s3r_d1_tremor/REPORT.md) : les vibrations de la courbe donnent 53,98 % contre 54,52 % pour TWIN.
- [110 RETUNING](experiments/20261207_s3r_d1_retuning/REPORT.md) : les frais inhabituels à charge réseau égale donnent 54,68 % contre 54,52 % pour TWIN, écart non établi.
- [111 FEDDAY](experiments/20261207_s3r_d1_fedday/REPORT.md) : +0,043 point non confirmé face à TWIN avec une semaine de mémoire du choc FOMC.
- [112 MINIMAX](experiments/20261207_s3r_d1_minimax/REPORT.md) : les poids appris sur les périodes difficiles donnent 53,79 % contre 54,52 % pour TWIN.
- [113 OCTAVE-D1](experiments/20261207_s3r_d1_octave/REPORT.md) : les rapports par octaves donnent 54,29 % contre 54,52 % pour TWIN.
- [114 UNION-D1](experiments/20261207_s3r_d1_union/REPORT.md) : le consensus fait 54,57 % contre 54,52 % ; plafond théorique 77,00 % à cible connue, pas une prévision.
- [115 ARBITER-D1](experiments/20261207_s3r_d1_arbiter/REPORT.md) : 53,58 % contre 54,52 % ; l’arbitre corrige 70 décisions et en dégrade 88.
- [116 ETHPHASE-D1](experiments/20261207_s3r_d1_ethphase/REPORT.md) : le couplage des signes horaires donne 54,67 % contre 54,52 % pour TWIN, écart non établi.
- [117 CONDUCTOR](experiments/20261207_s3r_d1_conductor/REPORT.md) : les erreurs horaires résolues donnent 53,86 % contre 54,52 % pour TWIN.
- [118 WINDING](experiments/20261207_s3r_d1_winding/REPORT.md) : les tours de la courbe prix-volume donnent 54,19 % contre 54,52 % pour TWIN.
- [119 CALDERA](experiments/20261207_s3r_d1_caldera/REPORT.md) : la coupure à rupture d’amplitude donne 53,92 % contre 54,52 % pour TWIN.
- [120 TREASURY](experiments/20261207_s3r_d1_treasury/REPORT.md) : la pente et courbure des taux USD donnent 54,10 % contre 54,52 % pour TWIN.
- [121 ELASTIC](experiments/20261207_s3r_d1_elastic/REPORT.md) : l’alignement déformable donne 54,84 % contre 54,52 % pour TWIN, sans gain établi.
- [122 BEND](experiments/20261207_s3r_d1_bend/REPORT.md) : les queues séparées changent 586 décisions et donnent 52,77 % contre 54,52 % pour TWIN.
- [123 TRADEPRINT](experiments/20261207_s3r_d1_tradeprint/REPORT.md) : 54,66 % contre 54,52 % ; les séparations par volume et nombre font mieux, sans gain confirmé.
- [124 RESTNOTE](experiments/20261207_s3r_d1_restnote/REPORT.md) : le mouvement après une mesure calme donne 53,91 % contre 54,52 % pour TWIN.
- [125 WATERSHED](experiments/20261207_s3r_d1_watershed/REPORT.md) : les bassins versants du prix donnent 54,11 % contre 54,52 % pour TWIN.
- [126 RETROGRADE](experiments/20261207_s3r_d1_retrograde/REPORT.md) : l’asymétrie temporelle des triplets donne 53,53 %, sous TWIN 54,52 %.
- [127 STRAIN](experiments/20261207_s3r_d1_strain/REPORT.md) : le rapport mouvement/flux donne 54,49 %, sous TWIN 54,52 % ; Brier légèrement meilleur.
- [128 CHAMBER](experiments/20261207_s3r_d1_chamber/REPORT.md) : la résonance BTC/USD–ETH/BTC donne 53,22 %, sous TWIN 54,52 %.
- [129 LEXICON-SUFFIX](experiments/20261207_s3r_d1_lexicon/REPORT.md) : le lexique à recul variable donne 53,35 %, sous TWIN 54,52 %.
- [130 CHRONOPATH](experiments/20261207_s3r_d1_chronopath/REPORT.md) : l’alignement réseau et prix donne 53,96 %, sous TWIN 54,52 %.
- [131 PALIMPSEST](experiments/20261207_s3r_d1_palimpsest/REPORT.md) : surpondérer les mouvements forts pendant l’apprentissage donne 51,24 % contre 54,52 % pour TWIN.
- [132 FORKTEST](experiments/20261207_s3r_d1_forktest/REPORT.md) : les 70 % exigeraient, sur les désaccords d’UNION, environ 80 % d’erreurs corrigées si 90 % des réponses justes sont préservées ; simulation, pas une grammaire validée.
- [133 CAPILLARY](experiments/20261207_s3r_d1_capillary/REPORT.md) : la mémoire à débordement donne 54,21 %, sous TWIN 54,52 %.
- [134 ANTIPHONY](experiments/20261207_s3r_d1_antiphony/REPORT.md) : le mouvement après un accent de volume conserve les mêmes décisions que TWIN à 54,52 %.
- [135 PHASEWALL](experiments/20261207_s3r_d1_phasewall/REPORT.md) : le couplage financement et spot donne 54,18 %, sous TWIN 54,52 %.
- [136 LATTICE](experiments/20261207_s3r_d1_lattice/REPORT.md) : 32 axes préservent environ 96 % de variance TRAIN mais donnent 54,01 %, sous TWIN 54,52 %.
- [137 DOLLARWEEK](experiments/20261207_s3r_d1_dollarweek/REPORT.md) : le dollar large par semaine donne 53,42 %, sous TWIN 54,52 %.
- [138 SURFACE](experiments/20261207_s3r_d1_surface/REPORT.md) : 64 champs donnent 54,156 %, 4 en donnent 54,148 %, sous TWIN 54,521 %.
- [139 PHASELOCK](experiments/20261207_s3r_d1_phaselock/REPORT.md) : le décalage du gabarit donne 53,73 %, sous le témoin horaire fixe (54,00 %) et TWIN (54,52 %).
- [140 ENSEMBLEWALL](experiments/20261207_s3r_d1_ensemblewall/REPORT.md) : le financement corrige 13 décisions et en dégrade 11 ; 54,62 % contre 54,52 %, sans gain établi.
- [141 MACROCROSS](experiments/20261207_s3r_d1_macrocross/REPORT.md) : le croisement dollar et VIX donne 53,05 %, sous TWIN 54,52 %.
- [142 NORMALFORM](experiments/20261207_s3r_d1_normalform/REPORT.md) : rendre la distribution cohérente modifie 30 probabilités, aucune direction (54,52 %).
- [143 OVERTONE](experiments/20261207_s3r_d1_overtone/REPORT.md) : les accents à espacement régulier donnent 54,37 %, sous TWIN 54,52 %.
- [144 OILBREATH](experiments/20261207_s3r_d1_oilbreath/REPORT.md) : le contraste de volatilité WTI donne 53,24 %, sous TWIN 54,52 %.
- [145 PALIMPSESTGRID](experiments/20261207_s3r_d1_palimpsestgrid/REPORT.md) : les traversées d’enveloppe donnent 53,28 %, sous TWIN 54,52 %, malgré 307 décisions différentes.
- [146 DENSITY](experiments/20261207_s3r_d1_density/REPORT.md) : les frais par transaction sous densité donnent 53,66 %, sous TWIN 54,52 %.

## Prochain cycle S3-R
Le [plan de reprise des langages chartistes](../research/token_grammar/NEXT_RESEARCH_CYCLE.md) impose une fiche et un identifiant par candidat, une matrice comparative appariée, un registre des essais positifs/négatifs/abandonnés et une décision de sélection argumentée. Les futures preuves suivront les règles d'archivage ci-dessous. Le [pilote synthétique S3-R du 5 décembre 2026](experiments/20261205_s3r_synthetic/REPORT.md) compare CX1 et les autres familles sur données artificielles. Il inclut [hypothèses, outils et commandes](../research/s3r_synthetic/README.md), matrice et manifeste. Aucun nouveau résultat sur données de marché.

## Rejeu historique Bitcoin · 5 décembre 2026
- [CX1 face aux quatre grammaires de S3.1A](experiments/20261205_s3r_btc/REPORT.md) : 432 ajustements appariés sur Bitstamp spot, MONITOR 2020–2021, résultats exploratoires. [Protocole et outils](../research/s3r_btc/README.md). Ni cibles réservées ni nouvelle validation confirmatoire.

## Rejeu en ratios et niveaux relatifs · 5 décembre 2026
- [Six grammaires refaites en ratios](experiments/20261205_s3r_ratios/REPORT.md) : 576 modèles, mêmes observations Bitcoin et comparaison appariée au rejeu précédent. [Protocole, encodeurs et outils](../research/s3r_ratios/README.md). Aucun test confirmatoire.

## Grammaires exotiques · 6 décembre 2026
- [01 DR8 et contrôles](experiments/20261206_s3r_exotic_dr8/REPORT.md), [02 ORBIT](experiments/20261206_s3r_exotic_orbit/REPORT.md), [03 PERSIST-AGE](experiments/20261206_s3r_exotic_persist/REPORT.md). Cohorte horaire causale commune, 17 520 cas MONITOR exploratoires ; meilleur point descriptif 54,28 %. Aucun test indépendant, aucun jeu réservé ouvert. [Protocole général](../research/s3r_exotic/PROTOCOL_01_DR8.md).

- [04 PULSE](experiments/20261206_s3r_exotic_pulse/REPORT.md), [05 MOSAIC](experiments/20261206_s3r_exotic_mosaic/REPORT.md), [06 BRIDGE](experiments/20261206_s3r_exotic_bridge/REPORT.md), [07 ECHO](experiments/20261206_s3r_exotic_echo/REPORT.md) et [08 BRAID](experiments/20261206_s3r_exotic_braid/REPORT.md). Les quatre rangs restent la référence compacte. BRAID + ORBIT donne 54,39 % en exploratoire, +0,11 point (intervalle incluant zéro). Aucun seuil confirmé.

- Cycles 09–20 : [9 WEAVE](experiments/20261206_s3r_exotic_weave/REPORT.md), [10 MINUTE](experiments/20261206_s3r_exotic_minute/REPORT.md), [11 TIDE](experiments/20261206_s3r_exotic_tide/REPORT.md), [12 TIDECHECK](experiments/20261206_s3r_exotic_tidecheck/REPORT.md), [13 TAU](experiments/20261206_s3r_exotic_tau/REPORT.md), [14 ATLAS](experiments/20261206_s3r_exotic_atlas/REPORT.md), [15 CALENDAR](experiments/20261206_s3r_exotic_calendar/REPORT.md), [16 REACT](experiments/20261206_s3r_exotic_react/REPORT.md), [17 PHASE](experiments/20261206_s3r_exotic_phase/REPORT.md), [18 ECHO24](experiments/20261206_s3r_exotic_echo24/REPORT.md), [19 SPRING](experiments/20261206_s3r_exotic_spring/REPORT.md), [20 SHEAF](experiments/20261206_s3r_exotic_sheaf/REPORT.md). Sur les 17 520 heures, ancre quatre rangs + heure UTC : 54,72 %. Vérification rétrospective distincte sur 43 800 origines : 55,01 %, attribué surtout à l’heure plutôt qu’à la semaine. SHEAF à 195 073 paramètres : 53,84 %. Aucun seuil de 60 % atteint ou confirmé.
- Cycles 21–29 : [21 SWITCH](experiments/20261206_s3r_exotic_switch/REPORT.md), [22 SUTURE](experiments/20261206_s3r_exotic_suture/REPORT.md), [23 COUPLE](experiments/20261206_s3r_exotic_couple/REPORT.md), [24 RIFT](experiments/20261206_s3r_exotic_rift/REPORT.md), [25 CALIBRE](experiments/20261206_s3r_exotic_calibre/REPORT.md), [26 RIFT-CHECK](experiments/20261206_s3r_exotic_riftcheck/REPORT.md), [27 MIRROR](experiments/20261206_s3r_exotic_mirror/REPORT.md), [28 RIDGELET](experiments/20261206_s3r_exotic_ridgelet/REPORT.md), [29 CHORD](experiments/20261206_s3r_exotic_chord/REPORT.md). RIFT trié atteint 55,50 % en rétrospectif sur 43 800 origines, contre 55,01 % pour l’ancre (+0,49 pp, IC apparié [+0,16 ; +0,82]). Les pics mobiles et la soustraction du mouvement linéaire ne font pas mieux. Aucun jeu réservé ouvert, aucun seuil de 60 % atteint ou confirmé.
- Cycles 30–39 : [30 SPINE](experiments/20261206_s3r_exotic_spine/REPORT.md), [31 PIVOT](experiments/20261206_s3r_exotic_pivot/REPORT.md), [32 CHORUS](experiments/20261206_s3r_exotic_chorus/REPORT.md), [33 SUFFIX](experiments/20261206_s3r_exotic_suffix/REPORT.md), [34 SYLLABLE](experiments/20261206_s3r_exotic_syllable/REPORT.md), [35 MOORING](experiments/20261206_s3r_exotic_mooring/REPORT.md), [36 BATHY](experiments/20261206_s3r_exotic_bathy/REPORT.md), [37 ARC](experiments/20261206_s3r_exotic_arc/REPORT.md), [38 SEAM](experiments/20261206_s3r_exotic_seam/REPORT.md), [39 SPLICE](experiments/20261206_s3r_exotic_splice/REPORT.md). Trois rangs de clôture suffisent pour retrouver un score ponctuel voisin de 55,5 % ; ni la sélection par activité ni l'horloge de variation ne se distinguent de témoins plus simples. SYLLABLE distingue 27,24 % sur le prochain caractère contre 19,21 % de référence, sans gain directionnel net. Données rétrospectives déjà explorées, aucun 60 % atteint ou confirmé.
- Cycles 40–49 : [40 GATE](experiments/20261206_s3r_exotic_gate/REPORT.md), [41 DECAY](experiments/20261206_s3r_exotic_decay/REPORT.md), [42 DUEL](experiments/20261206_s3r_exotic_duel/REPORT.md), [43 LOOM](experiments/20261206_s3r_exotic_loom/REPORT.md), [44 ENAMEL](experiments/20261206_s3r_exotic_enamel/REPORT.md), [45 FIBER](experiments/20261206_s3r_exotic_fiber/REPORT.md), [46 LOBE](experiments/20261206_s3r_exotic_lobe/REPORT.md), [47 SHOAL](experiments/20261206_s3r_exotic_shoal/REPORT.md), [48 WICK](experiments/20261206_s3r_exotic_wick/REPORT.md), [49 TALON](experiments/20261206_s3r_exotic_talon/REPORT.md). Les 128 champs divers d’ENAMEL font 55,24 % contre 55,48 % sur huit. Compressions et pondération des années n’améliorent pas les rangs récents. WICK+PIVOT à 55,64 % contre 55,60 % aux pseudo-mèches : aucun avantage attribué aux vraies mèches. Données rétrospectives déjà explorées, aucun 60 % atteint ou confirmé.
- Cycles 50–60 : [50 PRISM](experiments/20261206_s3r_exotic_prism/REPORT.md), [51 ORIEL](experiments/20261206_s3r_exotic_oriel/REPORT.md), [52 CUSHION](experiments/20261206_s3r_exotic_cushion/REPORT.md), [53 EMBER](experiments/20261206_s3r_exotic_ember/REPORT.md), [54 CUT](experiments/20261206_s3r_exotic_cut/REPORT.md), [55 BOND](experiments/20261206_s3r_exotic_bond/REPORT.md), [56 KNOT](experiments/20261206_s3r_exotic_knot/REPORT.md), [57 FOLD](experiments/20261206_s3r_exotic_fold/REPORT.md), [58 COMPASS](experiments/20261206_s3r_exotic_compass/REPORT.md), [59 BELLOWS](experiments/20261206_s3r_exotic_bellows/REPORT.md), [60 LEDGER](experiments/20261206_s3r_exotic_ledger/REPORT.md). LEDGER élimine les doublons des cycles appariés 26–59 : 256 vecteurs, 135 décisions uniques. CUT culmine à 55,71 % sur le panel, sans validation indépendante. L’audit simultané est descriptif et ne prouve pas une limite pour d’autres grammaires.
- [61 ECLIPSE](experiments/20261206_s3r_exotic_eclipse/REPORT.md) : 55,68 %, les phases alignées ne dépassent ni les rotations de façon fiable ni CUT.
- [62 SLUICE](experiments/20261206_s3r_exotic_sluice/REPORT.md) : 55,59 % avec l’ordre réel, contre 55,67 % avec l’ordre canonique et 55,71 % pour CUT.
- [63 ARROW](experiments/20261206_s3r_exotic_arrow/REPORT.md) : 55,64 %, les contrastes orientés ne dépassent ni les fréquences sans orientation ni CUT.
- [64 WAKE](experiments/20261206_s3r_exotic_wake/REPORT.md) : 55,71 %, aucune amélioration de l’aire signée prix–volume face à CUT ou aux témoins.
- [65 TACET](experiments/20261206_s3r_exotic_tacet/REPORT.md) : 55,68 %, associer les pauses aux transitions de signe ne dépasse ni les réaffectations ni CUT.
- [66 CANCEL](experiments/20261206_s3r_exotic_cancel/REPORT.md) : 55,721 % contre 55,714 % pour CUT, sans gain établi ; dépasse le témoin permuté mais pas les fenêtres décalées de façon fiable.
- [67 CAIRN](experiments/20261206_s3r_exotic_cairn/REPORT.md) : 55,68 %, pas de gain directionnel ; meilleur Brier ponctuel que CUT, sans test de ce gain.
- [68 SCALE](experiments/20261206_s3r_exotic_scale/REPORT.md) : le rééquilibrage TRAIN des champs WAKE, CANCEL et CAIRN ne dépasse pas CUT en direction ; test sur fixture positif.
- [69 TESSERA](experiments/20261206_s3r_exotic_tessera/REPORT.md) : 55,48 % avec la grammaire factorisée, 55,67 % avec les interactions seules, sous CUT.
- [70 EPILOGUE](experiments/20261206_s3r_exotic_epilogue/REPORT.md) : 55,43 %, apprendre aussi le signe suivant ne dépasse pas le binaire (55,51 %) ni CUT (55,71 %).
- [71 GLASS](experiments/20261206_s3r_exotic_glass/REPORT.md) : avantage Brier rétrospectif léger de CAIRN original face à CUT, mais pas de gain directionnel ; rééquilibrage non concluant.
- [72 RETURN](experiments/20261206_s3r_exotic_return/REPORT.md) : 55,724 %, sous le témoin à trajectoire retournée (55,751 %), sans gain attribué face à CUT.
- [73 TERRACE](experiments/20261206_s3r_exotic_terrace/REPORT.md) : 55,66 % ; les plages haut–bas véritables font moins bien que les témoins à plages modifiées.
- [74 WALSH](experiments/20261206_s3r_exotic_walsh/REPORT.md) : 55,51 % à 16 composantes, 55,58 % à quatre et 55,17 % en version reconstructible.
- [75 PARITY](experiments/20261206_s3r_exotic_parity/REPORT.md) : 55,65 %, presque identique aux témoins décalé et permuté, sous CUT.
- [76 ESTUARY](experiments/20261206_s3r_exotic_estuary/REPORT.md) : 55,55 %, les déplacements de quantiles ne dépassent ni le socle regroupé ni CUT.
- [77 LANTERN](experiments/20261206_s3r_exotic_lantern/REPORT.md) : le graphe riche atteint 55,66 %, le graphe frugal 55,71 % sans dépassement de CUT.
- [78 HINGE](experiments/20261206_s3r_exotic_hinge/REPORT.md) : 55,713 %, la séparation ouverture/corps ne dépasse pas CUT (55,714 %).
- [79 AFTERSHOCK](experiments/20261206_s3r_exotic_aftershock/REPORT.md) : 55,62 %, les volumes post-choc ne dépassent ni les réaffectations ni CUT.
- [80 CORRIDOR](experiments/20261206_s3r_exotic_corridor/REPORT.md) : 55,669 % ; l'ordre causal bat son témoin permuté, mais pas CUT.
- [81 QUORUM](experiments/20261206_s3r_exotic_quorum/REPORT.md) : 55,479 % contre 55,714 % pour CUT; la moyenne des sous-échantillons fait moins mal que le token riche.
- [82 CADENCE](experiments/20261206_s3r_exotic_cadence/REPORT.md) : 55,606 % contre 55,714 % pour CUT; aucune valeur établie de l’interaction de régime.
- [83 RARITY](experiments/20261206_s3r_exotic_rarity/REPORT.md) : 55,707 % ; bat la fréquence marginale mais pas CUT.
- [84 POLAR](experiments/20261206_s3r_exotic_polar/REPORT.md) : 55,601 % ; pas d’effet fiable d’une polarité relative.
- [85 SILENCE](experiments/20261206_s3r_exotic_silence/REPORT.md) : 55,644 % ; l’ordre réel bat sa permutation sans dépasser CUT.
- [86 ABSORPTION](experiments/20261206_s3r_exotic_absorption/REPORT.md) : 55,656 % ; le volume sur les minutes plates ne bat pas le décalage.
- [87 SWITCHBOARD](experiments/20261206_s3r_exotic_switchboard/REPORT.md) : 55,609 % ; transitions prix-volume sans progrès sur le socle additif.
- [88 FACET](experiments/20261206_s3r_exotic_facet/REPORT.md) : 55,716 % ; +0,002 point sur CUT sans gain, sous les deux témoins.
- [89 PEBBLE](experiments/20261206_s3r_exotic_pebble/REPORT.md) : 55,504 % à quatre niveaux, −0,210 point face à CUT continu.
- [90 RECKON](experiments/20261206_s3r_exotic_reckon/REPORT.md) : audit de 250 vecteurs, 131 directions distinctes ; aucun progrès face à CUT après correction.
- [91 BRAIDLOOP](experiments/20261206_s3r_exotic_braidloop/REPORT.md) : qualification synthétique d’un jeton de pile, garde-fou nul satisfait ; aucun résultat BTC.
- [92 KNOTWORD](experiments/20261206_s3r_exotic_knotword/REPORT.md) : 55,708 % sur BTC à horizon H1, sans gain sur CUT.
- [93 OPENWORD](experiments/20261206_s3r_exotic_openword/REPORT.md) : 55,614 % ; les motifs non appariés ne font pas mieux que CUT.
- [94 HURDLE](experiments/20261206_s3r_exotic_hurdle/REPORT.md) : 55,671 % ; la factorisation mouvement × hausse ne dépasse pas CUT.
- [95 BIFURCATE](experiments/20261206_s3r_exotic_bifurcate/REPORT.md) : 55,681 % ; séparer les tailles n’améliore pas la cible directionnelle.
- [96 RIDGEFORM](experiments/20261206_s3r_exotic_ridgeform/REPORT.md) : 55,627 % ; l’ordre des courbures n’améliore pas le sens.
- [97 HARMONIC](experiments/20261206_s3r_exotic_harmonic/REPORT.md) : 55,677 % ; la concordance entre heures ne fait pas mieux que CUT.
- [98 ACCEL](experiments/20261206_s3r_exotic_accel/REPORT.md) : 55,463 % ; accélération relative sous la référence CUT.
- [99 TESSERACT](experiments/20261206_s3r_exotic_tesseract/REPORT.md) : 54,592 % à 4 096 mots théoriques ; seuls 217 à 243 apparaissent par pli TRAIN.
- [100 CENTURY](experiments/20261206_s3r_exotic_century/REPORT.md) : 289 décisions distinctes, aucun gain robuste sur CUT (55,71 %).
- [101 CAPACITY](experiments/20261206_s3r_exotic_capacity/REPORT.md) : meilleur réseau à 55,625 %, sous CUT Ridge à 55,714 % ; 3 tailles × 3 durées.
- [102 RHYTHM](experiments/20261206_s3r_exotic_rhythm/REPORT.md) : 55,7195 % contre 55,7143 % pour CUT, sans gain robuste.
- [103 BALANCE](experiments/20261206_s3r_exotic_balance/REPORT.md) : 55,4504 % pour les rangs pondérés par volume ; sous CUT et les témoins.
- [104 SESSION](experiments/20261206_s3r_exotic_session/REPORT.md) : 55,6811 % pour l’heure civile de New York, sous CUT et le témoin local décalé.
- [105 TURNSTILE](experiments/20261206_s3r_exotic_turnstile/REPORT.md) : 55,6690 % pour le volume relatif hebdomadaire, sous CUT.
- [106 LATTICE](experiments/20261206_s3r_exotic_lattice/REPORT.md) : 55,6583 % sur l’ordre des blocs, sous les deux témoins ; multiscale exploratoire 55,7290 %.
- [107 LATTICECHECK](experiments/20261206_s3r_exotic_latticecheck/REPORT.md) : le multi-échelles bat l’ordre inversé, mais ne bat pas robustement CUT ni le tri.
- [108 SEQUENCE](experiments/20261206_s3r_exotic_sequence/REPORT.md) : huit tokens, conv à porte 55,1782 %, rotation 55,1885 %, CUT 55,7143 %.
- [109 CLUSTER](experiments/20261206_s3r_exotic_cluster/REPORT.md) : 55,6575 % pour les grappes horaires contre 55,7143 % pour CUT.
- [110 COALITION](experiments/20261206_s3r_exotic_coalition/REPORT.md) : les quatre voix moyennées font 55,7019 %, sous CUT 55,7143 %.
- [111 SADDLE](experiments/20261206_s3r_exotic_saddle/REPORT.md) : 55,7411 % pour le chevauchement H1 contre 55,7143 % pour CUT.
- [112 RELIC-H1](experiments/20261206_s3r_exotic_relic_h1/REPORT.md) : 55,4155 % pour l’âge des extrêmes horaires contre 55,7143 % pour CUT.
- [113 GAP](experiments/20261206_s3r_exotic_gap/REPORT.md) : 55,7104 % pour les sauts d’ouverture H1 contre 55,7143 % pour CUT.
- [114 IMBALANCE](experiments/20261206_s3r_exotic_imbalance/REPORT.md) : 55,4595 % pour la logistique équilibrée contre 55,7143 % pour CUT Ridge.
- [115 CENSOR](experiments/20261206_s3r_exotic_censor/REPORT.md) : CUT à 54,3397 % lorsque les cinq dernières minutes sont masquées, contre 55,7143 % au complet.
- [116 TAIL](experiments/20261206_s3r_exotic_tail/REPORT.md) : restauration frugale à 54,5644 % depuis CENSOR 54,3397 %, CUT 55,7143 %.
- [117 LASTPRINT](experiments/20261206_s3r_exotic_lastprint/REPORT.md) : médiane à 54,9413 %, réinjection de l’écart à 54,9774 %, CUT 55,7143 %.
- [118 TERMINALVOL](experiments/20261206_s3r_exotic_terminalvol/REPORT.md) : 55,5744 % pour le contexte de volume à la clôture contre 55,7143 % pour CUT.
- [119 MAGNITUDE](experiments/20261206_s3r_exotic_magnitude/REPORT.md) : 55,1584 % pour le décodeur continu calibré contre 55,7143 % pour CUT Ridge.
- [120 ANCHORMARK](experiments/20261206_s3r_exotic_anchormark/REPORT.md) : le choix du prix de départ fait basculer le contraste +1,37 à −1,62 point ; objectif inchangé.
- [121 MARKBASE](experiments/20261206_s3r_exotic_markbase/REPORT.md) : écart de clôture frugal 55,0373 % contre base 55,0115 % et CUT 55,7143 %.
- [122 PERSISTENCE](experiments/20261206_s3r_exotic_persistence_check/REPORT.md) : le contraste plein–censuré depuis la vraie clôture passe de +3,57 (à 5 min) à +1,37 point (à 60 min).
- [123 OCCUPANCY](experiments/20261206_s3r_exotic_occupancy/REPORT.md) : 55,6530 % après ajout des durées de séjour, sous CUT 55,7143 %.
- [124 VOLSEASON](experiments/20261206_s3r_exotic_volseason/REPORT.md) : 55,5405 % avec le volume conditionné aux signes horaires, sous CUT 55,7143 % et les témoins.
- [125 SPLINEGATE](experiments/20261206_s3r_exotic_splinegate/REPORT.md) : plus de pentes sur CUT donne 55,5980 %, sous 55,7143 % et au niveau de la duplication linéaire appariée.
- [126 PACKET](experiments/20261206_s3r_exotic_packet/REPORT.md) : détails M1 multirésolution à 55,6572 %, sous CUT 55,7143 %.
- [127 SHADOWMASS](experiments/20261206_s3r_exotic_shadowmass/REPORT.md) : mèches M1 pondérées, 55,6804 %, sous CUT et les deux témoins.
- [128 REVISIT](experiments/20261206_s3r_exotic_revisit/REPORT.md) : les retours aux bandes autour du prix actuel donnent 55,6073 % contre 55,7143 % pour CUT.
- [129 DRIFTGRID](experiments/20261206_s3r_exotic_driftgrid/REPORT.md) : les droites causales multifenêtres donnent 55,5049 % contre 55,7143 % pour CUT.
- [130 NOISEWEIGHT](experiments/20261206_s3r_exotic_noiseweight/REPORT.md) : 55,6904 % en pondérant les heures calmes contre 55,7143 % pour CUT.
- [131 PREDICTIVEGRAM](experiments/20261206_s3r_exotic_predictivegram/REPORT.md) : les transitions à trois symboles donnent 55,5616 % contre 55,7143 % pour CUT.
- [132 CONTRIBUTION](experiments/20261206_s3r_exotic_contribution/REPORT.md) : +1,05 point sur +1,37 provient des mouvements supérieurs au rythme récent, sans modification de cible.
- [XV01 CROSSVENUE](experiments/20261206_s3r_exotic_crossvenue/REPORT.md) : 830 heures appariées, 92,41 % d’accord des directions, absence d’avantage plein–censuré sur les deux marchés dans ce petit lot.
- [133 JOINTSTATE](experiments/20261206_s3r_exotic_jointstate/REPORT.md) : l’alphabet signe × amplitude donne 55,5015 %, sous CUT 55,7143 %.
- [XV02 Binance](experiments/20261206_s3r_exotic_binance_full/REPORT.md) : 38 110 heures appariées ; avantage plein–censuré +0,68 point Binance, +1,50 Bitstamp.
- [XV03 Coinbase](experiments/20261206_s3r_exotic_coinbase_more/REPORT.md) : 3 320 heures supplémentaires appariées ; avantage +0,85 point Coinbase, +2,85 Bitstamp.
- [134 BASIS-H1](experiments/20261206_s3r_exotic_basis_h1/REPORT.md) : les écarts Binance donnent 55,09 %, contre 55,11 % avec TRAIN égal et 55,71 % pour CUT complet.
- [135 BASISCORR-H1](experiments/20261206_s3r_exotic_basiscorr_h1/REPORT.md) : correction interplaces de CUT à 55,7638 % (+0,0495 point), gain non établi.
- [136 TAKERFLOW-H1](experiments/20261206_s3r_exotic_takerflow_h1/REPORT.md) : le flux initiateur Binance donne 55,6735 % contre 55,7143 % pour CUT.
- [137 DOUBLEMARK-H1](experiments/20261206_s3r_exotic_doublemark/REPORT.md) : le mélange des labels Bitstamp et Binance donne 55,6323 % contre 55,7143 % pour CUT.
- [138 COTRAIN-H1](experiments/20261206_s3r_exotic_cotrain/REPORT.md) : deux courbes à TRAIN donnent 54,9859 % contre 55,0115 % pour la même grammaire sur Bitstamp.
- [139 BINANCEMARK-H1](experiments/20261206_s3r_exotic_binancemark/REPORT.md) : à Binance, l'écart plein–censuré passe de +1,13 à −0,66 point si seul le départ est lissé.
- [140 MINUTEPAIR](experiments/20261206_s3r_exotic_minutepair/REPORT.md) : sur 1 778 heures ajustables, 55,94 % contre CUT 56,24 % ; écart minute Binance sans gain établi.
- [141 DISCORDGATE](experiments/20261206_s3r_exotic_discordgate/REPORT.md) : 55,731 % vs 55,714 %, ni gain au-dessus de CUT ni amélioration sur le témoin décalé.
- [142 DIEDRE](experiments/20261206_s3r_exotic_diedre/REPORT.md) : le token non commutatif distingue l'ordre en fixture ; 55,67 % sur BTC contre 55,71 % pour CUT.
- [143 ACCORDAGE](experiments/20261206_s3r_exotic_accordage/REPORT.md) : l’arche se réduit à une mesure de courbure centrale ; +0,0023 point face à CUT, aucun gain établi.
- [144 FAN](experiments/20261206_s3r_exotic_fan/REPORT.md) : les rayons de support et âges donnent 55,57 %, sous CUT 55,71 % et presque au niveau du témoin réordonné.
- [145 SIEVE](experiments/20261206_s3r_exotic_sieve/REPORT.md) : le tamis morphologique atteint 55,68 %, sous CUT 55,71 % ; un champ du témoin linéaire est dégénéré.
- [146 PAV](experiments/20261206_s3r_exotic_pav/REPORT.md) : les projections monotones reconstruisent mieux ; 55,33 % en direction, sous CUT 55,71 %.
- [147 BISPECTRE](experiments/20261206_s3r_exotic_bispectre/REPORT.md) : les interactions de phase changent une décision sur 43 800 (+0,0023 point), sans gain établi.
- [148 BISCALE](experiments/20261206_s3r_exotic_biscale/REPORT.md) : standardiser change 2 003 décisions, sans gain de direction (55,56 % contre 55,71 %).
- [149 TRICOLOUR](experiments/20261206_s3r_exotic_tricolour/REPORT.md) : le vote journalier USD/EUR/USDT donne 55,64 % contre CUT 55,71 %, pas de gain.
- [150 SYNCOPATION](experiments/20261206_s3r_exotic_syncopation/REPORT.md) : les accents à contretemps donnent 55,67 % contre CUT 55,71 %.
- [151 POLYRHYTHM](experiments/20261206_s3r_exotic_polyrhythm/REPORT.md) : le décalage prix–volume donne 55,65 %, sous CUT 55,71 %.
- [152 NETWORKGATE](experiments/20261206_s3r_exotic_networkgate/REPORT.md) : le régime d’activité on-chain donne 55,51 %, sous CUT 55,71 %.
- [153 OMISSION](experiments/20261206_s3r_exotic_omission/REPORT.md) : le modèle prévoit mieux les impulsions de volume ; 55,67 % en direction, sous CUT 55,71 %.
- [154 LEDGER150](experiments/20261206_s3r_exotic_ledger150/REPORT.md) : 330 vecteurs, 193 décisions distinctes ; aucun gain simultané face à CUT en direction ou Brier.
- [155 SETTLEMENT](experiments/20261206_s3r_exotic_settlement/REPORT.md) : les taux réglés du perpétuel donnent 55,699 % contre 55,714 % sur la cible spot.
- [156 HULL](experiments/20261206_s3r_exotic_hull/REPORT.md) : l’enveloppe convexe donne 55,701 % contre 55,714 % pour CUT, sans gain.
- [157 RESERVOIR](experiments/20261206_s3r_exotic_reservoir/REPORT.md) : les mémoires à 4/16/64 champs donnent 55,28/55,40/55,28 %, sous CUT 55,71 %.
- [158 ERRORMEMORY](experiments/20261206_s3r_exotic_errormemory/REPORT.md) : corriger avec les erreurs passées donne 55,654 %, sous CUT 55,714 %.
- [159 SHADOWBRIDGE](experiments/20261206_s3r_exotic_shadowbridge/REPORT.md) : les ponts inclinés obtiennent 55,710 %, à 0,004 point sous CUT.
- [160 TRIMETRE](experiments/20261206_s3r_exotic_trimetre/REPORT.md) : l’asymétrie des retards entre places donne 55,703 %, sous CUT 55,714 %.
- [161 LIQUIDCLOCK](experiments/20261206_s3r_exotic_liquidclock/REPORT.md) : les quarts de volume de l’heure donnent 55,661 %, sous CUT 55,714 %.
- [162 PALISADE](experiments/20261206_s3r_exotic_palisade/REPORT.md) : les sorties et retours dans la bande donnent 55,592 %, sous CUT 55,714 %.
- [163 ODDSINDEX](experiments/20261206_s3r_exotic_oddsindex/REPORT.md) : la dynamique de conviction donne 55,710 %, à 0,004 point sous CUT.
- [164 DAYSHIFT](experiments/20261206_s3r_exotic_dayshift/REPORT.md) : les plages civiles locales donnent 55,648 %, sous CUT 55,714 %.
- [165 BACKGRAFT](experiments/20261206_s3r_exotic_backgraft/REPORT.md) : le contexte quotidien atteint 55,761 %, +0,047 point non confirmé face à CUT.
- [166 STENCIL](experiments/20261206_s3r_exotic_stencil/REPORT.md) : les noyaux à longue mémoire donnent 55,426 %, sous CUT 55,714 %.
- [167 ACCELERANDO](experiments/20261206_s3r_exotic_accelerando/REPORT.md) : 55,716 % contre 55,714 % ; accélération des battements sans gain établi.
- [168 THINWICK](experiments/20261206_s3r_exotic_thinwick/REPORT.md) : mèches séparées par volume, 55,681 % contre 55,714 % pour CUT.
- [169 INLAY](experiments/20261206_s3r_exotic_inlay/REPORT.md) : coïncidences d’impulsions inter-échelles, 55,691 % contre 55,714 % pour CUT.
- [170 RESOLUTION-H1](experiments/20261206_s3r_exotic_resolution/REPORT.md) : les trois variantes récentes n’ont pas assez de décisions différentes pour approcher 60 % sur cette cohorte.
- [171 CROSSCUT-H1](experiments/20261206_s3r_exotic_crosscut/REPORT.md) : 275 champs, 55,658 % contre 55,714 % pour CUT.
- [172 FEARLAG](experiments/20261206_s3r_exotic_fearlag/REPORT.md) : le VIX retardé donne 55,695 % contre 55,714 % pour CUT.
- [173 TUPLET](experiments/20261206_s3r_exotic_tuplet/REPORT.md) : surprise du dernier signe, 55,600 % contre 55,714 % pour CUT.
- [174 COUNTERMOVE](experiments/20261206_s3r_exotic_countermove/REPORT.md) : excursions adverses, 55,692 % contre 55,714 % pour CUT.
- [175 REFRACT](experiments/20261206_s3r_exotic_refract/REPORT.md) : le désaccord de deux regards donne 55,566 %, sous CUT 55,714 %.
- [176 ETHLEAD-H1](experiments/20261206_s3r_exotic_ethlead/REPORT.md) : le contexte ETH/BTC donne 55,615 %, sous CUT 55,714 %.
- [177 FIRN](experiments/20261207_s3r_exotic_firn/REPORT.md) : recouvrement des couches, 55,618 % contre 55,714 % pour CUT.
- [178 QUARRY-H1](experiments/20261207_s3r_exotic_quarry/REPORT.md) : sélection temporelle de coefficients, 55,529 % contre 55,714 % pour CUT.
- [179 SLIP-H1](experiments/20261207_s3r_exotic_slip/REPORT.md) : l'ordre relatif des impulsions donne 55,684 % contre 55,714 % pour CUT.
- [180 HAMMING](experiments/20261207_s3r_exotic_hamming/REPORT.md) : le dictionnaire correcteur donne 55,603 % contre 55,714 % pour CUT.
- [181 POLARITY](experiments/20261207_s3r_exotic_polarity/REPORT.md) : divergences entre prix et flux initiateur Binance, 55,700 % contre 55,714 % pour CUT.
- [182 TESSELLA](experiments/20261207_s3r_exotic_tessella/REPORT.md) : les rangs relatifs à la volatilité donnent 55,542 % contre 55,714 % pour CUT.
- [183 MASKLEX](experiments/20261207_s3r_exotic_masklex/REPORT.md) : le lexique par mots masqués donne 55,426 % contre 55,714 % pour CUT.
- [184 CARRYCLASH](experiments/20261207_s3r_exotic_carryclash/REPORT.md) : le couplage prix spot–financement donne 55,677 % contre 55,714 % pour CUT.
- [185 FEDPULSE](experiments/20261207_s3r_exotic_fedpulse/REPORT.md) : après 39 réunions ordinaires du FOMC, +0,009 point non confirmé face à CUT ; 12 décisions changées.
- [186 BRIDGEFX](experiments/20261207_s3r_exotic_bridgefx/REPORT.md) : fixtures passées ; source BCE indisponible, aucun score marché.
- [187 OCTAVE](experiments/20261207_s3r_exotic_octave/REPORT.md) : les rapports d’amplitudes lus par octaves donnent 55,699 % contre 55,714 % pour CUT.
- [188 UNION](experiments/20261207_s3r_exotic_union/REPORT.md) : le consensus fait 55,647 % contre 55,714 % pour CUT ; plafond du choix à cible connue 61,19 %, pas une prévision.
- [189 ARBITER](experiments/20261207_s3r_exotic_arbiter/REPORT.md) : +0,045 point non confirmé face à CUT ; 507 corrections et 493 détériorations.
- [190 ETHPHASE](experiments/20261207_s3r_exotic_ethphase/REPORT.md) : ETH/BTC horaire 55,637 % contre 55,714 % pour CUT, 24 mois vérifiés.
- [191 DITHER-H1](experiments/20261207_s3r_exotic_dither/REPORT.md) : le bruit partagé des clôtures M1 donne 55,682 % contre 55,714 % pour CUT.
- [192 REWIND](experiments/20261207_s3r_exotic_rewind/REPORT.md) : les rangs aux heures correspondantes donnent 55,624 % contre 55,714 % pour CUT.
- [193 MINIMAX-H1](experiments/20261207_s3r_exotic_minimax/REPORT.md) : les poids par période difficile donnent 55,583 % contre 55,714 % pour CUT.
- [194 WINDING-H1](experiments/20261207_s3r_exotic_winding/REPORT.md) : les tours du chemin minute prix-volume donnent 55,449 % contre 55,714 % pour CUT.
- [195 TREASURY-H1](experiments/20261207_s3r_exotic_treasury/REPORT.md) : le contexte de taux modulé par BTC donne 55,757 % contre 55,714 % pour CUT, sans gain établi.
- [196 ELASTIC-H1](experiments/20261207_s3r_exotic_elastic/REPORT.md) : l’alignement déformable des motifs minutes donne 55,545 % contre 55,714 % pour CUT.
- [197 TRADEFOOT](experiments/20261207_s3r_exotic_tradefoot/REPORT.md) : le flux selon la taille moyenne des échanges donne 55,684 % contre 55,714 % pour CUT.
- [198 SURVIVAL](experiments/20261207_s3r_exotic_survival/REPORT.md) : l’âge du régime autour de la médiane donne 55,573 % contre 55,714 % pour CUT.
- [199 COUNTERPOINT](experiments/20261207_s3r_exotic_counterpoint/REPORT.md) : le flux en réponse au prix donne 55,695 % contre 55,714 % pour CUT.
- [200 CIRCUIT](experiments/20261207_s3r_exotic_circuit/REPORT.md) : 617 suites de décisions distinctes, 95 pouvant en théorie corriger assez d’erreurs, aucun gain établi.
- [201 BLINDSPOT](experiments/20261207_s3r_exotic_blindspot/REPORT.md) : la mémoire causale des erreurs donne 55,626 % contre 55,714 % pour CUT.
- [202 BIFURCATION](experiments/20261207_s3r_exotic_bifurcation/REPORT.md) : les rapports entre branches donnent 55,622 % contre 55,714 % pour CUT.
- [203 SHOCKABSORB](experiments/20261207_s3r_exotic_shockabsorb/REPORT.md) : 44 champs sur la réponse au choc 55,555 %, 8 champs 55,624 %, CUT 55,714 %.
- [204 CAMSHAFT](experiments/20261207_s3r_exotic_camshaft/REPORT.md) : le nombre d’exécutions comme horloge donne 55,676 % contre 55,714 % pour CUT.
- [205 SIEVE-BLOCK](experiments/20261207_s3r_exotic_sieve/REPORT.md) : le retrait de blocs donne 55,669 % contre 55,714 % pour CUT.
- [206 SLIPKNOT](experiments/20261207_s3r_exotic_slipknot/REPORT.md) : le dénouement des écarts entre places donne 55,673 % contre 55,714 % pour CUT.
- [207 PARALLAX](experiments/20261207_s3r_exotic_parallax/REPORT.md) : supervision auxiliaire H3 ; modèles compact 55,302 % et large 55,238 %, sous CUT 55,714 %.
- [208 FRICTIONGATE](experiments/20261207_s3r_exotic_frictiongate/REPORT.md) : le couplage relatif prix–volume donne 55,659 % contre 55,714 % pour CUT.
- [209 HARMONIC](experiments/20261207_s3r_exotic_harmonic/REPORT.md) : le tempo entre accents donne 55,612 % contre 55,714 % pour CUT.
- [210 LIMEN](experiments/20261207_s3r_exotic_limen/REPORT.md) : le flux Binance reconnaît 240 erreurs mais dégrade 238 réponses ; 55,722 % contre 55,714 % sans gain établi.
- [211 DOLLARPULSE](experiments/20261207_s3r_exotic_dollarpulse/REPORT.md) : le dollar large de la Fed donne 55,666 % contre 55,714 % pour CUT.
- [212 BACKPRESSURE](experiments/20261207_s3r_exotic_backpressure/REPORT.md) : les séries de désaccords prix–flux donnent 55,679 % contre 55,714 % pour CUT.
- [213 GLYPHMATCH](experiments/20261207_s3r_exotic_glyphmatch/REPORT.md) : le dictionnaire symétrique donne 55,564 % contre 55,714 % pour CUT.
- [214 FRACTURE](experiments/20261207_s3r_exotic_fracture/REPORT.md) : le volume à la rupture de prix donne 55,686 % contre 55,714 % pour CUT.
- [215 CALENDARFOLD](experiments/20261207_s3r_exotic_calendarfold/REPORT.md) : le contexte de bord du mois UTC donne 55,645 % contre 55,714 % pour CUT.
- [216 WTIDELTA](experiments/20261207_s3r_exotic_wtidelta/REPORT.md) : le pétrole spot WTI donne 55,703 % contre 55,714 % pour CUT.
- [217 HYSTERESIS](experiments/20261207_s3r_exotic_hysteresis/REPORT.md) : le dernier choc hors seuil donne 55,606 % contre 55,714 % pour CUT.
- [218 HALFWAVE](experiments/20261207_s3r_exotic_halfwave/REPORT.md) : l’énergie dissymétrique pondérée par activité donne 55,669 %, sous CUT 55,714 %.
- [219 SPREADSHADOW](experiments/20261207_s3r_exotic_spreadshadow/REPORT.md) : le mouvement relatif ETH/BTC résiduel donne 55,684 %, sous CUT 55,714 %.
- [220 POLYMETER](experiments/20261207_s3r_exotic_polymeter/REPORT.md) : les horloges prix/volume indépendantes donnent 55,664 %, sous CUT 55,714 %.
- [221 LENS](experiments/20261207_s3r_exotic_lens/REPORT.md) : les nombres ronds USD donnent 55,681 %, sous CUT 55,714 % et les deux grilles témoins.

## Index historique
- [A3C_RESULTS_20261025.md](../research/architecture_comparison/A3C_RESULTS_20261025.md)
- [STAGE4_REPORT_20261025.md](../research/benchmark_synthetic/STAGE4_REPORT_20261025.md)
- [A7_H1_REAL_RESULTS_20261025.md](../research/btc_h1_m1/A7_H1_REAL_RESULTS_20261025.md)
- [A7_H1_REGIMES_REAL_RESULTS_20261025.md](../research/btc_h1_m1/A7_H1_REGIMES_REAL_RESULTS_20261025.md)
- [A7_M1_REAL_RESULTS_20261025.md](../research/btc_h1_m1/A7_M1_REAL_RESULTS_20261025.md)
- [D1_H1_M1_REAL_RESULTS_20261026.md](../research/btc_h1_m1/D1_H1_M1_REAL_RESULTS_20261026.md)
- [REAL_PUBLIC_BTC_RESULTS_20261026.md](../research/data/REAL_PUBLIC_BTC_RESULTS_20261026.md)
- [S2B_REAL_PUBLIC_144_RESULTS_20261026.md](../research/data/S2B_REAL_PUBLIC_144_RESULTS_20261026.md)
- [A5_RESULTS_20261025.md](../research/hybrid_controls/A5_RESULTS_20261025.md)
- [STAGE3_REPORT_20261025.md](../research/market_data_contract/STAGE3_REPORT_20261025.md)
- [S1_SIGN_COLLAPSE_REAUDIT_20261026.md](../research/scaling_study/S1_SIGN_COLLAPSE_REAUDIT_20261026.md)
- [S3_1A_REAL_288_RESULTS_20261026.md](../research/token_grammar/S3_1A_REAL_288_RESULTS_20261026.md)
- [S3_1B_REAL_432_RESULTS_20261026.md](../research/token_grammar/S3_1B_REAL_432_RESULTS_20261026.md)
- [S3_1B_REAL_PILOT_RESULTS_20261026.md](../research/token_grammar/S3_1B_REAL_PILOT_RESULTS_20261026.md)
- [S3_1C_REAL_81_RESULTS_20261026.md](../research/token_grammar/S3_1C_REAL_81_RESULTS_20261026.md)
- [S3_1D_REAL_135_RESULTS_20261026.md](../research/token_grammar/S3_1D_REAL_135_RESULTS_20261026.md)
- [S3_1E_REAL_81_RESULTS_20261026.md](../research/token_grammar/S3_1E_REAL_81_RESULTS_20261026.md)
- [S3_1F_REAL_81_RESULTS_20261026.md](../research/token_grammar/S3_1F_REAL_81_RESULTS_20261026.md)
- [S3_1G_REAL_108_RESULTS_20261026.md](../research/token_grammar/S3_1G_REAL_108_RESULTS_20261026.md)
- [S3_1_REAL_PILOT_RESULTS_20261026.md](../research/token_grammar/S3_1_REAL_PILOT_RESULTS_20261026.md)
- [A8_EVIDENCE_20261025.md](../research/trame_lab/A8_EVIDENCE_20261025.md)
- [EVIDENCE_REPORT_20261025.md](../research/trame_lab/EVIDENCE_REPORT_20261025.md)
- [POC0 résultats](../research/trame_poc0/results/summary.json) et [mesures](../research/trame_poc0/results/measurements.json).

## Archives manquantes
S3.1G : run [40329836255](https://github.com/goldaj/trame-chartist-research/actions/runs/40329836255), code exécuté d2db41a6cce09067e168ab4082c4c713b2d1d153 ; 4/4 jobs success, artefacts non listés lors de la revue du 29/11. Les quatre hashes JSON historiques et le tableau sont dans [le rapport](../research/token_grammar/S3_1G_REAL_108_RESULTS_20261026.md). Les fichiers ZIP historiques (par exemple S3.1F) sont à récupérer auprès de l'agent/poste qui dispose encore des exports ; aucune copie exploitable retrouvée dans la bibliothèque lors de cette passe. Ne pas recréer des résultats manquants ou prétendre les avoir vérifiés.

## Règles pour les prochaines campagnes
Créer `results/experiments/<date>_<id>/` avec un manifeste, le protocole figé (ou lien SHA), commande exacte, commit propre, versions de Python/bibliothèques, hardware, paramètres/graines, partitions et cohorte, empreintes des données disponibles, poids initiaux et finaux/checkpoints, métriques appariées, couverture, échecs et limites. Utiliser [le modèle de manifeste](manifest.template.json). Dans `files`, renseigner pour chaque fichier un chemin relatif au dossier des preuves, son nombre d'octets `bytes` et son `sha256` (minuscules). Les chemins doivent être uniques et ne jamais traverser le dossier ni suivre un lien symbolique. Conserver sorties détaillées et analyses, pas uniquement une moyenne ou une capture. Séparer résultats artificiels, réels exploratoires et confirmatoires ; distinguer nombre de modèles, checkpoints et scores dépendants.

Pour les petits fichiers publiables : commit sur main après contrôle de confidentialité/licences. Pour poids, archives volumineuses ou sensibles : stockage durable privé approuvé, manifeste public limité aux métadonnées non sensibles et référence privée si autorisée. Les artefacts CI sont temporaires et ne sont jamais l'unique copie. Vérifier SHA-256 des fichiers sources ET archive, taille, accès et relecture avant de déclarer l'archivage achevé. Si absent : état explicite `MISSING`, personne/agent susceptible de le posséder et tâche de récupération ; aucun résultat inventé.

## Vérification mécanique avant archivage

Pour une copie locale autorisée des preuves, une fois le manifeste rempli :

~~~bash
python -m research.evidence_archive /chemin/manifest.json --root /chemin/preuves
~~~

Le vérificateur refuse les listes vides, chemins dangereux, fichiers manquants, tailles et SHA-256 incorrects. Il lit uniquement les fichiers explicitement listés. Il ne valide ni le contenu scientifique, ni la provenance des prix, ni l'existence d'une copie distante. Le contrôle des droits et la relecture depuis le stockage durable restent obligatoires ; inscrire le résultat dans le manifeste. Ne pas exécuter sur un corpus de test gelé ni publier des données sensibles.

Ne pas publier de données privées, labels réservés, secrets ou données/poids sans droits. Pas de nouvelle campagne sans autorisation.
