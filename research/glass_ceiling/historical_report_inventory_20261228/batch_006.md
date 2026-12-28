# Relecture étendue 006 — rangs 101–120

Snapshot `2e8db81b333f3fc7afa33aa2eb24cf7d0d4778a4`. 20 rapports lus intégralement, blobs conformes. 19 historiques, un synthétique. Les mentions de cohortes communes sont complétées par les protocoles épinglés BRAID, BRIDGE, CALIBRE et COUPLE. Pas de nouvelle vérification de droits, de prix, de scores historiques reproduits, de calcul sur la réserve ou de backtest.

- 101. [20261206_s3r_exotic_braid](../../../results/experiments/20261206_s3r_exotic_braid/REPORT.md) : Signature tensorielle : inversion simultanée TRAIN/test permute les axes sous Ridge symétrique, donc ne détruit pas l’ordre. Le contrôle par corde droite est distinct ; pas de gain attribué.
- 102. [20261206_s3r_exotic_braidloop](../../../results/experiments/20261206_s3r_exotic_braidloop/REPORT.md) : Fixture synthétique de boucles imbriquées : mêmes résumés mais nombre de fermetures distinct, cible injectée récupérable et contrôle nul. Aucun marché testé.
- 103. [20261206_s3r_exotic_bridge](../../../results/experiments/20261206_s3r_exotic_bridge/REPORT.md) : Comparaison encodages historiques au même Ridge : ne confondre ni les champs terminaux ni leurs scores avec les Transformers originaux ; pas de gain vs ORBIT.
- 104. [20261206_s3r_exotic_cadence](../../../results/experiments/20261206_s3r_exotic_cadence/REPORT.md) : Interagir récupération et rythme passé n’améliore pas le terme additif ni le témoin inversé.
- 105. [20261206_s3r_exotic_cairn](../../../results/experiments/20261206_s3r_exotic_cairn/REPORT.md) : Densité de clôtures pondérée par volume ne dépasse pas clairement rang seul ni poids égaux ; Brier différent de direction.
- 106. [20261206_s3r_exotic_calendar](../../../results/experiments/20261206_s3r_exotic_calendar/REPORT.md) : Effet horaire UTC exploratoire, semaine seule n’apporte pas de gain net ; bloc déphasé est un vrai contrôle.
- 107. [20261206_s3r_exotic_calibre](../../../results/experiments/20261206_s3r_exotic_calibre/REPORT.md) : Changer Ridge pour logistique équilibrée à entrées constantes n’établit aucun gain. Restaurer le prior avant comparer Brier.
- 108. [20261206_s3r_exotic_capacity](../../../results/experiments/20261206_s3r_exotic_capacity/REPORT.md) : Budget MLP accru, représentation et cohorte fixes : pas de dépassement établi du Ridge CUT, y compris Brier.
- 109. [20261206_s3r_exotic_censor](../../../results/experiments/20261206_s3r_exotic_censor/REPORT.md) : Censurer les minutes terminales à cible fixe dégrade CUT. Ablations de forme et prix terminal ne sont pas des prévisions précoces.
- 110. [20261206_s3r_exotic_chord](../../../results/experiments/20261206_s3r_exotic_chord/REPORT.md) : Résidus autour de la droite du mouvement moins bons que rendement non corrigé de même largeur ; ne pas assimiler enrichissement à remplacement.
- 111. [20261206_s3r_exotic_chorus](../../../results/experiments/20261206_s3r_exotic_chorus/REPORT.md) : Accord multi-échelle comparé aux marges indépendantes et inversion alternée ; avantage non attribué.
- 112. [20261206_s3r_exotic_cluster](../../../results/experiments/20261206_s3r_exotic_cluster/REPORT.md) : Grappe des gros chocs et temps d’espacement comparés à inversion et top modules ; pas de gain.
- 113. [20261206_s3r_exotic_coalition](../../../results/experiments/20261206_s3r_exotic_coalition/REPORT.md) : Fusion de quatre experts proches : faible diversité de décisions, moyenne et vote ne dépassent pas CUT.
- 114. [20261206_s3r_exotic_compass](../../../results/experiments/20261206_s3r_exotic_compass/REPORT.md) : Référence des mêmes heures passées, contre références décalées : pas d’avantage robuste, distinct de l’effet direct de l’heure.
- 115. [20261206_s3r_exotic_contribution](../../../results/experiments/20261206_s3r_exotic_contribution/REPORT.md) : Contribution du gain terminal surtout sur grandes amplitudes réalisées, calcul à dénominateurs de classe globaux. Amplitude future : diagnostic non causal.
- 116. [20261206_s3r_exotic_corridor](../../../results/experiments/20261206_s3r_exotic_corridor/REPORT.md) : Excursions ordonnées battent permutation locale mais pas CUT ni centre médian de façon établie.
- 117. [20261206_s3r_exotic_cotrain](../../../results/experiments/20261206_s3r_exotic_cotrain/REPORT.md) : Co-entraînement deux places à poids total un par heure ; duplication témoin ; pas de gain. Source Binance mentionnée, aucun chiffre reproduit.
- 118. [20261206_s3r_exotic_countermove](../../../results/experiments/20261206_s3r_exotic_countermove/REPORT.md) : Retournement des rendements conserve exactement maximum de somme adverse contiguë ; témoin d’ordre n’élimine pas ce champ. Tolérance numérique nécessaire.
- 119. [20261206_s3r_exotic_couple](../../../results/experiments/20261206_s3r_exotic_couple/REPORT.md) : Volume total signé par retour n’est pas flux agresseur ; prix seul et volume décalé à marges fixes écartent attribution.
- 120. [20261206_s3r_exotic_crossvenue](../../../results/experiments/20261206_s3r_exotic_crossvenue/REPORT.md) : Lot interplaces Coinbase/Bitstamp apparié : gain complet vs censuré absent même sur Bitstamp local ; aucune attribution au transfert.

## Patterns utiles

- Un témoin qui transforme simultanément TRAIN et SCORE peut être un renommage exact de l’espace des entrées. BRAID et COUNTERMOVE en donnent deux mécanismes mathématiquement différents. Certifier l'information vraiment retirée avant fit.
- CENSOR et CONTRIBUTION : dissocier gain lié au terminal et diagnostic conditionné par une réponse future. Ne pas utiliser l'amplitude réalisée pour choisir le modèle.
- CALENDAR explique une composante exploratoire par l'heure même ; COMPASS ne justifie pas les comparaisons aux mêmes heures des jours antérieurs. CAPACITY et COALITION rappellent que calcul supplémentaire et experts corrélés ne créent pas d'information.
- BRAIDLOOP est une démonstration de sensibilité synthétique, pas une preuve de transport. CROSSVENUE exige d'abord la parité appariée sur la place de référence.
