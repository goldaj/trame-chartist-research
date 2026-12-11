# VALID · Au split, rebaser aussi la mémoire des indicateurs

Après un changement d’unité 4:1, corriger la seule nouvelle bougie ne suffit pas : la dernière clôture, les compteurs d’EMA et les écarts présents dans la fenêtre roulante doivent être exprimés dans la même unité. Le [contrôle d’horloge NVIDIA](../20261211_world_nvda_split_clock/REPORT.md) reste préalable : ne jamais appliquer une deuxième correction à des bougies déjà ajustées ni supposer que le CFD suit la même convention.

Sur **6 561 trajectoires synthétiques** à huit bougies, rebaser les états au split donne **zéro écart** avec un recalcul complet dans l’unité courante (ratio EMA court/long, ATR normalisé, RSI simplifié). Laisser la mémoire dans son ancienne unité inverse le signal EMA sur **3 159 cas (48,15 %)**, crée un faux ATR >10 % dans **6 561 cas**, et modifie le RSI dans **5 346 cas (81,48 %)** au premier pas après le split. Les fenêtres courtes de la fixture ne sont pas un test de stratégie. Aucune conclusion de fréquence de marché, aucun score.

[Code](split_indicator_replay.cjs) ; `node split_indicator_replay.cjs`. Dans TRAME, si la base fournisseur n’est pas attestée, masquer les indicateurs qui traversent l’événement plutôt que forcer une correction.
