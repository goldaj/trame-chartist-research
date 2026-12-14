# VALID · Vérifier deux seuils laisse passer 105 faux accords de signe

Sur les **8 759** fenêtres H+1 authentifiées, lorsque le budget à mi-heure varie de **±10 %**, la course garde le même signe et le même pas dans 1 645 cas, le signe seul dans 2 459, et reste toujours ouverte dans 3 208. Les deux seules extrémités de la bande annoncent un même signe alors qu'il n'est pas garanti dans **105 heures**. Les cumuls décimaux donnent toutes les cellules exactes, sans tirer des seuils au hasard.

Parmi les **1 473** courses dont le signe nominal est opposé au quota, seules **1 124 (76,3 %)** ont cette opposition garantie sur toute la bande. Elles regardent **507 erreurs CUT** ; même les réparer toutes, sans aucun dommage, plafonnerait à **59,598 %** sur les 8 760 cibles 2021 (CUT 53,807 %). Le plafond est limité à ce masque **robuste en signe**, pas aux changements de durée ni à une nouvelle source d'information. Ce n'est pas une stratégie prédictive.

La bande ±10 % est un stress annoncé, pas une erreur attestée du volume de marché. Pas de nouveau fit ni d'export par date, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
