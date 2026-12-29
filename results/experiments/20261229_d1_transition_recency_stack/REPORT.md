# La pile des dernières transitions ne transporte pas de gain J1

Protocole avant score `435d6a9b8d01128d99810a80d4efb9f78c770d1e`. FNV source vérifiée, 65 536 fixtures exhaustives, 116 préfixes, 28 codes RECENT réalisables dans les mots de seize signes (sur 1 250 nominaux), 18 observés dans chaque TRAIN. Deux exécutions identiques, 11415 et 11412 ms. 54 scores, 12/12 BA LAST et COUNT8 reproduites exactement, 42 nouveaux. Les tableaux de taille nominale laissent une masse fictive aux codes inaccessibles ; ce choix préenregistré reste une limite, surtout pour comparaison de tailles. FIRST conserve le même mot et son masque sans changer l'ordre réel, contrairement aux contrôles de raccord ROT/REVERSE-PREFIX.

| Fenêtre | LAST | COUNT8 | MASK | NEW2 | RECENT | FIRST | ROT | REVERSE | AGE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 55.274 | 50.367 | 44.574 | 49.307 | 50.308 | 51.934 | 50.056 | 49.011 |
| 2016 | 46.932 | 54.954 | 52.454 | 46.658 | 48.315 | 47.839 | 48.013 | 45.311 | 50.211 |
| 2017 | 53.403 | 49.180 | 50.263 | 45.709 | 49.852 | 51.361 | 49.623 | 46.611 | 47.875 |
| 2018 | 55.632 | 51.347 | 50.042 | 56.453 | 49.402 | 47.985 | 50.921 | 51.643 | 49.581 |
| 2019 | 48.995 | 50.239 | 50.500 | 49.256 | 48.164 | 56.571 | 48.778 | 51.866 | 47.733 |
| 2020–21 | 57.362 | 52.992 | 56.899 | 54.138 | 49.579 | 51.635 | 46.922 | 49.993 | 49.790 |

2020–21 : ordre RECENT différent de FIRST sur 714/731 origines, de ROT sur 485, de REVERSE-PREFIX sur 569. Pas de cellule TEST nouvelle dans cette fenêtre. RECENT 49,579 % vs LAST57,362 %, 137 réparations et 189 dommages, borne −11,633 pp ; vs MASK −10,761 pp, vs ROT −0,857 pp. Le masque seul 56,899 % n'améliore pas LAST (25R24D, borne −1,631 pp). NEW2 54,138 %. En 2015 RECENT49,307 dépasse LAST44,059 avec borne +0,204 pp mais COUNT8 55,274 et contrôle ROT51,934 supérieurs. FIRST 2019 56,571 contre LAST48,995 (90R64D, borne +1,900 pp ; vs MASK +2,815, vs ROT +2,002), mais 2020/21 FIRST51,635 (borne−9,262). Cette piste d'ordre des premières occurrences n'est pas transportée. La syntaxe de récence n'est pas un gain exploitable, aucune retouche et aucun 60 %. TWIN descriptif uniquement, réserve fermée.

Tous les écarts et bornes sont dans metrics.json. Rejouer `node run.js <CSV strictement borné aux lignes 1–3654>`, FNV vérifiée ; aucun prix ou choix individuel publié.
