# H1 — Des arcs qui ne réécrivent pas leurs signes, sans gain de prévision

| Bras | 2020 précision équilibrée | 2021 | 2020 Brier ↓ | 2021 |
|---|---:|---:|---:|---:|
| CUT local | **56,830 %** | 53,807 % | **0,244244** | 0,248220 |
| Sans ordre | 56,255 % | **53,878 %** | 0,244954 | **0,248099** |
| Arcs chronologiques | 55,856 % | 53,670 % | 0,245203 | 0,248994 |
| Arcs témoins inversés | 56,240 % | 53,205 % | 0,245295 | 0,249157 |

**48 tokens constatés** par ordre contre 12 pour le contrôle ; le miroir change le token sur **5 670 / 5 875** heures (cohortes appariées de 8 760). Réparations / dégradations chronologiques : **516/596** puis **843/857**. Intervalles par mois de l’écart contre CUT : [−1,584 ; −0,409], puis [−1,075 ; +0,874] points. La grammaire représente l’ordre sans le réécrire, mais son surcroît d’information n’a pas rendu le décodage plus fiable. Le petit avantage ponctuel du bras simple en 2021 n’est pas reproduit.

26 279 origines initiales, même apprentissage après clôture, unité de compte UTC. La fixture confirme que prolonger une trajectoire ne réétiquette aucune innovation déjà émise. Les deux champs agrégés du JSON `changed_by_rotation` et `nontrivial` désignent respectivement les changements sous inversion (pas sous rotation) et la présence d’un dernier arc. Aucun fit sur 2022–26.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Fixture GRAM](../20261216_gram_chord_prefix_repaint/REPORT.md). Rejouer avec le parent et le loader du [test d’amorce](../20261216_h1_eth_prewarm_90day/REPORT.md), depuis la racine : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`.
