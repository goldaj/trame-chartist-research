# H+1 — Le rythme des exécutions ne donne pas une meilleure direction

| Précision directionnelle équilibrée BTC/USD | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| CUT local | 52,64 % | **54,95 %** |
| Mot rythmique ancré au premier pic | **52,89 %** | 54,30 % |
| Même mot, ancre décalée d’un pic | 52,87 % | 54,60 % |
| Densité et durée, sans ordre | 52,76 % | 54,05 % |
| Recalibration sans source | 52,89 % | 53,99 % |

Sur les fenêtres externes admissibles, enlever la première impulsion conserve le mot dans **4 074/4 241** cas au premier semestre (~96 %) mais seulement **2 359/4 286** au second (~55 %). L’effet d’une ancre dépend largement du régime de comptage. Le bras ancré fait **+0,24 point** contre CUT au premier semestre [−0,58 ; +0,97], puis **−0,65 point** [−1,06 ; −0,25] ; le Brier du second semestre se dégrade légèrement. Il ne bat pas le décalage sur les deux lots ni CUT en support commun sur le second. Le taux de six pics imposé n’écarte aucune cible : les fenêtres sans six preuves reviennent à CUT.

Préfixes vérifiés par troncature, garde d’une heure, mêmes archives BTC/USDT que le pilote taille des transactions et mêmes trois reprises partielles écartées. Ni périodicité réelle ni score confirmé. Rejouer sous verrou H1, un fil : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
