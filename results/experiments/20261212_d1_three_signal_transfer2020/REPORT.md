# J+1 : le vote à deux ne se transfère pas à 2020

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote 2021](../20261212_d1_three_signal_router/REPORT.md). Sur **357 jours appariés** de 2020, sans toucher aux trois bras ni au vote, le consensus donne **55,197 %** contre **56,544 %** pour TWIN, écart **−1,347 point** (IC mensuel [−3,736 ; +0,777]). Sept erreurs corrigées, dix ajoutées.

| Sous-période | Jours | TWIN | Consensus | Corrigées / ajoutées |
|---|---:|---:|---:|---:|
| Janvier–juin | 173 | 57,782 % | 56,082 % | 0 / 3 |
| Juillet–décembre | 184 | 55,341 % | 53,770 % | 7 / 7 |

Le +1,980 point de juillet–décembre 2021 ne se retrouve pas sur la contre-épreuve. Le vote seul n'est pas retenu ; aucune variante n'a été choisie à partir de ces observations. Les trois sources constitutives ne sont pas individuellement inédites sur cette période, donc ce transfert rétrospectif n'est pas une validation finale. Pas de prix ni de décisions par origine publiés, réserve fermée.

Rejeu : mêmes sources épinglées que le pilote 2021 ; le [générateur Cboe](../20261212_world_vix_term_causal_grid/check.py) a reproduit la même empreinte. Préfixer la commande de rejeu du pilote par `python …/check.py` de ce dossier (le premier argument est le fichier `check.py` du pilote 2021). Les agrégats du pilote sont reproduits avant le calcul 2020.
