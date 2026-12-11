# Le témoin binaire ne recale jamais la frontière fine

917504 tests de monotonie sur 65536 mots : aucune ambiguïté ne redevient unique. Le sommet final est imposé par les différences de degrés et le sommet de départ, donc deux reconstructions restent distinctes quand on leur ajoute la même arête à leur sommet final.

La lecture binaire rejette 51736 des 60312 premières ambiguïtés fines et garde les 8576 restantes **au même instant**. Elle ne trouve aucune frontière différente, et l’âge depuis la dernière unicité vaut toujours 1 aux fermetures. Le simple branchement est différent sur 5172 cas qui ferment et reste un témoin utile. Ne compter qu’une seule famille (ambiguïté avec filtre de représentation), et ne traiter ni âge ni rejet comme neuf découpages. Aucun score BTC.
