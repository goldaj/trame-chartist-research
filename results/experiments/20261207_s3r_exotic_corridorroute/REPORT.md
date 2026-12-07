# H1-429 · CORRIDORROUTE : le contexte des sorties de couloir ne sait pas choisir la bonne grammaire

Les empreintes des **41 candidats** de H1-420 plus CUT sont inchangées. Le sélecteur apprend uniquement dans deux sous-périodes passées. Au moment de décider, il ne prend comme contexte que l’état des 58 minutes dans le couloir des sept clôtures horaires précédentes : dessous, dessus, retour dedans, ou aucune excursion. Sur 43 056 origines ajustables, les états couvrent 6 926, 8 123, 14 911 et 13 096 cas. Le témoin à sept jours garde des fréquences voisines, avec un support commun.

| Bras (43 800 origines) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Sélecteur sans état | 55,783 % | 0,245484 |
| État du couloir à −7 jours | 55,668 % | 0,245576 |
| Vrai état du couloir | 55,613 % | 0,245625 |

Le vrai contexte corrige 751 décisions et en dégrade 808 ; il perd **0,101 point** contre CUT, IC [−0,305 ; +0,099] point, et **0,170 point** contre le sélecteur sans état, IC descriptif [−0,360 ; −0,007] point. Le témoin global reproduit le même score nominal que H1-420 sur le même lot : ce n'est pas une validation indépendante. L'oracle de **64,642 %** voit les réponses ; il mesure la complémentarité du pool, pas la possibilité de les router en temps réel.

[Code](../../../research/token_grammar/corridorroute_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures des quatre états, des trajectoires causales et des règles de qualification TRAIN ; deux replays identiques octet pour octet. Réserve fermée.