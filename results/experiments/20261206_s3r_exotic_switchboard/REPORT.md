# H1-87 · SWITCHBOARD

**55,609 % contre 55,714 % pour CUT**. Les transitions jointes prix-volume ne dépassent ni le socle additif ni la fréquence marginale. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Indicateurs additifs | 55,627 % | 0,245631 |
| SWITCHBOARD | 55,609 % | 0,245613 |
| Fréquence marginale | 55,631 % | 0,245631 |
| Contexte retardé | 55,622 % | 0,245632 |
| Contraste seul | 55,606 % | 0,245631 |

SWITCHBOARD – CUT : −0,105 point, IC mensuel apparié 95 % −0,297 à +0,086 point (1/5 années). SWITCHBOARD – additif : −0,018 point (−0,113 à +0,084; 2/5). SWITCHBOARD – marginal : −0,022 point (−0,119 à +0,083; 3/5). Le Brier légèrement meilleur que CUT (−0,012 % relatif) ne vaut pas preuve en direction.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_87_SWITCHBOARD.md) : `b3fa51be46efa76ef9ad3155330632e40d699d61`. Tests synthétiques : prix-volume causal, rang stable à un changement d'échelle, miroir du contraste, dictionnaire invariant aux exemples hors TRAIN, contrôles intraminute hérités. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.switchboard --manifest input-manifest.json --out exotic87`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas raffiner encore ces neuf états. Tester la géométrie à deux échelles via la différence entre le chemin de marché à quatre points et son interpolation projetée depuis le dernier segment, avec un témoin sans la synchronisation entre échelles.
