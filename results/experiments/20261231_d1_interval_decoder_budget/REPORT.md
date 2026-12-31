# Budget du décodeur des deux relations d'intervalles · J+1

[Préenregistrement code et protocole](https://github.com/goldaj/trame-chartist-research/commit/e2f9959799603697ef7bc4a2da22aa1d0ef043ff). 54 évaluations/rejeux,12/12 LAST/COUNT exacts,42 autres (dont six permutations catégorielles exactes et six LINEAR-LAST alias). 225 paires géométriques,25/25 codes bijectifs,116 préfixes ; deux reprises identiques (5,683/5,795 s). Réserve fermée.

| TEST | N | LAST | COUNT8 | JOINT | PERM-JOINT | LINEAR-LAST | RAW4 | CROSS4 | SCALAR | PERM-SCALAR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 55.274 | 45.337 | 45.337 | 44.059 | 47.663 | 46.583 | 44.292 | 44.059 |
| 2016 | 366 | 46.932 | 54.954 | 52.894 | 52.894 | 46.932 | 45.852 | 44.093 | 46.932 | 46.932 |
| 2017 | 365 | 53.403 | 49.180 | 46.707 | 46.707 | 53.403 | 46.200 | 46.569 | 52.754 | 49.410 |
| 2018 | 365 | 55.632 | 51.347 | 48.411 | 48.411 | 55.632 | 46.118 | 47.895 | 55.010 | 55.632 |
| 2019 | 365 | 48.995 | 50.239 | 47.298 | 47.298 | 48.995 | 48.945 | 47.683 | 47.117 | 47.746 |
| 2020–21 | 731 | 57.362 | 52.992 | 49.907 | 49.907 | 57.362 | 54.408 | 53.954 | 52.919 | 57.362 |

BA en %. **La catégorie est invariante :** JOINT et PERM-JOINT mêmes décisions dans les six fenêtres, malgré réétiquetage bijectif. 15–18/25 mots distincts selon fenêtre ; récent 16/25,725/731 origines soutenues, oracle double58,296 seulement, réalisation49,907 % vsLAST57,362. Une borne positive LAST en2016 (.408pp) dupliquée par l'alias mais −4,576 COUNT ; pas de transport.

**Le décodeur numérique ne l'est pas :** SCALAR récent52,919 % vs PERM-SCALAR57,362 (exact LAST), 278 décisions changées,156R122D en permutant les numéros (borne+.183pp). Aucun gain d'information n'a été ajouté. Le Brier équilibré SCALAR est meilleur (.249068 contre .249424), donc même le progrès de calibration ne résout pas la décision.

**À budget égal :** RAW4 54,408 %, CROSS4 53,954 %, deux modèles à six coefficients chacun. CROSS−RAW −.453pp,99R103D, borne−3,126pp ; Brier .249408 vs .249526, amélioration de perte sans amélioration du sens. 0/6 bornes positives CROSS vs RAW ; 0/42 bornes conjointes LAST+COUNT (2 LAST, même catégorie dupliquée ; 5 COUNT dont modèles aliases), 0 BA≥60. Ces résultats isolent bien l'arbitraire de l'ordre des identifiants ; ne pas promouvoir le codage permuté parce qu'il évite simplement une dégradation. Catégorie à budget distinct indiqué, non preuve comparative de capacité égale. TWIN gelé descriptif56,317 %, pas de sélection ni promotion. Aucun prix, poids ou résultat individuel publié.
