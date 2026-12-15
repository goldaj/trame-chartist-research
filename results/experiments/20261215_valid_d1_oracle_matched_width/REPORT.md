# VALID · Trois experts suffisent à un oracle, aucun vote ne bat TWIN

Les **84 triplets** de la grille de neuf branches offrent un plafond au-dessus de 60 % les deux années si le sélecteur connaît déjà les réponses. À l'inverse, aucun des 84 votes ne bat TWIN sur l’une ou l’autre année : le meilleur point de vote vaut 56,313 % en 2020 et 55,594 % en 2021, sous 56,696 % et 55,838 %.

| Type de triplet à largeur identique | Oracle médian 2020 | Oracle médian 2021 | Vote médian 2021 |
|---|---:|---:|---:|
| Même capacité, trois périodes (3) | 64,868 % | 63,534 % | 53,640 % |
| Même période, trois capacités (3) | 68,347 % | 63,571 % | 52,821 % |
| Trois périodes et trois capacités (6) | 69,265 % | 65,031 % | 52,821 % |
| Tous les triplets (84) | 68,392 % | 64,860 % | 53,078 % |

Les stratégies spéciales représentent 3+3+6=12 triplets (le « neuf » du protocole est une coquille : il désigne les branches avant composition). La grille équilibrée évite les oracles les plus faibles mais ne maximise pas le meilleur plafond. Les 84 menus sont fortement corrélés et réutilisent les mêmes dates : aucun taux hors échantillon ni nouvelle réussite financière. Mieux vaut chercher une variable de **sélection** que choisir après coup le triplet au maximum.

[Protocole](PROTOCOL.md) fixé à `04a7100f70ad873582b20eb84a181eec8d9d8464`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py`. Aucune réserve ni nouvel ajustement en dehors du rejeu.