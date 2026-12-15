# H+1 : l’arrivée et la sortie des clôtures se compensent souvent

Les deux chemins de mise à jour des quantiles donnent des contributions dont la somme est la dérive nette, vérifiée numériquement. Sur 5 692 puis 5 868 des 8 759 origines, au moins un quantile ne bouge pas alors que ses contributions sont non nulles. La fixture et le contrôle de troncature passent. Le **contraste** entrée moins sortie est exactement quantile de l'union 25 points moins quantile du noyau 23 points : ce champ seul est symétrique aux deux extrémités, pas une preuve d'ordre. Seul le net distingue l'orientation d'un échange des extrémités.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Base commune | 56,761 % | 53,512 % |
| Dérive nette | 56,657 % | 53,628 % |
| Net + contraste signé | 56,703 % | 53,662 % |
| Net + contraste absolu | 56,612 % | 53,582 % |

Face à la dérive nette, le contraste signé donne +0,046/+0,034 point avec intervalles [−0,089 ; +0,168] et [−0,104 ; +0,180]. Derrière CUT dans les deux plis (106/117 puis 111/124 réparations/dégradations). La compensation est un résultat descriptif, pas un signal validé. Réserve fermée. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`.