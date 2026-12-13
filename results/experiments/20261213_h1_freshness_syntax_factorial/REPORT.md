# H+1 : la syntaxe testée ne profite pas d'une fenêtre plus fraîche

Protocole [2 × 2](../../../research/plateau_audit/reading/SYNTHESIS_2551_2700.md), même phase à cinq minutes de l'heure. TRAIN 2020, **8 755** origines appariées. MONITOR 2021, **8 760** mêmes heures dans tous les bras.

| Fenêtre de 60 minutes | Signes simples | Signes + motifs +0+/−0− |
|---|---:|---:|
| Fin 125 min avant origine | 53,521 % | 53,655 % |
| Fin 5 min avant origine | 53,417 % | 53,350 % |
| Fraîche, motif permuté à profil identique | 53,417 % | 53,374 % |

**CUT local : 53,807 %.** Au profil simple, rapprocher la fenêtre de deux heures donne **−0,103 point** [−0,443 ; +0,252]. Ajouter le motif à la fenêtre fraîche donne **−0,067 point** vs profil frais ; **−0,023** [−0,194 ; +0,149] vs ordre permuté. Interaction fraîcheur × syntaxe **−0,201 point** [−0,494 ; +0,060]. Par rapport à CUT, le bras complet répare 224 directions, en dégrade 258, et le Brier monte de 0,248220 à 0,248924.

Cette expérience n'isole pas un gain exploitable pour ce motif OHLC dans cette fenêtre. Elle ne réfute ni toute donnée fraîche, ni les possibilités d'un flux d'exécutions ou d'un carnet qui apporte réellement une autre observation. Les cinq minutes de garde sont un scénario, pas une réception historique démontrée. Deux exécutions identiques, aucun ordre, aucun cas publié ni réserve ouverte. Global 2017–21 inchangé.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <Bitstamp BTCUSD 2020 M1.csv.gz> <Bitstamp BTCUSD 2021 M1.csv.gz> <CUT.npz>`.
