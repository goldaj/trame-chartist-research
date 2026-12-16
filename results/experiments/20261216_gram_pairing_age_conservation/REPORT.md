# GRAM — File et pile : même âge total, durées différentes

## Résultat

Pour les 132 chemins synthétiques complets à six ouvertures/fermetures, FIFO et LIFO ont le même âge total **132/132**, mais pas le même histogramme des âges sur **131/132**. À nombre de pas et nombre d'événements identiques : le compte seul donne 1 état ; la somme, 16 ; les histogrammes FIFO et LIFO, 49 et 44 ; les suites ordonnées d'âges, 132 chacune (comme le mot brut). Les 3 432 comparaisons de préfixes à cette taille sont conformes. Les fixtures complémentaires à quatre et cinq paires sont dans le [JSON](results.json).

## Explication et conséquence

- L'âge total est toujours la somme des instants de fermeture moins la somme des instants d'ouverture, quel que soit l'appariement. Sur un bloc complet, associer différemment les mêmes frontières puis ne conserver que la moyenne n'ajoute donc aucune information. La relation ne s'applique pas telle quelle à un bloc encore ouvert.
- Échanger les affectations imbriquées `(b,c),(a,d)` en `(a,c),(b,d)` pour `a<b<c<d` conserve cette somme et réduit la somme des carrés de `2(b−a)(d−c)`. À frontières identiques, changer de discipline peut ainsi modifier la dispersion sans déplacer aucun événement.
- La liste FIFO se décode de gauche à droite : à la k-ième fermeture, la k-ième ouverture est déjà dans le préfixe décodé ou constitue le prochain pas, puis son âge détermine la position de la fermeture. Pour LIFO, parcourir de droite à gauche : une position non déjà marquée comme ouverture est une fermeture ; son âge marque son ouverture. Cela suppose un bloc équilibré complet, horloge à pas unitaires et pas d'événements simultanés. L'exhaustion ne mesure ni robustesse aux trous ni utilité directionnelle.

**Transfert proposé :** comparer moyenne des âges, distribution et résumé d'ordre à taille d'alphabet appariée, sur des ouvertures/fermetures causales identiques. Journaliser séparément l'inventaire ouvert. Le résultat ci-dessus ne justifie pas de considérer FIFO et LIFO comme des stratégies prédictives distinctes si seul l'âge moyen est conservé. Aucun score H+1/J+1, aucun accès à la réserve.

Reproduction : `node check.mjs`, sans dépendance ni données. [Protocole](PROTOCOL.md).
