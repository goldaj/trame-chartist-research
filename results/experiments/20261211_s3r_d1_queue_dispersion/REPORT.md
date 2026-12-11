# D1-1037 — Dispersion à première excursion primitive

Précontrôle UTC, fixture et deux relectures identiques. **224 clôtures** sur 1 826 origines, **91 fenêtres de douze jours disjointes**. TRAIN principal 159 motifs dont 69 fenêtres disjointes.

Précision équilibrée **54,249 %** contre **54,521 % TWIN** (IC apparié [−1,268 ; +0,746] point), **54,368 %** pour les mêmes durée/sens/profondeur sans dispersion, et **54,647 %** pour la durée seule. Le champ quadratique dégrade donc les bras frugaux en brut. Le dépassement nominal de la durée seule est de +0,127 point et ne prouve pas une amélioration ; à auditer sans sélection (périodes et IC). Brier 0,247649 candidat contre 0,247736 TWIN mais 0,247630 pour la durée seule. TRAIN avec 2012 : 54,105 %. Variante sur les frontières de premier retour, pas d’incrément canonique.

Rejeu : `PYTHONPATH=. python research/token_grammar/queue_dispersion_d1_1037.py /tmp/trame-d1-1037`. Les prédictions par cas restent privées, réserve fermée.
