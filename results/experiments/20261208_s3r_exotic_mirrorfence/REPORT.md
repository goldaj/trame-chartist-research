# H1-706 MIRRORFENCE — ce qui se répète en miroir

**Aucun gain de direction.** Les deux moitiés d'une fenêtre sont rarement des miroirs parfaits : 92 origines ajustées ont une chaîne complète de huit signes dans au moins un canal et un sens. Les chaînes partielles existent mais n'aident pas face au témoin à même ordre.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Marges seules | 55,687 % | 0,245603 | 315 / 329 |
| Ordre parallèle | 55,745 % | 0,245601 | 562 / 551 |
| Miroir décalé | 55,591 % | 0,245613 | 420 / 476 |
| Miroir pur | 55,676 % | 0,245620 | 434 / 454 |

43 800 origines, 43 056 ajustées. Sur celles-ci, le miroir change 39 848 vecteurs par rapport à l'ordre parallèle. Écart vs CUT −0,039 point, IC mensuel 95 % [−0,180 ; +0,094] ; vs parallèle −0,070 [−0,208 ; +0,070] ; vs miroir décalé +0,085 [−0,015 ; +0,187]. Le score nominal du témoin parallèle n'a pas été testé comme contraste primaire et n'établit aucun nouveau repère. Les zéros peuvent correspondre dans l'identité comme dans l'inversion ; aucune attribution à un mécanisme de marché.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/mirrorfence_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.mirrorfence_h1 sortie`. Vérifié : inversion distincte, premier désaccord casse la chaîne, mutation future neutre. Deux replays exacts (1,77 et 1,78 s). Pas de réserve 2022–26, aucun ordre, aucun PnL.