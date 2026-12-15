# BTC H+1 : sélectionner les heures où le préfixe s’exprime

Rejeu depuis les fichiers publiés ; le wrapper vérifie les empreintes des scripts d’entrée et reproduit le score du correcteur d’origine à 10⁻¹² près avant les nouveaux masques. Aucun réajustement du modèle ni du seuil CUT.

| Filtre | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Correcteur partout | 56,565 % | 53,403 % |
| Dernier slot certifié | 56,796 % | 53,644 % |
| Au moins deux slots certifiés | 56,785 % | 53,712 % |
| Dernier slot certifié et petite marge CUT | 56,796 % | 53,667 % |

Le meilleur filtre de 2021 s’active sur 2 524 heures mais n’en modifie que 97, dont 44 corrections pour 53 dégâts. Écart contre CUT −0,101 point, IC95 [−0,430 ; +0,285]. L’activation améliore surtout le retour à CUT ; elle ne bat pas CUT, et le classement face aux rotations change selon le masque et l’année. Aucun accès à la réserve.
