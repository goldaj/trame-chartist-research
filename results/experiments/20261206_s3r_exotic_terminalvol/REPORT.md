# H1-118 · TERMINALVOL : l’activité terminale n’établit pas de gain
[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/29ed8a5a11fac4c4b65bc5b4b85091d86df3deed/research/s3r_exotic/PROTOCOL_118_TERMINALVOL.md), [scores complets](metrics.json), [outil](../../../research/s3r_exotic/terminalvol.py). 43 800 origines de 2017–21 ; mêmes plis et entrées CUT. 43800 cas exploitables, tous gardés au score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| constant | 50,0000 % | 0.2498756 |
| cut | 55,7143 % | 0.2456420 |
| hour | 55,0115 % | 0.2469129 |
| shift | 55,6573 % | 0.2456282 |
| small | 55,5825 % | 0.2456734 |
| terminalvol | 55,5744 % | 0.2456682 |
| unsigned | 55,7468 % | 0.2456363 |
| whole | 55,5427 % | 0.2455992 |

**55,5744 % contre 55,7143 %** pour CUT (IC apparié mensuel 95 % -0.263 à -0.018 point). Les activités sans signe atteignent 55,7468 %, les activités avec signe décalé à cinq minutes 55,6573 %. Le bras principal bat CUT 0/5 années. Aucun gain attribuable selon le test commun aux trois comparaisons.

CPU NumPy 2.3.5, empreintes H1/M1 et résultats annuels. Fixtures de marché plat, impulsion isolée, volume et prix rééchelonnés, trou exact et absence d'effet après l'origine. Deux exécutions donnent les mêmes agrégats et sorties privées octet pour octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.terminalvol --manifest input-manifest.json --out exotic118`. Aucune réserve ni valeur par cas publiée.
