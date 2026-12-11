# VALID · ZEC H+1 : le témoin inversé n'utilise pas l'heure contiguë

Le bras publié inverse l’heure **o−2 → o−1** pour prédire **o → o+1**. La garde laisse une heure entre les deux. Appeler ce résultat « retournement dès la bougie suivante » serait inexact.

| Support identique, trois retours non plats | Nombre d'heures | Inverse fin o−1 | Inverse fin o−2 | Inverse fin o−3 |
|---|---:|---:|---:|---:|
| 2020 | 7 549 | 51,19 % | 51,76 % | 49,66 % |
| 2021 | 6 151 | 51,20 % | 51,63 % | 52,68 % |

Le troisième retard s’inverse autour de 50 % entre périodes. Le retour fin o−2 donne une petite hausse descriptive sur les deux lots, mais choisir ce retard maintenant serait rétrospectif ; ne pas le promouvoir sur ces données. Quand la clôture source est plate, conserver le signe EMA au lieu de l’inverser ne change que **+0,052 point** en 2020 et **+0,044 point** en 2021 ; le traitement des plats ne porte donc pas l’essentiel du faible signal.

Archives Binance spot gelées, deux exécutions identiques, aucun ajustement. Rejeu : `python audit.py 2020 <répertoire ZIPs 2020> 2021 <répertoire ZIPs 2021>`. [Protocole](PROTOCOL.md) · [Code](audit.py) · [Agrégats](metrics.json).
