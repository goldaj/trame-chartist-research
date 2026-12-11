# D1-1204 · Relais prix-volume sous TWIN

Sur les **1 826 jours**, le relais primaire passe à **53,818 %** contre **54,521 %** pour TWIN, delta **−0,703 point**, IC95 % apparié par mois **[−2,174 ; +0,806]**. Il modifie 261 décisions. Histogramme 53,699 %, durée seule 53,639 %, volume retardé 52,631 %. Le relais fait mieux que le témoin retardé en score brut, pas mieux que la référence. Le Brier baisse de 0,247736 à 0,247391 ; aucun gain de direction établi. 916 origines ont une frontière.

Précontrôle UTC vérifié, 72 rendements construits en arrière de t−2d, empreintes et relectures identiques via `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/token_grammar/h1_sixhour_handover_d1_1204.py SORTIE`. Volume signé de substitution, non transaction agressive. Port de H1-1305, pas une grammaire de plus. Réserve fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).