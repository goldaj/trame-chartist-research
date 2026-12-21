# Les deux témoins d’ordre divergent aussi le 15 octobre 2018
 
[Protocole préalable](PROTOCOL.md) · [Code](check.py) · [Agrégats](aggregate.json).
 
Sept des huit heures sont admissibles au témoin strict. La huitième est exclue pour un écart d’ouverture, sans changer l’ancrage du premier essai. Sur 413 échanges adjacents, 13 sont identiques et **21 sur 400 (5,25 %) changent d’admissibilité selon le témoin** : 10 admis par le filtre OHLCV seul, 11 par le filtre des clôtures minute seul. Parmi les 378 échanges admis par OHLCV, le changement de plus longue série monotone apparaît 18 fois. Ce nombre ne représente pas autant d’heures distinctes ; les échanges sont regroupés sur sept heures.
 
Les gaps, clôtures finales, volumes et aller-retours sont contrôlés, et la suppression d’une minute viole la grille. Deux relectures `python check.py DOSSIER` identiques avec le cache exact H+1. Une assertion du témoin négatif visait aussi par erreur la série de huit heures, dont elle n’enlevait aucune ligne : corrigée pour ne viser que la série minute, comme prévu au protocole, avant obtention des compteurs.
 
Le [premier lot](../20261219_grammar_native_bar_swap_201810/REPORT.md) présentait déjà 530 désaccords sur 6 792 échanges. Cette réplication, trop petite pour comparer les pourcentages, confirme seulement qu'on ne peut pas substituer un témoin à l'autre. Aucun score directionnel, aucun ajustement et aucun accès à la réserve 2022–2026.
