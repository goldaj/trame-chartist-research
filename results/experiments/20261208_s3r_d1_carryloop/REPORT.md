# D1-597 CARRYLOOP : le sens des boucles de financement ne bat pas TWIN

Au lieu de ne voir que la différence ETH–BTC, on lit l'aire et les changements de direction du trajet conjoint des taux réglés. Les témoins utilisent ETH retardé de huit heures ou recomposent une trajectoire en triant séparément les deux séries, tout en gardant leurs champs d'origine communs.

| Bras | Direction J+1 sur les 610 jours appariés | Direction sur 1 826 jours |
|---|---:|---:|
| Trajectoire synchrone | 53,447 % | 53,851 % |
| ETH retardé 8 h | 54,200 % | 54,105 % |
| Deux trajets triés | 53,718 % | 53,944 % |
| Marges seules | 54,049 % | 54,054 % |
| TWIN intact | 55,434 % | 54,521 % |

Sur 726 jours sources complets, 610 satisfont l'entraînement, l'embargo et l'évaluation. 208 trajets synchrones ont une aire nulle, et la synchronisation change 59 décisions par rapport au témoin retardé. Écart apparié face à TWIN −1,987 point, IC 95 % [−4,434 ; −0,067] ; le Brier est aussi moins bon (0,247966 contre 0,247048). Face au témoin retardé, −0,753 point [−2,565 ; +0,823]. Ces boucles ne fournissent pas de gain directionnel.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/carryloop_d1.py). Rejeu : `python research/token_grammar/carryloop_d1.py daily597/a` avec dépendances projet et BLAS mono-thread. Fixtures de translation, inversion, marges et futur modifié ; deux replays privés exacts. Brier et IC mensuels par 2 000 tirages dans les métriques, sources déjà épinglées par [D1-290](../20261207_s3r_d1_carryturn/REPORT.md). G1/G2/CX96 non rejoués, TWIN comparable. Aucun accès aux réserves ni marchés.
