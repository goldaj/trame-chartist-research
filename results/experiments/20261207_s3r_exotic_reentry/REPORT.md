# H1-426 · REENTRY : sorties et retours dans un couloir fixé avant l’heure

Les sept clôtures horaires connues au départ fixent le couloir. Puis les 58 premières minutes de l’heure racontent si le prix sort, revient ou reste dehors. Deux minutes sont gardées de côté et un fragment encore ouvert n’a pas de durée finale connue. Le témoin préserve les extrêmes, le dernier point et les fréquences, mais mélange les 57 premiers niveaux, créant des trajets parfois irréalistes. Il ne préserve donc pas le nombre de franchissements.

| Bras (43 800 origines) | Précision directionnelle équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Marges seules | 55,667 % | 0,245555 |
| Ordre permuté | 55,670 % | 0,245555 |
| Excursions chronologiques | 55,704 % | 0,245554 |

Le vrai découpage fait **−0,010 point** contre CUT (IC [−0,134 ; +0,109]) et **+0,034 point** contre le témoin (IC [−0,013 ; +0,086]). Brier légèrement meilleur que CUT, mais quasi identique au témoin. Il y a 70 135 fermetures chronologiques contre 253 674 lorsque l’on mélange, avec exactement 15 049 fragments ouverts dans les deux cas. Il faudrait un témoin apparié en nombre de fermetures pour attribuer une éventuelle différence à leur durée ou succession. Aucun gain directionnel établi.

Fixtures : mêmes marges et nombre d’excursions différent, traversée complète, maintien d’un fragment ouvert et invariance au futur. Deux sorties, y compris les prédictions privées, identiques octet pour octet. [Code](../../../research/token_grammar/reentry_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Réserve fermée.