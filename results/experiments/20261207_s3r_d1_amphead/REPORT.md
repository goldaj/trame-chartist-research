# D1-235 AMPHEAD : prédire aussi l’amplitude ne change aucune décision du réseau

[Protocole](../../../research/s3r_d1/PROTOCOL_235_AMPHEAD.md) gelé à `3d66613c45d6c82090cfdf2f2cf70e8860cc0096` ; 74 paramètres, 80 pas CPU, trois marges et deux sorties. Le seuil d'amplitude auxiliaire est calculé dans TRAIN seulement. Le premier essai local s’est arrêté avant entraînement sur une assertion de cohorte ; l’appariement exact à TWIN a été corrigé puis vérifié avant les deux replays.

AMPHEAD, auxiliaire désactivé et auxiliaire tourné donnent tous **54,328 %** contre **54,521 % TWIN** et **54,088 %** pour la surcouche linéaire. Les trois réseaux changent exactement les mêmes 210 décisions vs TWIN ; écarts de probabilité max 6,20×10⁻⁶ et 4,77×10⁻⁶ pour les témoins. Brier du candidat 0,248120 vs TWIN 0,247736. IC95 % apparié vs TWIN [−1,845 ; +1,471] points. L’auxiliaire ne gagne ni contre TWIN ni contre son propre témoin, sur ce montage et cette cohorte.

`python -m research.s3r_d1.amphead_d1_235 --out daily235` ; deux replays CPU identiques. 1 826 jours Bitstamp 2017–21 ; 56 mois avec calibrage éligible. Aucun vecteur individuel publié ni réserve ouverte.
