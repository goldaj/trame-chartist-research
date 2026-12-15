# VALID — Une fois le petit menu oracle construit, où perd-on les points ?

Sur 8 760 h de 2021, le [menu compact](../20261215_valid_h1_minimal_menu_transfer/REPORT.md) (CUT + trois experts choisis en 2020) atteint **76,50 % avec les réponses**, contre **53,81 % pour CUT**. Quand le [routeur à âge du désaccord](../20261215_valid_h1_minimal_menu_shared_age/REPORT.md) doit émettre sa prévision avant la réponse :

| Seuil de bascule | Oracle limité aux bascules proposées | Score causal | Perte de couverture vs oracle compact | Dégradations vs oracle limité |
|---|---:|---:|---:|---:|
| Probabilité 0,50 | 53,99 % | 53,67 % | 22,52 points | 0,31 point |
| Seuil de couverture figé sur 2020 | 58,05 % | 53,27 % | 18,45 points | 4,78 points |

Le bras large ne couvre que **374/1 992** des corrections disponibles, et sa proportion brute de bonnes bascules (**47,34 %**, 374/790) est pratiquement celle de tous les désaccords du même menu (**47,38 %**, 1 992/4 204). Ces taux bruts ne sont pas un test de significativité et ne remplacent pas la précision équilibrée. Même en exécutant seulement ses bonnes suggestions, sa porte resterait à **1,95 point de 60 %**.

Le verrou observable est double : atteindre les bonnes heures puis écarter les dégradations parmi elles. Ajouter des experts ou élargir les bascules avec le seul âge ne répond pas à ce diagnostic. À J+1, [l’oracle indépendant de cet audit](../20261215_valid_d1_lz_oracle_increment/REPORT.md) atteint 97,75 % en 2020–21 avec les réponses, mais l’apport marginal des phrases ne dépasse pas les témoins décalés. Les deux horizons restent non confirmés. Ce contrôle ne fait aucun nouveau fit et ne lit aucune réserve.

[Protocole avant audit](PROTOCOL.md) · [Calcul](metrics.json). Entrées et empreintes des agrégats : `inputs.json`.
