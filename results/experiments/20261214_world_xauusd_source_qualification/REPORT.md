# Or XAU/USD · Un nouveau support bid, distinct de GLD et PAXG

[Protocole](PROTOCOL.md) · [Collecte](pull.py) · [Qualification](check.py) · [Empreintes et comptes](metrics.json)

Les deux archives M1 ASCII officielles [HistData XAU/USD](https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/xauusd/2020) ont passé les contrôles. Le [fournisseur](https://www.histdata.com/f-a-q/) indique des OHLC bid, horloge brute EST fixe et aucune conversion en cours d’exécution. Dans chaque fichier, une répétition de 60 lignes entièrement identiques est retirée, sans combler de trou ni retenir un conflit.

| Année | Minutes distinctes | H1 strictes | Fenêtres 12 H1 | Ancres 16 h NY | Paires vers prochaine ancre ouvrée |
|---|---:|---:|---:|---:|---:|
| 2020 | 354 291 | 5 846 | 2 899 | 250 / 262 | 241 / 261 |
| 2021 | 353 386 | 5 860 | 2 986 | 251 / 261 | 242 / 260 |

Le faux repère 21 h UTC déplacerait 170 ancres chaque année sans changer le masque de données disponibles. Les ancres 16 h NY constituent notre convention de comparaison, pas le fixing LBMA. [La page 2010](https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/xauusd/2010) fournit bien le formulaire pour cette paire et ce millésime ; le ZIP de 2010 n’a ni été téléchargé ni contrôlé. La piste permet de tester l’or sans recoller au token PAXG ou à l’ETF GLD, pas d’affirmer une couverture intégrale depuis 2010.

Aucun modèle ni score. Les prochaines comparaisons devront appliquer les mêmes origines à XAU/USD et à ses témoins, préciser l’absence de preuve de réception en temps réel et, pour BTC/XAU, n’utiliser qu’un bid déjà disponible à l’origine. Aucun prix ni cas unitaire publié et aucune période réservée.
