# H+1 · L’écart d’hier entre BTC en dollars et en euros n’aide pas CUT

Les deux clôtures BTC/USD et BTC/EUR sont alignées sur la même journée UTC. On n’ajoute à chaque heure que l’écart de leurs variations **déjà clôturé depuis au moins six heures**, avec le rendement BTC/USD récent. C’est la variation du ratio implicite entre devises et carnets, pas une mesure indépendante du forex. La disponibilité réelle à l’époque n’est pas horodatée à la source dans ce lot.

| Bras | 2020, 8 760 h | 2021, 8 759 h |
|---|---:|---:|
| CUT | 56,819 % | 53,813 % |
| Base (BTC/USD, âge du dernier jour disponible) | 56,695 % | 53,709 % |
| Écart des deux cotations | 56,641 % | 53,570 % |
| Écart retardé d’un jour, à même âge courant | 56,704 % | 53,767 % |

Le vrai écart corrige 60 erreurs et en crée 76 en 2020, puis 72 et 93 en 2021. Écart 2021 vs CUT : −0,243 pp (IC hebdomadaire −0,538 à +0,042). Brier légèrement meilleur que CUT en 2021, moins bon en 2020; témoin retardé devant en BA les deux années. Répéter une valeur sur plusieurs heures ne crée pas de nouveaux événements indépendants. Hypothèse non retenue.

[Protocole](PROTOCOL.md) fixé au commit `39d68a959c1efc2def37df4aa585617175c5ec3c`. 8 759 heures TRAIN, couverture complète des deux évaluations. Fixtures : seuil de 6h, mutation d’une clôture future et invariance d’échelle du ratio. Rejeu CPU : `python check.py <archive-Bitstamp> <CUT> ../20261215_h1_cross_venue_close_shape/check.py ../20261215_h1_trade_size_regime/check.py`. [Résultats et empreintes](metrics.json), [code](check.py). Réserve fermée.