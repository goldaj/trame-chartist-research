# H1-82 · CADENCE

**55,606 % de précision équilibrée contre 55,714 % pour CUT**. Faire interagir la récupération QUORUM avec l’ordre des transitions horaires antérieures ne dépasse ni CUT ni son témoin inversé. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Additif (récupération et régime) | 55,606 % | 0,245687 |
| CADENCE, trois interactions | 55,606 % | 0,245690 |
| Témoin de l’ordre inversé | 55,621 % | 0,245691 |
| Frugal, un seul produit | 55,599 % | 0,245689 |

CADENCE – CUT : −0,108 point, IC mensuel apparié 95 % −0,227 à +0,002 point, 1/5 années gagnantes. CADENCE – additif : +0,0005 point (−0,027 à +0,026; 3/5). CADENCE – témoin inversé : −0,014 point (−0,045 à +0,017; 2/5). Le critère d’attribution ne passe pas.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_82_CADENCE.md) : `5183b5353c349570a3fc37c629c3daef8ed886cf`. Tests synthétiques : exclusion du rendement horaire courant du régime, dépendance à l’ordre des blocs, invariance du contrôle interne, changement d’échelle et contrôles hérités de QUORUM. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.cadence --manifest input-manifest.json --out exotic82`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas enrichir encore les mêmes mesures de récupération. Tester une grammaire de rareté conditionnelle : comparer les motifs de retournement du dernier bloc à leur fréquence dans un contexte passé apparié, avec contrôle par fréquence marginale simple et même chronologie.
