# Aire signée à deux actifs : le ratio ne change pas, le token peut s’inverser

À tout préfixe, l’aire de (A−C,B−C) vaut aire(A,B) − aire(A,C) + aire(B,C). Le rapport logarithmique A−B est exactement invariant ; l’aire n’est pas invariante sous soustraction d’une trajectoire temporelle commune. Elle peut donc capter de l’information sur le numéraire, même si les deux actifs sont dans le même rapport.

Sur 19 683 triples synthétiques (78 732 préfixes), la ponctuation au seuil ±2 change 10 748 fois. Parmi les 6 172 triples qui émettent sous les deux coordonnées, 1 088 changent de signe et 2 656 de date. Exemple : A=(-1,-1,-1), B=(-1,0,0), C=(-1,-1,+1). Le spread par pas reste (0,-1,-1), mais le certificat au pas 3 va de −2 à +2.

Pour TRAME : si le token est censé mesurer le seul lien relatif, faire du ratio le témoin et comptabiliser explicitement ce que la nouvelle ancre ajoute. Si l’on veut au contraire capter le rôle de C, tester ses aires croisées seules et à support égal, plutôt que d’attribuer toute différence au choix « or vs dollar ». Aucun résultat de marché.

[Protocole](PROTOCOL.md) · [Code](gram_numeraire_signed_area.py) · [Mesures](metrics.json).