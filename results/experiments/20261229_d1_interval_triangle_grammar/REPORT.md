# Triangle de relations J+1

[Préenregistrement](PROTOCOL.md) `39beafa69e111b1cdb27866a08a7b2d1195b5921`. 54 scores, 12/12 BA LAST/COUNT8 concordantes avec le parent, 9 261 triples synthétiques (21 intervalles possibles sur la grille 0–5, tous ordres faibles de six extrémités représentables), 116 contrôles de préfixe, deux exécutions identiques 2714/2715 ms, hash source vérifié. Réserve fermée.

## Structure avant interprétation du score

19/27 triangles réalisables en général sur les intervalles fermés, soit 38 cellules nominalement légales avec le signe LAST (sans affirmer la réalisabilité jointe). La transposition temporelle est une bijection, TRI/SWAP exactement mêmes décisions. En données admises, PAIR et CHAIN n'occupent que deux codes (signe LAST), donc **les relations des intervalles adjacents se réduisent à un état unique** : intersection. REL-CENTER ne peut apporter une information de disjonction : après translation de chaque intervalle par sa propre clôture, chacun contient 0, donc les trois relations sont intersection par construction, le triangle est 13. TRI possède six codes dans TRAIN et chaque DEV, aucune cellule inédite. Les intervalles non adjacents apportent le seul contraste observé. LEGAL change le prior de 54 à38 cellules, mais aucune décision vs TRI sur les six fenêtres. Il faut distinguer cette invariance dans l'échantillon d'une identité universelle de fit.

## Résultats mêmes jours

| DEV | LAST | COUNT8 | PAIR | CHAIN | TRI | REL-CENTER | OLDER | LEGAL | TRI borne vs LAST (pp) | TRI R/D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 44.059 | 44.059 | 44.059 | 44.059 | 43.444 | 44.059 | 0.000 | 0/0 |
| 2016 | 46.932 | 54.954 | 46.932 | 46.932 | 46.355 | 46.932 | 48.260 | 46.355 | -1.869 | 7/7 |
| 2017 | 53.403 | 49.180 | 53.403 | 53.403 | 53.665 | 53.403 | 54.242 | 53.665 | -1.459 | 13/10 |
| 2018 | 55.632 | 51.347 | 55.632 | 55.632 | 54.019 | 55.632 | 53.293 | 54.019 | -3.326 | 9/15 |
| 2019 | 48.995 | 50.239 | 48.995 | 48.995 | 47.920 | 48.995 | 52.912 | 47.920 | -6.056 | 97/97 |
| 2020–21 | 57.362 | 52.992 | 57.362 | 57.362 | 56.124 | 57.362 | 51.237 | 56.124 | -2.452 | 11/23 |

2020–21 : TRI et REL-CENTER diffèrent sur 152/731 codes, TRI change 34 décisions (11 réparations,23 dégradations), BA 56,124 % contre LAST 57,362 %, borne −2,452 pp. OLDER change 266 codes vs TRI mais 51,237 %, ne constitue pas un meilleur contrôle. TRI/LEGAL et TRI/SWAP ne changent aucune décision. En 2019, 194 décisions diffèrent de LAST (97R/97D) mais BA inférieure, signe que le nombre net brut ne mesure pas le gain équilibré. Le seul gain local de BA vsLAST (2017) ne passe pas la borne. Aucun transport. Ne pas retoucher les relations d'intersection pour rechercher un seuil favorable. Il faudrait une information distinguant effectivement les bougies adjacentes, p.ex. une variable externe, et non une autre permutation des mêmes classes.

[Code](run.js) · [Agrégats](metrics.json), données brutes non republiées.
