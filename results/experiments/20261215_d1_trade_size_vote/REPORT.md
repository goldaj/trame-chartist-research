# J+1 · Pondérer les quarts par taille des transactions ne passe pas

Protocole avant essai `307c9b38832f0a5710b4addec1d622b3bef60d9c`. Apprentissage : 356 origines 2019. En 2020/21, 358/366 et 357/364 jours avec les 24 clôtures Binance requises (dernier point t−1h). TWIN maintenu sans elles ; contrôle UTC réussi.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Prix sans pondération | 57,85 % | 52,46 % |
| Taille moyenne d'une transaction | 56,02 % | 51,10 % |
| Volume coté | 55,93 % | 51,66 % |
| Tailles inversées dans le temps | 57,46 % | 51,10 % |

Le vote pondéré par les tailles observées donne 12 corrections et 29 dommages en 2021, IC mensuel de la différence à TWIN [−8,33 ; −1,37] pp. Le témoin miroir obtient la même précision équilibrée cette année (pas une preuve que les décisions coïncident à chaque origine). Le petit avantage du prix seul en 2020 ne se reproduit pas en 2021. Aucun signal retenu; ne pas modifier la longueur des quarts sur la foi de cette comparaison. En 2021, le Brier du bras taille (0,250067) se dégrade aussi par rapport à TWIN (0,249992). La taille moyenne par exécution ne représente pas une taille d'ordre économique ou individuelle.

[Résultats et empreintes des archives](metrics.json), [code](check.py). Rejeu monothread : `python check.py <dossier-des-archives-BTCUSDT> <TWIN-gelé.npz> ../20261215_h1_trade_size_regime/check.py`. Fixtures : vote sensible à la permutation à rendements et volume égaux, non à une mutation en t; une clôture manquante bloque le token. Réserve 2022–26 fermée. Aucun prix ou résultat par cas publié.