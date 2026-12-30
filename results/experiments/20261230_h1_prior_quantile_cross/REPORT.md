# Franchissements des niveaux antérieurs H+1 : pas de correction robuste

[Protocole](PROTOCOL.md) gelé au commit `8a523fcd95d02f27e3f2ddd2e18f049bbf682537` avant calcul. [Code](run.py) · [Agrégats](metrics.json). 124/124 BA parent identiques, 12 nouveaux scores, 136 évaluations/rejeux. 16 fichiers SHA-256, 364 contrôles de préfixe. Fixture spécifique passée avant le marché : 180 cas géométriques, 729 cas de niveau différé (96/272/292 distinctions de bin). CPU un thread, 18,493 s puis 19,918 s, sorties complètes identiques octet pour octet, SHA-256 `4fa35b51390b74021a96c583ed479e41fbecd82824c3bfb18b41c4dfcc9140d8`. L'agrégat publié résume tous les BA parent et toutes les métriques des six bras nouveaux ; le code reproduit la sortie complète. Aucun prix, cas individuel ni réserve.

**2019 novembre–décembre (1 335h) :** PRIOR-QCROSS 56,975 % vs LAST57,019 % et COUNT8 57,022 %. Les 82 changements de direction font 40 réparations et 42 dégradations (toutes 40 réparations classe 1 et toutes 42 dégradations classe 0), b−1,039 pp contre LAST, −1,001 contre COUNT8, −0,957 contre témoin retardé malgré BA témoin56,317. PRIOR-BCROSS 56,739 % vs retardé55,939 ; b−1,315 LAST et −.520 témoin. Les deux variantes CROSSDIFF restent égales à LAST sur les deux fenêtres (4/12 alias). Août–septembre : LAST54,954, QCROSS54,894, BCROSS53,528, aucun gain. Le support double couvre 1 335/1 335 par bras. Le meilleur score est LAST reproduit 57,019 %, le cap double maximal 57,249 % pour LAG2-CROSSDIFF et score joué égal LAST. 0/12 borne positive LAST ou COUNT8, 0 BA ou cap double ≥60 %. Le changement de seuils de référence modifie les codes mais pas la capacité démontrée de reconnaître les corrections.

Le contrôle par retard n'est ni une permutation de distribution ni un témoin à budget de bascules égal ; il sert à vérifier si la structure récente est plus utile que celle de deux bougies plus tôt. Aucune promotion, aucun retuning. Les 55,308 % de CUT gelé ne sont pas appariés ici. 

| Fenêtre | Bras | BA % | Borne vs LAST pp | Borne vs COUNT pp | Borne vs témoin retardé pp | R/D vs LAST | R/D cl0 | R/D cl1 | Support double | Cap double % |
|---|---|---:|---:|---:|---:|---|---|---|---:|---:|
| 2019AugSep | PRIOR-QCROSS | 54,894 | -1,250 | -1,525 | -0,881 | 42/47 | 0/47 | 42/0 | 1335 | 54,954 |
| 2019AugSep | LAG2-QCROSS | 54,210 | -1,985 | -2,274 | -2,153 | 60/71 | 28/45 | 32/26 | 1335 | 54,994 |
| 2019AugSep | PRIOR-BCROSS | 53,528 | -2,655 | -2,921 | -1,831 | 41/65 | 0/65 | 41/0 | 1335 | 55,073 |
| 2019AugSep | LAG2-BCROSS | 53,943 | -2,163 | -2,521 | -0,997 | 39/57 | 0/57 | 39/0 | 1335 | 54,954 |
| 2019AugSep | PRIOR-CROSSDIFF | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 0/0 | 0/0 | 1335 | 55,115 |
| 2019AugSep | LAG2-CROSSDIFF | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 0/0 | 0/0 | 1335 | 55,401 |
| 2019NovDec | PRIOR-QCROSS | 56,975 | -1,039 | -1,001 | -0,957 | 40/42 | 0/42 | 40/0 | 1335 | 57,019 |
| 2019NovDec | LAG2-QCROSS | 56,317 | -2,263 | -2,267 | -2,157 | 64/74 | 27/50 | 37/24 | 1335 | 57,178 |
| 2019NovDec | PRIOR-BCROSS | 56,739 | -1,315 | -1,292 | -0,520 | 34/39 | 0/39 | 34/0 | 1335 | 57,232 |
| 2019NovDec | LAG2-BCROSS | 55,939 | -2,219 | -2,213 | -2,045 | 38/54 | 0/54 | 38/0 | 1335 | 57,019 |
| 2019NovDec | PRIOR-CROSSDIFF | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 0/0 | 0/0 | 1335 | 57,019 |
| 2019NovDec | LAG2-CROSSDIFF | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 0/0 | 0/0 | 1335 | 57,249 |
