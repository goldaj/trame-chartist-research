# H+1 — CUT change peu de décisions, mais en corrige plus qu’il n’en abîme

Relecture des mêmes 43 800 prévisions gelées, pas un nouveau backtest. CUT atteint **55,714 %** ; les témoins durée médiane et tirée, **55,535 %** et **55,495 %**.

| Témoin | Décisions changées | Réparées / dégradées | Gain Brier total | Si décision diffère | Si décision identique |
|---|---:|---:|---:|---:|---:|
| Médiane | 909 | 496 / 413 | −2,60×10⁻⁵ | +0,95×10⁻⁵ | −3,54×10⁻⁵ |
| Tirée | 1 006 | 553 / 453 | −3,93×10⁻⁵ | +1,46×10⁻⁵ | −5,39×10⁻⁵ |

Un gain positif de Brier favorise CUT. La décomposition, additive à l’arrondi près, montre que les cas où CUT garde la même décision effacent le petit gain probabiliste apporté par les bascules. Les IC descriptifs 95 % par semaines, stratifiés par année, incluent zéro pour le **Brier total** face aux deux témoins. 265 blocs. Ce n’est ni une mesure de calibration seule ni une autorisation de sélectionner a posteriori le groupe de désaccords. L’avantage directionnel historique est inchangé ; aucune nouvelle validation indépendante ni réserve consultée.

Gel `b07ea549c4dfd9104aa342371b2f7d70d323ab87`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py CHEMIN_PRÉVISIONS_CUT_GELÉES` ; entrée non publiée.
