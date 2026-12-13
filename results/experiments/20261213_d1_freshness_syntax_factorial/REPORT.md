# J+1 : ni la fraîcheur seule ni la syntaxe ne battent TWIN

Premier essai 2 × 2 issu de la [synthèse du plateau](../../../research/plateau_audit/reading/SYNTHESIS_2551_2700.md). TRAIN 2020, **363 jours** ; MONITOR 2021, **365 mêmes jours** dans tous les bras. La fenêtre « fraîche » finit cinq minutes avant minuit UTC ; l’autre finit au même moment la veille.

| Fenêtre de 60 minutes | Signes simples | Signes + motifs +0+/−0− |
|---|---:|---:|
| La veille | 53,007 % | 52,459 % |
| Fraîche | 51,897 % | 50,814 % |
| Fraîche, motif permuté à profil identique | 51,897 % | 52,165 % |

**TWIN local : 55,698 %.** Fraîcheur seule **−1,110 point**, intervalle apparié [−5,175 ; +2,733]. Syntaxe fraîche **−1,083 point** face aux signes frais et **−1,350** face au motif permuté. Interaction fraîcheur × syntaxe **−0,535 point**, IC [−2,741 ; +1,611]. Face à TWIN, le bras complet répare 14 décisions et en dégrade 31 ; le Brier monte de 0,249911 à 0,254345.

Ce test n'écarte pas la fraîcheur en général, ni une source réellement nouvelle. Il écarte la promotion de ce motif et ne justifie pas de relâcher la garde à minuit. Les deux âges sont des scénarios sur les clôtures archivées, pas des réceptions historiques observées. Deux exécutions identiques, sentinelle UTC passée, réserve fermée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <Bitstamp BTCUSD 2020 M1.csv.gz> <Bitstamp BTCUSD 2021 M1.csv.gz> <TWIN.npz>`.
