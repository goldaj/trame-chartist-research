# J+1 — lorsque nominal et réel se compensent, le 10 ans n'améliore pas TWIN

Sur **479 premières origines de diffusion modélisées** en 2020–21, **35** vérifient |variation nominale 10 ans|≤1 pb et |variation réelle 10 ans|≥3 pb. Comparaison sur le même masque et repli aux mêmes dates.

| Modification du repère | Score local | Score global | Réparations / dommages |
|---|---:|---:|---:|
| TWIN | **57,721 %** | **54,521 %** | — |
| Signe inverse du réel | 57,592 % | 54,495 % | 9 / 9 |
| Signe inverse du nominal | 57,445 % | 54,453 % | 7 / 8 |
| Signe inverse du réel précédent | 57,359 % | 54,436 % | 5 / 6 |

Pour le réel, delta local **−0,129 point**, IC95 mensuel [−1,792 ; +1,607]. Même corriger toutes les erreurs des 35 jours ne donne que **55,334 % global**. Le résultat ne généralise pas à tous les régimes de taux ni à des pressions d'inflation mesurées directement : nominal moins réel n'est qu'une compensation incluant des primes. La publication réelle et les millésimes ne sont pas prouvés par ces XML ; embargo de deux jours civils et retrait des données à partir de la rupture du 6 décembre 2021 fixés à l'avance. Aucun fit ni requalification de la polarité. Précontrôles UTC passés.

Reproduction : `python d1_yield_offset_window.py` depuis la racine des sorties gelées, avec les XML et empreintes fixés. Aucune réserve ni valeur par origine publiée.
