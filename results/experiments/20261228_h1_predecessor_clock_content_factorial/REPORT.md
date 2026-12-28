# Factoriel horloge × contenu H+1

Préenregistrement `e64f15127a7b5ae4670efa41d8186dc0565264f5`. Premier lancement arrêté à l'export (indices d'anciens bras hors tableau), aucun agrégat émis ; correction d'indices `a1eeb1696e28149375793f7daa857a365de750a1`, sans modifier parseur, fit ou protocole, deuxième lancement réussi. 26 244 fixtures, 209 952 vérifications préfixes, 4 835 événements exactement appariés par horloge, 16 SHA, 4/4 BA anciennes CC/PP reproduites. 

| Bras | Août–sept. BA % | Nov.–déc. BA % | Correctes nettes vs LAST | Borne delta BA pp |
|---|---:|---:|---:|---:|
| LAST | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| C-LENGTH | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| P-LENGTH | 54.907 | 57.060 | 0 / 0 | 0.000 / 0.000 |
| CC | 54.898 | 57.060 | 0 / 0 | -0.153 / 0.000 |
| PP | 54.313 | 57.528 | -8 / 7 | -1.079 / 0.033 |
| CP | 54.585 | 55.482 | -7 / -24 | -1.479 / -2.799 |
| PC | 53.920 | 57.109 | -13 / 1 | -1.833 / -0.529 |

À horloge C identique, CC et CP diffèrent en contenu dans 706/764 origines; à horloge P, PP et PC 687/770. Les croisés ont donc de la diversité d'information non réductible au q de leur propre horloge, mais aucune amélioration de BA robuste : CP−7/−24 correctes nettes, PC−13/+1 vs LAST. Les durées seules reproduisent LAST. PP est meilleur en seconde fenêtre seulement, ce résultat ancien ne se transporte pas à la première. Le croisement de contenu ne résout pas la stagnation. Ne pas modifier le poids ou seuil sur ces dates. CUT non apparié, réserve fermée, Bitstamp historique préexistant recherche non commerciale. Reproduction `python run.py Q1Q2_DIR Q3_DIR Q4_DIR DEV_DIR`; hashes dans code, agrégats uniquement.