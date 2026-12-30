# Relations à la fourchette de la veille — J+1

**Résultat exploratoire négatif.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/238bd1317efa2d1ff9aeba58acb556463cf083e9) · [Code](run.js) · [Agrégats](results.json). 180/180 BA parent identiques, 36 nouveaux scores, 216 scores/rejeux ; deux exécutions identiques 23.378 s / 23.563 s, FNV64 JSON `9c95b7d1f39f9223`. 6 561 mots synthétiques ternaires, 4 122 contrastes discrétisés différents sous rotation, 525 tests géométriques exhaustifs (transformation affine et réflexion), 116 préfixes causaux.

| Bras | 2015 % | 2016 % | 2017 % | 2018 % | 2019 % | 2020–21 % | Borne Δ LAST récente pp | Borne Δ COUNT8 récente pp | Borne Δ rotation récente pp | Cap récent % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 | — | — | — | — |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | — | — | — | — |
| PRIOR-SHIFT | 49,956 | 51,410 | 54,814 | 52,906 | 50,526 | 53,038 | -7,256 | -3,437 | 0,213 | 57,362 |
| PRIOR-SHIFT-ROT | 48,978 | 52,399 | 56,427 | 51,020 | 52,200 | 49,484 | -12,688 | -7,295 | -7,097 | 57,362 |
| PRIOR-CLOSEOUT | 44,555 | 48,434 | 50,131 | 52,338 | 51,253 | 49,634 | -11,491 | -7,074 | -8,399 | 57,610 |
| PRIOR-CLOSEOUT-ROT | 43,061 | 50,650 | 50,314 | 52,885 | 51,668 | 55,269 | -4,927 | -0,982 | 3,017 | 57,392 |
| PRIOR-REJECT | 47,713 | 46,474 | 49,239 | 44,880 | 46,917 | 52,983 | -7,081 | -3,324 | 1,155 | 57,362 |
| PRIOR-REJECT-ROT | 47,413 | 49,890 | 49,855 | 48,669 | 49,509 | 47,933 | -14,426 | -9,228 | -9,417 | 57,362 |

SHIFT et REJECT réels récents dépassent leurs rotations à histogramme inchangé (bornes +0,213 et +1,155 pp), mais restent largement sous LAST et COUNT8. SHIFT 53,038 % vs LAST 57,362 %, 111R138D (classe0 41R79D, classe1 70R59D). REJECT 52,983 %, 85R114D (classe0 30R60D, classe1 55R54D). Cette dernière rotation perd beaucoup (47,933 %) et CLOSEOUT réel 49,634 % perd face à son témoin 55,269 %. Les bornes de direction ne récompensent donc pas systématiquement l'ordre réel. Les observations OHLC ne prouvent aucun parcours intrabougie. Les plafonds récents SHIFT/REJECT sont exactement LAST même avec couverture duale 731/655 sur 731 ; aucune promesse de gain structurel.

Maximum global 56,427 % pour SHIFT-ROT 2017 (b−0,369 vs LAST, +1,510 vsCOUNT8), plafond maximal 59,197 % en 2015 sur ce même témoin mais BA réelle 48,978 %. 3/36 bornes positives LAST, 2/36 COUNT8, 0 simultanément, 0 BA ou plafond soutenu ≥60 %, 0 alias LAST. Aucune promotion ni retune. Réserve 2022–26 fermée.

Rejeu : `node run.js <CSV borné 2012–21>` ; vérification FNV et calendrier dans le script. Aucun prix, résultat par origine ou poids publié. Pas de conclusion financière.
