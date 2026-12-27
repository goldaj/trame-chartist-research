# H+1 · Information au-delà du dernier signe, sans effet directionnel

8 rejeux à parité exacte du lot H+1 effort/résultat (agrégats et support), 8696 TRAIN / 2800 TEST, deux blocs de 1400 heures, 16 SHA, aucune réserve. Sept diagnostics de raffinement, 1400 permutations fines et 1400 rotations conditionnelles. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json). Vérifications d'occupation et borne Δ BA* ≤ sqrt(I*/2) réussies.

| Raffinement | I empirique nats | p95 permutation | p95 rotation | BA oracle fine | Δ NLL équilibrée | borne gain NLL |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.000738 | 0.000974 | 0.001055 | 55.905 % | 0.000459 | -0.001019 |
| V | 0.001764 | 0.001650 | 0.001470 | 55.905 % | -0.000034 | -0.000801 |
| R | 0.002599 | 0.001107 | 0.001031 | 55.905 % | 0.002162 | 0.000872 |
| S | 0.001782 | 0.000926 | 0.001164 | 55.905 % | 0.001413 | -0.000175 |
| AV | 0.003584 | 0.003301 | 0.003138 | 56.254 % | 0.000910 | -0.000990 |
| S-LAG | 0.000685 | 0.001034 | 0.001188 | 55.905 % | 0.000399 | -0.000056 |
| S-V | 0.003988 | 0.003422 | 0.003435 | 56.585 % | 0.001492 | -0.000445 |

**Résultat important : les variables peuvent réellement améliorer l'information probabiliste sans modifier la direction.** R (ratio amplitude/effort) : I 0,002599 nat, p95 permutation 0,001107, rotation 0,001031 ; NLL équilibrée baisse de 0,002162 nat avec borne gain +0,000872. Malgré cela, le meilleur classificateur empirique par ces cellules ne change pas la BA oracle de LAST (55,905 %), exactement zéro gain ; la règle apprise ne change aucune direction non plus. Sur le même support cinq raffinements dépassent les deux placebos descriptifs, mais seuls AV et S-V apportent une hausse oracle BA (+0,349 et +0,680 pp). Aucun n'améliore la BA effectivement prédite et tous les huit vecteurs sont identiques. S-V oracle 56,585 %, très loin de 60 % même à posteriori. R n'est pas à promouvoir sur la cible direction.

Les rotations conservent l'occupation par bloc et par signe, ainsi que l'ordre cyclique dans chaque sous-séquence, pas les durées calendaires exactes. Pas de test multiple corrigé, pas de généralisation à population ni d'épreuve indépendante. Le contraste avec J+1 (aucune I au-dessus du placebo sur 2020/21) est informatif : à H+1 la calibration contient un signal sur l'intensité de l'association qui ne suffit pas à traverser la frontière de décision. Les analyses de NLL et de direction doivent rester séparées. Aucun nouveau fit comptabilisé, pas de retune.
