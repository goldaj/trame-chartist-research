# H1-305 PRINTPROXY : la cadence minute n’améliore pas CUT dans le pilote

[Protocole](../../../research/s3r_exotic/PROTOCOL_305_PRINTPROXY.md) gelé à `e6e446d88b341b3f4842e1f2b25b5dbcb3ead64f` ; cinq mois de novembre Binance spot BTC/USDT 2017–21, sans téléchargement. Six mesures sur le décalage entre distributions minute de volumes et de nombres de transactions, fenêtres 15 et 60 minutes terminées au plus tard deux minutes avant origine. 3 573 cas éligibles, 2 855 ajustés ; hors couverture, CUT inchangé. Cela ne mesure pas la taille des exécutions individuelles.

| Bras | Direction sur cas ajustables | Direction sur 43 800 origines |
|---|---:|---:|
| CUT | 55,866 % | 55,714 % |
| Proxy | 55,726 % | 55,706 % |
| Nombre uniforme | 55,691 % | 55,704 % |
| Nombre tourné de cinq minutes | 55,866 % | 55,716 % |

20 décisions changées. IC95 % apparié par jour dans chaque novembre vs CUT [−0,417 ; +0,143] point sur les cas ajustés ; Brier pratiquement identique (0,246254 sur les deux bras ajustables). Pas de gain qualifié. Les transactions agrégées restent une expérience distincte, non rejetée par le proxy.

`python -m research.s3r_exotic.printproxy_h1_305 --out exotic305` ; deux replays CPU identiques. Fixtures cohorte, causalité, échelle et trou. Aucun vecteur individuel publié ni réserve ouverte.
