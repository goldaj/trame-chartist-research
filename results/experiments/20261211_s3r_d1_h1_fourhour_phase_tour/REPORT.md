# D1-1214 · Le tour des phases ne prédit pas mieux la journée suivante

Sur **1 826 jours**, tour complet **51,801 %** contre TWIN **54,521 %**, histogramme **52,089 %**, durée à frontière identique **51,877 %**, première permutation **52,080 %**, lecture à fenêtre fixe **50,385 %**. Delta primaire **−2,720 points**, IC95 % mensuel **[−4,273 ; −1,135]**. 276 décisions changées, **112 fenêtres** ferment. La pose d’une troisième phase ne restaure aucun gain.

Précontrôle UTC, 64 rendements horaires fermés en arrière de t−2d, deux replays privés, réserve fermée. Même grammaire que H1-1315. `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_fourhour_phase_tour_d1_1214.py SORTIE`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).