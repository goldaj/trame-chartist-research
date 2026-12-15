# VALID H1 — L’oracle reste haut à proportion de hausses inchangée, mais exige une sélection presque parfaite à 5 %

17 520 heures en 2020–21, mêmes sept experts et CUT à 55,31 % en précision équilibrée. Uniquement des bascules proposées par au moins un expert du menu, et le sélecteur **voit la réponse vraie** pour maximiser le score. La contrainte conserve le nombre de hausses, pas les prévisions prises une par une.

| Budget maximal de bascules | Oracle libre | Même nombre de hausses sur la période | Même nombre de hausses dans chaque mois |
|---|---:|---:|---:|
| 2 % | 57,35 % | 57,31 % | 57,31 % |
| 5 % | 60,42 % | 60,31 % | 60,31 % |
| 10 % | 65,54 % | 65,31 % | 65,31 % |
| Sans plafond | 80,54 % | 77,98 % | 76,91 % |

À 5 %, l’oracle par mois corrige les 876 cas choisis. Remplacer une correction par une dégradation coûte la somme des deux poids de classe, quelle que soit la direction de bascule. À budget exactement rempli (438 bascules dans chaque sens), le plan ne tolérerait que **27/876 dégradations** pour toucher 60 % sur le lot mixte, soit au moins 849 corrections sur 876. C’est une exigence de diagnostic, pas un taux de réussite mesuré. En 2021 seule, même l’oracle compensé à 5 % plafonne à 58,81 %, contre 61,84 % en 2020 seule. Les plafonds annuels sont calculés séparément sur 8 760 h chacun.

L’avance de l’oracle ne provient donc pas uniquement d’une modification du nombre de hausses. Mais décider quelles heures réparer reste le verrou, et même un oracle peu autorisé à changer de décision ne dispose pas toujours d’assez de budget. Ce témoin mensuel n’impose aucune fréquence de bascule : les heures sont sélectionnables individuellement. Aucun routeur testé ni 60 % validé ; réserve 2022–26 fermée.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Sources épinglées et panel](../20261215_valid_h1_cross_family_oracle/REPORT.md).
