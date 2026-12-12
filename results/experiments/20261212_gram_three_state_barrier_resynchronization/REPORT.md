# GRAM — Une touche unique peut resynchroniser le dernier état après un ordre ambigu

[Protocole](PROTOCOL.md) 6006d7f. `python check.py` : une bougie atteignant les deux barrières avec ouverture et clôture internes donne quatre couples premier/dernier possibles. Une bougie sans touche conserve ces couples. La bougie suivante qui ne touche que la barrière haute ramène l'ensemble à deux : premier haut ou bas, **dernier haut garanti**. Aucun des anciens ordres n'est réécrit. Un trou coupe le segment et ne prouve rien de l'autre côté du trou.

Ce parseur diffère à la fois de l'ordre deviné via le corps et de l'effacement permanent après ambiguïté. Deux champs, « premier certain » et « dernier certain », peuvent se rétablir à des dates différentes. La fixture montre le mécanisme et son invariance à l'échelle, pas une amélioration de direction. Un futur essai doit comparer aux mêmes touches et durées, masque d'ambiguïté seul, et ordre fictif à largeur égale ; aucun score, réserve fermée.
