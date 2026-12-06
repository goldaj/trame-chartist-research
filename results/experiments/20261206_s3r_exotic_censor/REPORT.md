# H1-115 · CENSOR : mesurer la dépendance de CUT aux dernières minutes
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/d4fb8ce78c840226a05c0600fa656ccce10a4f39/research/s3r_exotic/PROTOCOL_115_CENSOR.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/censor.py). 43 800 origines de 2017–21 ; mêmes labels et dates que CUT. La coupe change uniquement les entrées, jamais la mesure de direction clôture H1 réelle → suivante.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| min1 | 54,9405 % | 0.2466812 |
| min15 | 53,7281 % | 0.2484243 |
| min5 | 54,3397 % | 0.2476641 |
| only_h1 | 55,3474 % | 0.2458717 |
| only_shape | 55,0426 % | 0.2467226 |
| whole | 55,5427 % | 0.2455992 |

**55,7143 % au complet contre 54,3397 % à cinq minutes de la clôture** (différence appariée, IC mensuel 95 % 0.845 à 1.856 point). Pour une et quinze minutes, 54,9405 % et 53,7281 %. À cinq minutes, masquer seulement la forme M1 donne 55,0426 % et masquer uniquement le terminal du retour H1 donne 55,3474 %. Les deux ablations gardent délibérément l'autre famille de données complète ; ce ne sont pas des prévisions précoces. Les trois comparaisons de censure passent le seuil annoncé sur cet historique. Le signal est sensible à la disponibilité de fin d'heure; cela ne distingue pas microstructure, bruit terminal ou information répétable à l'avenir.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Contrôles d'invariance aux minutes masquées, trous visibles et identité bit à bit du CUT plein. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Rejouer CUT-54 d'abord, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.censor --manifest input-manifest.json --out exotic115`. Aucune réserve ni valeur par cas publiée.
