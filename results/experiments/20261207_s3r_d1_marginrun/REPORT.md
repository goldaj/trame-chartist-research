# D1-244 MARGINRUN : le petit gain ne s’attribue pas à la persistance seule

[Protocole](../../../research/s3r_d1/PROTOCOL_244_MARGINRUN.md) gelé à `a0271de30608b7449c04d498962ea175d232ed0e` ; ablation de LONGRUN avec mêmes dates, fenêtres, sources et prédictions de la version conjointe, vérifiée bit à bit. 1 430 jours ajustés sur 1 826 ; TWIN inchangé ailleurs.

La version conjointe donne **54,800 %** (26 changements), les marges seules **54,681 %** (22), la persistance seule **54,554 %** (18) et **TWIN 54,521 %**. L'avantage version conjointe – marges seules est +0,119 point brut, IC95 % apparié [−0,292 ; +0,554] point. Les marges seules conservent une partie du petit écart, et la persistance seule n’en conserve presque rien. Pas de gain qualifié, pas d’attribution ni de nouvelle validation indépendante.

`python -m research.s3r_d1.marginrun_d1_244 --out daily244` ; deux replays CPU identiques. Aucun vecteur individuel publié ni réserve ouverte.
