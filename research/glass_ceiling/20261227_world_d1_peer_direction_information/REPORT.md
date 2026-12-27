# Token monde · Information directionnelle unique des signes des pairs

56 diagnostics empiriques, 22 400 permutations et rotations conditionnelles, **aucun ajustement ni nouvel expert**. Archives natives Bitstamp 16 SHA, quatre actifs, 365 jours 2019 puis 731 jours 2020/21, réserve fermée. Fixtures et borne information réussies. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

| Cible | TEST | Raffinement | I*(Y;X|Z) nats | p95 permutation | p95 rotation | BA oracle fine | Δ oracle (pp) |
|---|---|---|---:|---:|---:|---:|---:|
| BTC | 2019 | MAJ | 0.001875 | 0.010246 | 0.007641 | 52.364 % | 1.358 |
| BTC | 2019 | COUNT | 0.010955 | 0.018959 | 0.017910 | 53.961 % | 2.956 |
| BTC | 2019 | FULL | 0.026123 | 0.034135 | 0.034529 | 56.735 % | 5.729 |
| BTC | 2019 | PAIR-01 | 0.006457 | 0.018649 | 0.015996 | 53.100 % | 2.095 |
| BTC | 2019 | PAIR-02 | 0.007004 | 0.017253 | 0.017962 | 53.893 % | 2.888 |
| BTC | 2019 | PAIR-12 | 0.009600 | 0.018944 | 0.018257 | 54.990 % | 3.985 |
| BTC | 2019 | LAG-FULL | 0.018220 | 0.032864 | 0.036447 | 55.258 % | 4.252 |
| ETH | 2019 | MAJ | 0.000974 | 0.007811 | 0.007440 | 56.510 % | 0.000 |
| ETH | 2019 | COUNT | 0.010663 | 0.017752 | 0.017816 | 58.458 % | 1.948 |
| ETH | 2019 | FULL | 0.023422 | 0.034720 | 0.036204 | 59.370 % | 2.860 |
| ETH | 2019 | PAIR-01 | 0.008509 | 0.016674 | 0.016655 | 58.371 % | 1.861 |
| ETH | 2019 | PAIR-02 | 0.006904 | 0.017008 | 0.016460 | 57.803 % | 1.293 |
| ETH | 2019 | PAIR-12 | 0.008676 | 0.017385 | 0.016349 | 57.930 % | 1.420 |
| ETH | 2019 | LAG-FULL | 0.024326 | 0.036066 | 0.036291 | 60.233 % | 3.723 |
| XRP | 2019 | MAJ | 0.007339 | 0.009200 | 0.010574 | 59.691 % | 1.591 |
| XRP | 2019 | COUNT | 0.015449 | 0.016564 | 0.017370 | 60.377 % | 2.278 |
| XRP | 2019 | FULL | 0.020178 | 0.037181 | 0.032769 | 61.440 % | 3.341 |
| XRP | 2019 | PAIR-01 | 0.010957 | 0.018568 | 0.017595 | 60.204 % | 2.104 |
| XRP | 2019 | PAIR-02 | 0.008803 | 0.014845 | 0.019461 | 59.578 % | 1.478 |
| XRP | 2019 | PAIR-12 | 0.009196 | 0.017400 | 0.018029 | 59.608 % | 1.508 |
| XRP | 2019 | LAG-FULL | 0.023900 | 0.034775 | 0.035385 | 60.513 % | 2.413 |
| LTC | 2019 | MAJ | 0.001845 | 0.009763 | 0.007896 | 54.655 % | 0.946 |
| LTC | 2019 | COUNT | 0.006860 | 0.017901 | 0.014577 | 56.502 % | 2.793 |
| LTC | 2019 | FULL | 0.029870 | 0.035195 | 0.032652 | 59.940 % | 6.231 |
| LTC | 2019 | PAIR-01 | 0.010319 | 0.016082 | 0.016609 | 57.508 % | 3.799 |
| LTC | 2019 | PAIR-02 | 0.013495 | 0.017547 | 0.018641 | 57.027 % | 3.318 |
| LTC | 2019 | PAIR-12 | 0.020976 | 0.017614 | 0.018672 | 57.853 % | 4.144 |
| LTC | 2019 | LAG-FULL | 0.039109 | 0.035926 | 0.035995 | 58.176 % | 4.467 |
| BTC | 2020–2021 | MAJ | 0.005613 | 0.004323 | 0.004458 | 58.591 % | 1.229 |
| BTC | 2020–2021 | COUNT | 0.010369 | 0.009909 | 0.008749 | 59.495 % | 2.133 |
| BTC | 2020–2021 | FULL | 0.015045 | 0.017870 | 0.018920 | 60.273 % | 2.911 |
| BTC | 2020–2021 | PAIR-01 | 0.008169 | 0.010281 | 0.009961 | 59.206 % | 1.844 |
| BTC | 2020–2021 | PAIR-02 | 0.005820 | 0.009050 | 0.008991 | 58.557 % | 1.195 |
| BTC | 2020–2021 | PAIR-12 | 0.012648 | 0.009438 | 0.009675 | 60.270 % | 2.908 |
| BTC | 2020–2021 | LAG-FULL | 0.007473 | 0.016287 | 0.016825 | 58.695 % | 1.333 |
| ETH | 2020–2021 | MAJ | 0.010279 | 0.004320 | 0.004097 | 58.684 % | 3.413 |
| ETH | 2020–2021 | COUNT | 0.015106 | 0.009180 | 0.007704 | 58.684 % | 3.413 |
| ETH | 2020–2021 | FULL | 0.022453 | 0.016498 | 0.018168 | 59.015 % | 3.744 |
| ETH | 2020–2021 | PAIR-01 | 0.016438 | 0.009208 | 0.009720 | 58.573 % | 3.303 |
| ETH | 2020–2021 | PAIR-02 | 0.013175 | 0.008416 | 0.008290 | 58.393 % | 3.122 |
| ETH | 2020–2021 | PAIR-12 | 0.011599 | 0.009723 | 0.010069 | 58.269 % | 2.998 |
| ETH | 2020–2021 | LAG-FULL | 0.004938 | 0.017956 | 0.017335 | 56.349 % | 1.078 |
| XRP | 2020–2021 | MAJ | 0.003747 | 0.004166 | 0.004133 | 57.538 % | 0.854 |
| XRP | 2020–2021 | COUNT | 0.008683 | 0.008277 | 0.009226 | 58.278 % | 1.594 |
| XRP | 2020–2021 | FULL | 0.012254 | 0.017068 | 0.016364 | 58.781 % | 2.097 |
| XRP | 2020–2021 | PAIR-01 | 0.003765 | 0.008502 | 0.008612 | 57.264 % | 0.580 |
| XRP | 2020–2021 | PAIR-02 | 0.008480 | 0.009398 | 0.009209 | 58.698 % | 2.014 |
| XRP | 2020–2021 | PAIR-12 | 0.005763 | 0.007683 | 0.007398 | 58.133 % | 1.449 |
| XRP | 2020–2021 | LAG-FULL | 0.012451 | 0.017930 | 0.017318 | 58.063 % | 1.379 |
| LTC | 2020–2021 | MAJ | 0.001764 | 0.004608 | 0.003747 | 54.245 % | 0.999 |
| LTC | 2020–2021 | COUNT | 0.005924 | 0.008866 | 0.008649 | 54.710 % | 1.465 |
| LTC | 2020–2021 | FULL | 0.014759 | 0.015627 | 0.017485 | 56.589 % | 3.343 |
| LTC | 2020–2021 | PAIR-01 | 0.002349 | 0.008905 | 0.008843 | 54.004 % | 0.758 |
| LTC | 2020–2021 | PAIR-02 | 0.012249 | 0.007953 | 0.009090 | 56.536 % | 3.291 |
| LTC | 2020–2021 | PAIR-12 | 0.007237 | 0.007621 | 0.009189 | 55.889 % | 2.643 |
| LTC | 2020–2021 | LAG-FULL | 0.014620 | 0.016909 | 0.015461 | 57.048 % | 3.803 |

