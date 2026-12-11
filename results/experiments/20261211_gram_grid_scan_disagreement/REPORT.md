# GRAM · désaccord entre deux parcours d’une grille

Les parcours Morton et serpentin sont deux bijections des mêmes 16 cellules. Les scores chronologiques incrémentaux correspondent au recomptage des paires sur **254 976 préfixes interrogés**. Sur les **65 536 mots** à quatre pas, **10 724** (16,36 %) ferment après accord strict : 7 168 au pas 3, 3 556 au pas 4. Inverser le mot entier change la date ou l’existence du premier arrêt dans 13 192 cas.

`[4,0,2,0]` ferme au pas 3 (+1 pour Morton, −1 pour le serpentin) ; `[4,2,0,0]` ne ferme pas. Ils ont les mêmes cellules comptées et les mêmes extrémités, seule leur succession diffère. Pour l’essai BTC, séparer l’effet de fusion des axes des changements d’ordre en gardant mêmes quantifications, marges et durée. Ajouter un témoin avec lecture de chaque axe seul et un décalage d’un pas.

Deux rejeux identiques : `node research/trame_parallel/gram_grid_scan_disagreement.js`. Aucun ajustement ni score BTC.
