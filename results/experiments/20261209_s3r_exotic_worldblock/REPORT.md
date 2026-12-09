# H1-906 · WORLDBLOCK

**Le premier bloc on-chain ne fait pas progresser le token monde horaire.** Les comptages partent d’un [journal ZMQ d’arrivées](https://github.com/bitcoin-data/block-arrival-times/blob/main/data/0xb10c_memo-old.csv), pas du timestamp inscrit dans le bloc. Une heure de marge suit l’observation des six successeurs de hauteur contiguë. La grille ne compte pas les hauteurs manquantes comme zéros. Temps médian depuis l’actualisation de la pointe ainsi confirmée : 6 min 51 s ; 95ᵉ percentile 29 min 50 s. Les 3 378 heures 1er juillet–19 novembre 2020 contiennent 3 316 fragments chaîne clos ; 4 196 heures en apprentissage.

| Bras sur les mêmes 3 378 heures | Précision équilibrée |
|---|---:|
| CUT gelé | 57,159 % |
| Bloc BTC seul | 56,638 % |
| Deux marchés, additifs | 56,444 % |
| Deux marchés, relations | 56,439 % |
| Bloc chaîne seul | 56,927 % |
| Ajout additif de la chaîne aux relations de marché | 56,137 % |
| Ajout avec âge et état seulement | 56,439 % |
| Ajout avec relations chaîne décalées de 24 h | 56,075 % |
| Ajout avec relations chaîne alignées | **55,995 %** |

Contre deux marchés relationnels, le candidat complet change l’écart de **−0,444 point** (IC95 % par mois **[−0,876 ; −0,111]**, borne corrigée non confirmatoire). Contre CUT, **−1,164 point [−1,806 ; −0,746]**, Brier 0,24436 au lieu de 0,24403. Cinq mois et un observateur ne suffisent pas à généraliser. La cadence confirmée (sept heures, 42 blocs médians) est seulement une mesure d’activité ; ni les frais, ni la composition des blocs ou leur diffusion aux autres nœuds ne sont testés. Pas d'or dans le pilote pour préserver apprentissage et ancienneté sur la période commune. Pas d'ajout au registre, c’est un nouveau bloc du même parseur WORLDSTATE ; prochain bloc à qualifier indépendamment avant fusion.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/worldblock_h1_906.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Correction d’un comptage synthétique (51, et non 50) et d’une ambiguïté de frontière du témoin avant lecture de l’historique ; aucun changement de règle. Données individuelles privées, réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/worldblock_h1_906.py /tmp/trame-worldblock
```
