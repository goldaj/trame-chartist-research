# VALID — Sept désaccords à H+1 remontent encore à plusieurs jours
Le menu gelé contient CUT et le vote certifié de phase. Le routeur suit la majorité des réponses des sept derniers désaccords **déjà clos**, pas des sept dernières heures. Il y a 648/1 346 désaccords sur 8 760 origines par année ; l’âge médian de la plus vieille réponse atteint **75 h en 2020 et 40 h en 2021**, avec des maxima de 307 h et 192 h.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| Sept réponses sans plafond d’âge | **56,935 %** | **53,889 %** |
| 28 h, au moins trois réponses | 56,688 % | 53,841 % |
| 28 h, sept réponses exigées | 56,809 % | 53,807 % |

Les petits écarts de **+0,104 et +0,082 point** ne suffisent pas à confirmer un gain. La règle sans plafond répare 164 puis 338 erreurs, mais en crée 154 puis 331 ; le Brier n’est meilleur qu’en 2020. À 28 h et sept réponses, la règle n’est applicable qu’à 38 puis 283 origines. Les plafonds à réponse connue du menu sont 60,480 % et 61,302 %, jamais atteints par le sélecteur causal. Le test met en évidence la rareté du retour utile, également observée à [J+1](../20261216_valid_d1_decisive_feedback_clock/REPORT.md).

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Expert parent](../20261216_h1_five_minute_phase_certificate/REPORT.md). Mutation future vérifiée, une seule horloge UTC, réserve fermée.
