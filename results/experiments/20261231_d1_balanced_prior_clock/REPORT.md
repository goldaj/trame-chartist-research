# J+1 · Prior de probabilité, cible directionnelle inchangée

Préenregistrement `c291e18f503a07da13d63a965ec7b5fa50ea4ca5`. 48/48 agrégats parent exacts (30 têtes,18 ancres), 225 géométries,116 préfixes; 2 relectures 5,188/5,084 s identiques. 120 comparaisons de probabilité, pas de nouveau modèle ni nouvelle stratégie. Le contrôle q>π conserve exactement toutes les directions pour les quatre variantes, toutes origines. La réception simulée est celle des bougies closes du corpus, non une mesure réelle d'un flux réseau.

| Tête (2020–21) | BA % fixe | Brier brut h | TRAIN | CAL | ROLL365 | BA naïve ROLL365 % |
|---|---:|---:|---:|---:|---:|---:|
| LINEAR-LAST | 57.362 | 0.249308 | 0.247349 | 0.248195 | 0.249181 | 50.956 |
| RAW4 | 54.408 | 0.249530 | 0.247573 | 0.248418 | 0.249406 | 48.974 |
| CROSS4 | 53.954 | 0.249472 | 0.247466 | 0.248342 | 0.249318 | 51.428 |
| SCALAR | 52.919 | 0.249021 | 0.247117 | 0.247928 | 0.248835 | 49.605 |
| PERM-SCALAR | 57.362 | 0.249437 | 0.247473 | 0.248322 | 0.249311 | 51.033 |

Sur les 30 couples tête/fenêtre, chacune des réinsertions TRAIN, CAL et ROLL365 améliore ponctuellement Brier **et** logloss non pondérés dans 15/30 (pas de borne d'inférence pour ces pertes). Chacune surpasse le témoin prior seul correspondant dans seulement 10/30. En particulier, la tête LINEAR-LAST récente : h est un score équilibré de BA57,362 %, Brier brut .249308; TRAIN .247349 vs prior seul .248040, CAL .248195 vs .248887, ROLL365 .249181 vs .249877. Le seuil q>.5 TRAIN donne BA50,000 % et 398/731 décisions changées, alors que q>π reste exactement identique. ROLL365 au seuil brut : BA50,956 %, 358 décisions changées. La réinsertion peut améliorer le score probabiliste sans un seul changement de décision quand le seuil équilibré reste cohérent. 

Sur les 30 cas, le seuil brut crée 6 386 bascules TRAIN, 5 369 CAL, 5 386 ROLL365 ; 6/6/8 bornes de différence positives contre leur propre seuil équilibré, sans confirmation ou promotion. Cela ne démontre ni un gain de grammaire ni la calibration réelle du modèle : le changement de prior n'est pas garanti sous changement de distribution conditionnelle et aucune réinsertion ne transporte systématiquement. Les prior-only ne sont pas des modèles d'amplitude. Le précédent score Brier équilibré demeure correctement nommé.

Diagnostic uniquement, compteur de lots/évaluations de stratégie inchangé, réserve fermée. Rejeu `node check.js <CSV borné 2012–2021>`.
