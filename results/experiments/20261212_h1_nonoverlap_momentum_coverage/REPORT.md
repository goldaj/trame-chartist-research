# H+1 : attendre la vraie bougie suivante change le signe dans 58 % des retournements

[Protocole](PROTOCOL.md) · [Code](check.py). **148 retournements** du signe de momentum D1 sur 20 jours en 2017–21 ; 148 ont une H4 de corps non nul dans le délai. Comparée à la H4 qui termine le jour du retournement, la première H4 entièrement postérieure change le signe dans **86 cas (58,11 %)**. Elle confirme le nouveau sens dans **74 cas**, soit la moitié. Ces proportions ne mesurent pas la direction du BTC l’heure suivante.

| Délai de correction après la première H4 | Origines sur 43 800 | Erreurs CUT couvertes | Plafond |
|---|---:|---:|---:|
| Même heure | 148 | 59 | 55,850 % |
| Jusqu’à +4 h | 740 | 309 | 56,418 % |
| Jusqu’à +12 h | 1 924 | 829 | **57,613 %** |

Même toutes les erreurs corrigées et aucune nouvelle introduite, le repère **55,714 %** ne pourrait pas atteindre 60 % dans ces fenêtres. Le découpage est différent, mais **pas suffisant seul comme correcteur événementiel** ; pas de modèle ajusté. Contrôles de préfixe, trous et dernière heure admissible, empreintes et sens exact des clôtures vérifiés. `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis les historiques ; 0,27 s, aucune réserve ni prévision par cas.
