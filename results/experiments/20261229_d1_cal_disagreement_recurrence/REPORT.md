# Récurrence des désaccords J+1

Protocole préenregistré avant calcul : [PROTOCOL.md](PROTOCOL.md), commit `9d39c587e6f1b0f51cb2932d3d0af2f901784a96`. Test de la durée entre deux désaccords des décodeurs, indépendamment du résultat passé. Réserve 2022–2026 fermée. Six fenêtres DEV chronologiques 2015–2021, TRAIN antérieur à CAL, même cible et support que le parent. L'horloge commence dans TRAIN avec décodeurs gelés ; aucune prédiction de TRAIN n'est comptée comme performance. Au jour t, le dernier désaccord strictement antérieur est utilisé ; le désaccord courant met l'horloge à jour pour les origines suivantes. Labels CAL employés uniquement pour établir la porte, aucun label TEST pour l'horloge. Les seuils 7 jours et 12 désaccords n'ont pas été modifiés.

## Contrôles

- 54/54 statistiques des décodeurs et 48/48 plafonds identiques au parent `20261229_d1_cal_disagreement_split_guard` (comparaison JSON complète), hash FNV-1a source vérifié, 18 450 fixtures et 116 préfixes des features. Deux exécutions identiques (5195 et 5115 ms).
- 54 scores décodeurs + 288 scores de route (six fenêtres × huit donneurs × six routes), 48 plafonds diagnostiques. Les 48 couples sont comptés même sans activation. Bootstrap apparié, 1 000 blocs circulaires de 30 jours; quantile 5 %.
- SAME/LAG/PARITY différents de FAST sur respectivement 687/418/3 352 occasions de désaccord des couples-fenêtres. FAST actif dans 37/48 couples, SAME 38/48, POOL 36/48, LAG 35/48, PARITY 36/48. FAST change 576 décisions contre POOL, SAME 1 366, LAG 419, PARITY 1 114. Pas d'assimilation d'un état différent à une décision différente.

## Résultats

| Donneur, DEV 2020–21 | POOL BA % | FAST BA % | SAME BA % | LAG BA % | PARITY BA % | FAST borne vs LAST (pp) | FAST R/D vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| COUNT8 | 55.685 | 55.382 | 56.072 | 55.780 | 55.685 | -4.053 | 44/50 |
| LAG7 | 53.885 | 54.010 | 48.509 | 53.885 | 53.885 | -5.685 | 58/96 |
| CLOSELOC | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 0.000 | 0/0 |
| BODY | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 0.000 | 0/0 |
| GAP | 57.362 | 55.305 | 55.305 | 57.362 | 57.640 | -4.411 | 90/89 |
| WICK | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 0.000 | 0/0 |
| ACTIVITY | 55.281 | 57.362 | 56.743 | 57.362 | 57.411 | 0.000 | 0/0 |
| RANGE | 53.278 | 53.103 | 50.676 | 53.529 | 52.852 | -6.789 | 62/108 |

LAST = 57,362 %. Les trois couples CLOSELOC, BODY, WICK ne changent aucune décision récente, malgré quelques états différents pour CLOSELOC. RANGE FAST 53,103 %, 62 réparations/108 dégradations, borne −6,789 pp contre LAST ; SAME descend à 50,676 %. COUNT8 FAST 55,382 %, SAME 56,072 %, tous deux sous LAST. GAP FAST 55,305 %, tandis que PARITY 57,640 % n'a pas de borne positive vs LAST. ACTIVITY FAST revient exactement à LAST, ce qui ne constitue pas un gain nouveau. Sur toutes fenêtres anciennes, six FAST et cinq SAME ont une borne positive contre LAST, mais **zéro** a une borne strictement positive simultanément contre LAST, donneur, POOL, LAG et PARITY. Exemple LAG7 2019 FAST 55,011 %, borne +0,128 contre LAST et −0,513 contre POOL, −1,026 contre LAG. La durée donne un état réellement différent sans rendre le choix du donneur plus robuste.

## Conclusion

Négatif, pas de transport ni 60 % confirmé. Ne pas rechercher un meilleur seuil de durée sur ces fenêtres. Le code [run.js](run.js) lit uniquement les dates admises et [metrics.json](metrics.json) conserve des agrégats, pas les prix/prédictions. Le résultat ne préjuge pas d'une variable de marché indépendante.
