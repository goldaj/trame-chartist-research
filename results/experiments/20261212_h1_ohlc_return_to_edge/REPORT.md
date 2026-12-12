# H+1 — Les mots de retour au bord sont sous CUT sur quatre novembres

[Protocole](PROTOCOL.md) 35261c5. Précontrôle UTC, coupure future, trous et fixtures LL/HH réussis. 2017 donne 718 heures TRAIN seulement ; 2018–21 2 856 heures communes sur 2 880 possibles, 21 blocs hebdomadaires. Binance M1 spot BTC/USDT en entrée, direction Bitstamp BTC/USD en cible. Tous bras partagent heures et contrôles ; les positions moyennes et seconds moments ne gardent pas le détail joint de la trajectoire, mais ont la même largeur que les mots.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| CUT | 55,881 % | 0,246214 |
| Corps + masques | 54,901 % | 0,246426 |
| + positions O/C | 54,761 % | 0,246545 |
| + mots de retour/traversée | 55,146 % | 0,246461 |
| Mots décalés de 60 min | 54,796 % | 0,246475 |

Mots − CUT **−0,735 point [−1,698 ; +0,259]**, 72 corrections / 93 nouvelles erreurs. Mots − masques **+0,245 pt [−0,331 ; +0,896]**, − positions **+0,385 pt [−0,056 ; +0,865]**, − mots décalés **+0,350 pt [−0,219 ; +1,043]**. IC95 descriptifs appariés par semaine. 2018 : 56,901 % vs CUT 56,420 %, seul novembre où le contraste directionnel est positif ; 2021 : 53,108 % vs CUT 55,236 %. Pas de stabilité ni d'amélioration du Brier face à CUT. Aucun candidat retenu.

Rejouer `PYTHONPATH=. python /chemin/check.py` depuis racine des archives, mono-CPU. Pas de prix ni de sortie par cas ; réserve fermée.
