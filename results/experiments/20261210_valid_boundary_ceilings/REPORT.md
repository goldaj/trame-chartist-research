# VALID · Écarter les frontières dont la couverture limite le score
On corrige **toutes** les erreurs du repère sur les seules origines de fermeture, et aucune ailleurs. Ce plafond est rétrospectif ; il ne s'agit pas d'une performance obtenue par un modèle.

| Règle | Fermetures | Plafond sur MONITOR | Part du gain maximal exigée pour 60 % |
|---|---:|---:|---:|
| TWOPARSE J+1, deux lectures | 2 | 54,571 % | Impossible |
| TWOPARSE J+1, une lecture | 630 | 70,395 % | 34,5 % |
| RANKVETO H+1, garde stricte | 4 952 | 60,754 % | 85,0 % |
| RANKVETO H+1, sans garde | 12 288 | 68,201 % | 34,3 % |

La double fermeture à J+1 est écartée pour une tête qui ne change les décisions qu'à sa fermeture. La garde RANKVETO ne laisse qu'une faible marge théorique : le gain mesuré de +0,002 point est très loin du nécessaire. Pour ces mécanismes, préférer tester l'information disponible en préfixe ouvert et séparer couverture et qualité du décodage, plutôt que raffiner une tête sur des émissions rares.

Audit exact, sans ajustement, ni données après 2021. Rejouer deux fois avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_boundary_ceilings.py`.
