# H1-841 · MOMENTSEAM

**Contradire un moment par l’autre ne bat pas le repère horaire.** Les mouvements positifs et négatifs ont chacun une date moyenne pondérée et une moyenne de date au carré. À la première minute où les deux classements se contredisent alors que la date moyenne garde son ordre précédent, le token ferme. La fixture montre la contradiction à 5 minutes, distincte du signe du calendrier linéaire et absente du témoin à poids unitaires. Les moments sont ancrés au début de la fenêtre ; leurs comparaisons ne sont pas un déplacement indépendant de cet ancrage.

Sur **43 795 heures appariées**, 2017–21 : **31 597** fermetures à la minute (72,15 %, médiane 11 min), contre **8 626** avec des pas de 5 min. TRAIN court **17 416** origines, **8 406** fermetures minute ; TRAIN long **34 619** origines et **15 738** fermetures.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Transition pondérée M1 | 31597 | 55,662 % | 55,676 % |
| Première contradiction sans attente d’un accord | 33981 | 55,642 % | 55,645 % |
| Signes à poids égaux | 30506 | 55,750 % | 55,738 % |
| Transition pondérée 5 min | 8626 | 55,629 % | 55,637 % |

BA sur 43 800 origines, les cinq fenêtres invalides et les fragments ouverts conservent CUT. Le principal change **305 décisions**, cède **0,038 point** face à CUT (IC apparié par mois 95 % [−0,125 ; +0,051]). Les signes à poids égaux donnent un pointage nominal au-dessus de CUT mais aucun avantage n’est établi ; la variante court modifie 615 décisions et dégrade le Brier. L’ampleur brute des mouvements n’apporte pas un gain ici. Réserve 2022–26 fermée, or non testé, aucun ordre.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/momentseam_h1_841.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/momentseam_h1_841.py <sortie>`.
