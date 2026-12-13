# H+1 · Les trois correcteurs se trompent ensemble

Sur 8 760 heures cibles de 2021, CUT donne **53,807 %** en précision équilibrée. Les trois seuils de vote étaient fixés avant rejeu, à partir de sorties TRAIN 2020 inchangées.

| Conditions pour retourner CUT | Réparations | Nouvelles erreurs | Précision équilibrée | IC descriptif de l’écart à CUT (points) | Plafond sans aucune nouvelle erreur |
|---|---:|---:|---:|---:|---:|
| Au moins un vote | 168 | 202 | 53,412 % | [−0,699 ; −0,059] | 55,722 % |
| Au moins deux (test primaire) | 122 | 144 | 53,546 % | [−0,527 ; +0,025] | 55,196 % |
| Trois (unanimité) | 77 | 91 | 53,642 % | [−0,367 ; +0,041] | 54,684 % |

L’unanimité réduit le nombre de bascules de 370 à 168, mais **pas leur fiabilité** : 45,8 % de réparations après unanimité, contre 45,4 % pour l’union. Le score remonte vers CUT surtout parce qu'on s'en écarte moins ; ce n’est pas une preuve que le consensus reconnaît mieux les erreurs. Aucun quorum promu. Ne pas réoptimiser les seuils sur ce lot. Les intervalles utilisent les mois de l’origine : 12 mois ordinaires et une heure d’origine le 31/12/2020, car le gel de la cohorte date la cible et non l’origine. Ces heures ne forment pas une confirmation indépendante.

Commande CPU : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python quorum.py <replay.py du pilote H1 figé> <dossier M1> <archive CUT>`. SHA du rejeu et contrôle des six comptes individuels dans le code. Seulement des agrégats, réserve fermée. [Protocole](PROTOCOL.md) · [Code](quorum.py) · [Métriques](metrics.json).
