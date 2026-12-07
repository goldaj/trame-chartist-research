# H1-301 PRINTMATCH : la bande reconstruite concorde exactement avec les 24 bougies

[Protocole](../../../research/s3r_exotic/PROTOCOL_301_PRINTMATCH.md) gelé à `d1ea0ec9fd012206ed64f4ba935a62f68fbd15ca` ; deux archives Binance spot BTC/USDT au 1/01/2019, vérifiées par empreinte. Les neuf champs concordent en décimal exact pour chacune des 24 heures : OHLC, volumes en BTC et monnaie de cotation, nombre de transactions source et les deux volumes d'achat initiateur. Le signe acheteur initiateur est le contraire de l’indicateur acheteur maker. Le nombre de transactions d’une ligne vient de `last_id−first_id+1`, pas du nombre de lignes.

La cohérence de cette journée permet d’envisager des ratios de tailles et de cadence absents des bougies. Elle ne prouve ni disponibilité à la réception, ni indépendance (même plateforme), ni couverture d’autres dates. Pas de nouvelle requête, ni utilisation du carnet ou fit directionnel. Extension utile : un calendrier borné de dates choisi avant inspection, puis comparer les résumés à une bougie et un délai d’une heure.

`python -m research.s3r_exotic.printmatch_h1_301 --out exotic301` ; deux replays identiques et fixture exactitude aux frontières et aux timestamps égaux. Aucun prix ni flux individuel publié ; réserves intactes.
