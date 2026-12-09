# D1-681 · RELAYGATE — aucun gain établi entre les grammaires

La meilleure des quatre cases compte 91 victoires de l'effacement sur 171 désaccords, soit **52,71 %** après lissage, sous le seuil fixé de 54 %. Les quatre cases ont chacune assez d'exemples (111–171) mais aucune n'est activée par la règle. Le relais choisit les rangs même sur les 735 désaccords de 2017–21 ; son témoin haché de fréquence égale ne change rien non plus.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Relais / rangs / hachage à fréquence nulle | 50,631 % | 0,249909 |
| Moyenne | 50,563 % | 0,249621 |
| Effacement | 50,428 % | 0,249772 |

Écart relais–TWIN sur 1 826 jours **−3,889 points**, IC apparié mensuel **[−7,010 ; −0,675]**. Ce test n'apporte aucune preuve pour ou contre une bascule **active** puisque le relais n'a jamais quitté les rangs. Les deux décodeurs, ajustés avant chaque mois, ne sont pas TWIN ; la règle de choix est quant à elle gelée sur les seuls jours antérieurs à 2017. Ne pas abaisser le seuil a posteriori. Le résultat négatif pousse à essayer des candidats aux désaccords mieux expliqués avant de complexifier le sélecteur.

Fixture, origine et labels vérifiés, deux replays privés/agrégés identiques, choix et sources épinglés par empreinte, 0,706 s au premier calcul. Réserve fermée, aucun ordre ni résultats individuels publiés.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.relaygate_d1_681 daily681/a
python -m research.token_grammar.relaygate_d1_681 daily681/b
cmp daily681/{a,b}/metrics.json
cmp daily681/{a,b}/private_predictions.npz
cmp daily681/{a,b}/selection.json
```
