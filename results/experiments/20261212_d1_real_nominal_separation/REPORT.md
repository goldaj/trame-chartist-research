# J+1 — Séparer taux réel et compensation ne dépasse pas TWIN

[Protocole](PROTOCOL.md) ebacc22. 697 jours / 480 éditions TRAIN ; 712 jours / 488 éditions appariées en MONITOR. Rejouer depuis la racine des archives BTC après le [précontrôle UTC](../../../research/trame_parallel/valid_midnight_marker.py), en joignant `pilot_input.py` du [premier panel](../20261212_real_yields_first_panel/check.py) et `nominal_input.py` du [contrôle de sources](../20261212_world_nominal_10y_cross_publisher/check.py). Un fil CPU, aucune consultation de la réserve.

| Bras | BA appariée | BA avec repli TWIN |
|---|---:|---:|
| TWIN | 56,094 % | 54,521 % |
| Réel R (réplique) | 55,506 % | 54,326 % |
| Nominal N | 55,175 % | 54,156 % |
| Compensation C | 55,768 % | 54,368 % |
| R+C | 54,770 % | 54,012 % |
| Âge/calendrier | 52,538 % | 53,173 % |
| R+C retardés | 54,287 % | 53,800 % |

Le primaire répare 8 cas et en abîme 17 ; écart −1,324 pp, intervalle mensuel descriptif [−2,532 ; −0,086]. Le niveau C seul est le meilleur des bras taux et baisse infinitésimalement le Brier (0,245963 vs 0,245984), sans améliorer la direction. Le primaire ne bat pas R seul ; son avance sur le retardé est compatible avec zéro. Le repli et les données de clôture prudente ne prouvent pas l'heure historique de diffusion ; ne pas retenir ce panel de niveaux. Aucune conclusion des interactions ou variations non testées ici.
