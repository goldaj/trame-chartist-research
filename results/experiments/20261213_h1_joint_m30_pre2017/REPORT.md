# H+1 — le couplage M30 bat son ablation, pas CUT

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Support M30](../20261213_h1_half_hour_support/REPORT.md)

**8 784 heures de 2016**, avant la campagne 2017–21. Toutes les cibles auxiliaires de chaque TRAIN s'alignent sur M1. Les moyennes des deux moitiés s'additionnent exactement à la moyenne prédite du total (erreur max 1,43×10⁻¹⁶). La comparaison porte donc sur la **distribution du résidu**, qui change 508 décisions entre paires réelles et mêmes marges découplées.

| Bras sur 2016 | Précision équilibrée | Brier | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| CUT local / tête directe | 58,851 % | 0,240728 | — |
| Amplitudes résiduelles découplées | 56,884 % | 0,244100 | 836 / 976 |
| Amplitudes résiduelles jointes | 57,236 % | 0,243378 | 765 / 879 |
| CUT + effet propre du couplage (poids 0,25) | 58,761 % | 0,240530 | 65 / 71 |

Les paires jointes gagnent **+0,351 point nominal** sur le témoin découplé. Ni cette tête ni son incrément ne dépassent CUT en direction. Le Brier légèrement meilleur de l'incrément n'est pas une progression vers le seuil de précision équilibrée. Ce sont des comparaisons exploratoires sur une seule année ancienne, pas une confirmation indépendante ni un nouveau score pour CUT 2017–21. Même seuil, embargo 20 h, replays exacts. Aucun réglage après lecture, aucune réserve.