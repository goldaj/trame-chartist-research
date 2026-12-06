# H1-81 · QUORUM

**55,479 % de précision équilibrée contre 55,714 % pour CUT**. Repérer le même mouvement sur trois trajets de minutes disjoints n'améliore pas la prédiction de la prochaine clôture H1. Même cohorte de 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. Réserve 2022–26 intacte.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| QUORUM, six champs | 55,479 % | 0,245678 |
| Positions permutées par triplet | 55,579 % | 0,245647 |
| Moyenne seule | 55,644 % | 0,245643 |
| Frugal, médiane + quorum | 55,592 % | 0,245665 |

QUORUM – CUT : −0,235 point, IC mensuel apparié 95 % −0,370 à −0,096 point. QUORUM – moyenne : −0,165 point (−0,281 à −0,052). QUORUM – positions : −0,100 point (−0,238 à +0,038). Aucun des trois témoins n'est battu sur aucune des cinq années. Ici, une seule moyenne est moins mauvaise que six champs mais ne bat pas CUT.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_81_QUORUM.md) : `263bfbaf416dcff306be673b92f868717ec2ff14`. Tests synthétiques : amplitude plate et contre-mouvement connus, partition disjointe, retards d'arrivée fixes, échelle et futur invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.quorum --manifest input-manifest.json --out exotic81`. Aucun prix ou cas unitaire publié.

**Suite** : passer de la robustesse au régime. Évaluer si le même signe de récupération a une valeur différente après une séquence de transitions horaires antérieures (comparaison avec un régime additif et leur ordre inversé, sans nouvelle information ni date réservée).
