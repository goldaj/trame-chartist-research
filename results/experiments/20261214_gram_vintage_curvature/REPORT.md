# Révisions : deux accélérations opposées peuvent donner le même raccord

Sur 625 configurations, 334 changent de signe (zéro inclus) dans le raccord ; 139 inversions strictes surviennent alors que les niveaux croissent dans chacune des éditions. Ce ne sont pas des taux observés sur une série économique.

Le raccord vaut exactement la courbure dans la dernière édition **plus 2r1−r0**, où r0 et r1 sont les révisions log des deux périodes antérieures. Le coefficient 2 sur la révision intermédiaire explique pourquoi le problème n’est pas résolu en ne contrôlant que le niveau le plus ancien. Exemple : anciennes valeurs (0,1), nouveau point 1. Les nouvelles éditions (−2,0,1) et (−2,−1,1) donnent le même raccord −1, mais les vraies accélérations sont −1 et +1.

Pour une grammaire macro, émettre séparément signe de l’accélération cohérente et signe de la contribution des révisions, à la publication du nouveau bulletin. Si une valeur manque, ne pas combler ou recalculer la prédiction du passé. Application réelle illustrative : [rejeu du changement d’édition H.6](../20261214_d1_m2_monthly_clock_bridge/REPORT.md), sans score BTC.

[Protocole](PROTOCOL.md) · [Code](gram_vintage_curvature.py) · [Mesures](metrics.json).