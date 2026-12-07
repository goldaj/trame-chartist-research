# D1-240 WEEKNUL : les micro-gains sont courants quand on décale les réponses

[Protocole](../../../research/s3r_d1/PROTOCOL_240_WEEKNUL.md) gelé à `b246a97c03a6a015f55ebc1e023c91a6a2c502bd` ; dix variantes principales récentes plus TWIN, aucune sélection du meilleur bras par cycle. Sur 1 826 jours 2017–21, leurs décisions restent fixes pendant 499 rotations des labels à l'intérieur de chaque année. Chaque décalage est multiple de 7 jours, mais la portion repliée traverse une couture d’année et peut ne pas préserver exactement le jour de semaine. Les proportions annuelles sont conservées.

Le meilleur bras observé est PHRASEBOOK à **54,639 %** contre **54,521 % pour TWIN** (+0,119 point, quatre décisions). Avec labels désalignés, aucune des 499 rotations ne dépasse l'exactitude absolue observée de 54,639 %. En revanche, **469/499 rotations (94,0 %) égalent ou dépassent ce petit gain relatif** lorsqu’on retient le meilleur des dix écarts. Le meilleur gain des variantes désalignées est médian à +0,799 point et atteint +1,848 point au 95e centile. Ces chiffres ne justifient pas de recalibrer un seuil ni de qualifier un modèle sur cette même période.

Ce n'est pas une p-value confirmatoire, ni un taux de faux positifs établi : les rotations ne rendent pas les cas indépendants, l’historique a servi à la recherche et les hypothèses d’échangeabilité ne sont pas prouvées. Cette comparaison illustre pourquoi un petit dépassement isolé ne suffit pas, même quand les références absolues gardent de la structure.

`python -m research.s3r_d1.weeknul_d1_240 --out daily240` ; deux replays CPU identiques. Aucun fit, prix ou vecteur individuel publié ni réserve ouverte.
