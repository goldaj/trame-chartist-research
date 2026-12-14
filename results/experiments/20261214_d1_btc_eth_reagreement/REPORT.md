# D1 : le retour à l’accord BTC/ETH ne bat pas TWIN

Sur **325 jours communs** en 2021, TWIN **57,231 %**. Le bloc terminal d’accord après une opposition émet **26** tokens (8,0 % du lot). Le vote dans le sens de cet accord change 22 décisions, dont 7 réparations et 15 dommages.

| Vote sur les mêmes 26 dates | Précision équilibrée | Réparations / dommages |
|---|---:|---:|
| Sens du retour à l’accord | 54,770 % | 7 / 15 |
| Sens BTC au dernier désaccord | 56,614 % | 4 / 6 |
| Rendement BTC sur 23 heures | 54,463 % | 6 / 15 |

Le premier bras fait **54,080 %** avec repli sur le panel global de 1 826 jours ; TWIN **54,521 %**. Même si ses sept réparations étaient toutes reconnaissables sans dommage, son plafond global serait **54,894 %**. Ce motif de synchronisation ne couvre pas assez d'erreurs utiles.

Précontrôle UTC sur trois fixtures passé. Sources officielles Binance [archives publiques](https://data.binance.vision/?prefix=data/spot/monthly/klines/) et empreintes des 23 ZIP dans [metrics.json](metrics.json). 4 lignes de grille non conforme rejetées par paire. 38 fenêtres non appariées, dont l'essentiel provient de juillet ETH manquant ; aucune interpolation. Dernière clôture source 23 h UTC, origine minuit UTC. Rejeu `python replay.py ARCHIVES_BTC ARCHIVES_ETH TWIN.npz`; pas de fit, test confirmatoire ni accès à la réserve.
