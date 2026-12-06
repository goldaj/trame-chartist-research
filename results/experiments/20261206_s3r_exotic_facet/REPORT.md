# H1-88 · FACET

**55,716 % contre 55,714 % pour CUT**, une différence de +0,002 point non établie, inférieure aux deux témoins. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| FACET | 55,716 % | 0,245722 |
| Pente horizontale | 55,718 % | 0,245707 |
| Pente retardée | 55,725 % | 0,245703 |
| Résidu terminal seul | 55,704 % | 0,245662 |

FACET – CUT : +0,002 point, IC mensuel apparié 95 % −0,142 à +0,151 point (2/5 années). FACET – horizontal : −0,002 point (−0,088 à +0,081; 2/5). FACET – retardé : −0,009 point (−0,090 à +0,071; 2/5). Ce n'est pas une amélioration attribuable à la dernière pente.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_88_FACET.md) : `d0b11606be753ab99a45d5eac37c642d38e9b163`. Tests synthétiques : projection sur rampe, trajet passé, sensibilité au choix de pente, échelle et futur invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.facet --manifest input-manifest.json --out exotic88`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas faire varier plus finement la pente. Tester le coût de discrétiser la grammaire de référence en seuils relatifs ajustés sur TRAIN uniquement, face à une discrétisation uniforme à budget comparable et une version sans discrétisation.
