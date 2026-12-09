# D1-679 · BLINDSPOTLEDGER — la diversité franchit 70 % seulement avec les réponses

Huit sorties récentes ajoutent **55 corrections** que les cinq familles précédentes n'apportaient jamais, soit **9,77 % des 563 angles morts**. L'effacement multi-échelle donne 10 corrections exclusives, le noyau 8 et l'attente de bloc 6. Les cinq années apportent de 6 à 15 nouvelles corrections chacune. Pas de règle pour les repérer sans la réponse.

| Comparaison | Exactitude équilibrée sur 1 826 jours |
|---|---:|
| TWIN | 54,521 % |
| Vote majoritaire de 13 | 54,732 % |
| Unanimité, repli TWIN | 54,521 % |
| Moyenne des 13 probabilités | 54,665 % |
| Sélection avec la réponse, anciennes 5 + TWIN | 69,403 % |
| Sélection avec la réponse, 13 + TWIN | 72,404 % |

Le plafond à 72,404 % n'est **pas** une prévision, ni une validation du seuil. La moyenne réelle change 114 décisions et donne +0,144 point (IC 95 % par mois **[−1,082 ; +1,356]**), Brier 0,247798 contre 0,247736 TWIN. Même avec zéro dégradation, il faudrait récupérer dans l'ordre de 87 % du gain équilibré rétrospectif disponible pour atteindre 70 %. Avec des dégradations, l'exigence monte encore. Ne pas apprendre la reconnaissance des cas sur MONITOR.

Alignement exact, fixture et ancien plafond reproduits, deux replays de l'agrégat identiques (0,289 s au premier CPU). Les limites de couverture restent avec repli inchangé. Pas de cibles de la réserve, de fit ou de prévisions par cas publiées.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p daily679/{a,b}
python -m research.token_grammar.blindspotledger_d1_679 daily679/a/metrics.json
python -m research.token_grammar.blindspotledger_d1_679 daily679/b/metrics.json
cmp daily679/{a,b}/metrics.json
```
