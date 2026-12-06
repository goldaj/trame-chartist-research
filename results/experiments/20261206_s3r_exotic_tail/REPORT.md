# H1-116 · TAIL : quatre champs terminaux pour expliquer CENSOR
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/7c199ebc6d917daa34575cb0d2e6d942a32e5b4f/research/s3r_exotic/PROTOCOL_116_TAIL.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/tail.py). 43 800 origines H1 2017–21 ; mêmes labels et dates que CUT et CENSOR à −5 min.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| early | 55,6437 % | 0.2456393 |
| hour | 55,0115 % | 0.2469129 |
| min5 | 54,3397 % | 0.2476641 |
| restore | 54,5644 % | 0.2469863 |
| rotation | 55,6583 % | 0.2456014 |
| small | 55,6965 % | 0.2456380 |
| tail | 55,6491 % | 0.2455985 |
| whole | 55,5427 % | 0.2455992 |

**À entrées complètes**, l'ajout explicite des quatre champs donne 55,6491 % contre 55,7143 % sans ajout (IC apparié mensuel 95 % -0.170 à 0.039 point). Le témoin à segment précédent atteint 55,6437 %, celui qui ne change que la dernière position au sein du segment 55,6583 %. Aucun gain attribuable selon le test commun aux trois comparaisons.

**Diagnostic de suffisance :** on passe de **54,3397 % à 54,5644 %** en réintroduisant seulement ces quatre champs à la clôture auparavant censurée, contre 55,7143 % pour CUT complet. Cela ne permet pas de prédire cinq minutes plus tôt : les quatre champs contiennent des prix et volumes de ces cinq dernières minutes. Ne pas traiter la récupération d'une partie du score comme un gain au-delà de CUT.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats par pli. Fixtures de rotation, invariance, trous et versions CUT/CENSOR identiques. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer CUT-54 et CENSOR-115 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.tail --manifest input-manifest.json --out exotic116`. Aucune réserve ni prédiction individuelle publiée.
