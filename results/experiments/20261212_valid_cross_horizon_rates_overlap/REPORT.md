# VALID — Les taux ne changent souvent pas les mêmes décisions à H+1 et J+1

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Six scores exactement reproduits à trois décimales pour chacun des deux pilotes, sans modifier l'ajustement. Point de comparaison : **183 jours avec toutes leurs 24 cibles H1** dans (clôture UTC−24 h ; clôture UTC]. Le 1er juillet est incomplet, et les heures dont la clôture quotidienne correspondrait au 1er janvier 2022 ne sont jamais appariées à une étiquette D1.

| Ajout | Jours avec ≥1 modification H1 | Jours avec modification D1 | Jours communs / union | Dans le commun : effets de même signe / H1 net nul / signes opposés |
|---|---:|---:|---:|---:|
| Nominal | 71 | 18 | 11 / 78 | 5 / 2 / 4 |
| TIPS | 54 | 6 | 2 / 58 | 1 / 0 / 1 |
| Compensation | 53 | 28 | 6 / 75 | 1 / 1 / 4 |
| Proxy SPF | 70 | 19 | 11 / 78 | 7 / 1 / 3 |
| Horloge | 21 | 9 | 1 / 29 | 1 / 0 / 0 |

Pour les TIPS, seulement **2 jours en commun** sur **58** où un des deux horizons change. Même quand une source est identique, la prévision et la cible sont différentes ; le recouvrement n'est pas une estimation d'indépendance et les 24 cibles H1 ne sont pas 24 répétitions indépendantes d'un test J+1. Aucun résultat n'établit un signal complémentaire validé. Le signe de l'effet H1 est celui du solde simple d'erreurs utiles/dégradées dans le jour et n'est pas une BA, ni une prédiction passée au décodeur J+1.

Reproduction : copier le [code H1 épinglé](https://github.com/goldaj/trame-chartist-research/blob/b3fafaa9ed09e147d7ab825c15f7967f91fed3eb/results/experiments/20261212_h1_spf_tips_factor/check.py) en `h1_pilot.py` et le [code D1 épinglé](https://github.com/goldaj/trame-chartist-research/blob/4c2f784f6db44558483034f75027b99597f9048a/results/experiments/20261212_d1_spf_tips_factor/check.py) en `d1_pilot.py`, chacun en remplaçant son dernier lanceur par un retour de `go` de la forme `return t[m], y[m], {key:pv[m]>=pr[m] for key,pv in ps.items()}` à H1, signe strict `>` à D1. Garder `twin_input.py` à côté. Exécuter `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py DOSSIER_XML` depuis la racine des entrées gelées. Aucun résultat par date ni accès réservé.