## Apport conditionnel de chaque pair
La différence I(FULL)−I(PAIR sans ce pair) ne mesure pas un effet causal ni une estimation sans biais ; chaque ajout de degré de liberté peut gonfler I empirique.

| Cible | TEST | Pair 0 / contribution | Pair 1 / contribution | Pair 2 / contribution |
|---|---|---|---|---|
| BTC | 2019 | ETH 0.016524 | XRP 0.019120 | LTC 0.019666 |
| ETH | 2019 | BTC 0.014746 | XRP 0.016518 | LTC 0.014913 |
| XRP | 2019 | BTC 0.010982 | ETH 0.011375 | LTC 0.009220 |
| LTC | 2019 | BTC 0.008894 | ETH 0.016375 | XRP 0.019551 |
| BTC | 2020–2021 | ETH 0.002397 | XRP 0.009225 | LTC 0.006876 |
| ETH | 2020–2021 | BTC 0.010854 | XRP 0.009277 | LTC 0.006015 |
| XRP | 2020–2021 | BTC 0.006491 | ETH 0.003775 | LTC 0.008489 |
| LTC | 2020–2021 | BTC 0.007522 | ETH 0.002510 | XRP 0.012409 |

**Piste discriminante BTC :** en 2020/21, le coarse oracle est 57,362 %, FULL 60,273 % mais I 0,015045 nat sous les deux placebos. Le couple XRP/LTC seul (PAIR-12) donne quasiment la même BA oracle **60,270 %**, I 0,012648 nat au-dessus des deux p95 (0,009438/0,009675). MAJ et COUNT dépassent également leurs p95, oracle 58,591 et 59,495 %. En 2019, PAIR-12 oracle 54,990 % et I 0,009600, sous les deux placebos ; aucun transfert établi. Ne pas sélectionner après lecture un seul couple et prétendre une validation. Si test de modèle, comparer les trois pairs de façon fixe, prendre toute décision de sélection sur TRAIN seulement et tester sur lot vraiment neuf ; ici, dates réutilisées restent exploratoires. Si des vecteurs d'un ancien test identique existent, préférer le diagnostic à un nouveau fit.

ETH récent : plusieurs états pairs dépassent les deux placebos, FULL oracle 59,015 % contre coarse 55,271 %. Cela ne démontre ni preuve de gain causal, ni transfert sur BTC. XRP 2019 plusieurs oracles >60 % mais sous leurs placebos ; LTC 2019 PAIR-12/retard avec I au-dessus des placebos sans oracle 60 %. Les effets changent selon actif/période. Les rotations conservent l'ordre cyclique de chaque sous-séquence dans bloc et dernier signe, pas une autocorrélation calendaire arbitraire. Pas de test multiple corrigé. Aucune promotion ni retune. 
