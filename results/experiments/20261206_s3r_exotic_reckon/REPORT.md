# H1-90 · RECKON

**Aucun progrès confirmé contre CUT dans la deuxième série H1.** Les cycles 61–89 contiennent 28 archives de prévision, en excluant GLASS (audit sans nouvelle prévision). Avec l’ancre CUT, l’audit retrouve 250 vecteurs, 132 distributions distinctes et 131 suites de directions distinctes sur les mêmes 43 800 origines 2017–21. Aucune archive éligible rejetée et aucune cible réservée lue.

| Repère | Précision équilibrée |
|---|---:|
| CUT (54) | 55,714 % |
| Maximum brut : témoin ordre inversé de RETURN (72) | 55,751 % |
| Meilleures estimations proches : TERRACE témoins, FACET retardé | 55,725 à 55,737 % |

L'écart maximal brut est **+0,036 point**, pour un témoin. Après correction simultanée, les marges appariées à couvrir pour conclure à un gain sont **0,683 point** par blocs mensuels et **0,970 point** par trimestres, avec en plus au moins quatre années favorables. Aucune variante ne les franchit. Les limites hautes descriptives pour les variantes déjà essayées sont **56,591 %** par mois et **56,878 %** par trimestre; elles ne plafonnent ni les futures grammaires ni le résultat sur un jeu indépendant. Le plus bas Brier descriptif est 0,245450, pour un autre témoin (TERRACE symétrisé).

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_90_RECKON.md) : `35b31504f1db2e53f5cfa3c74b023fd6cbad7c2b`. Tests synthétiques : distinction entre vecteurs et suites d'appels identiques, bootstrap de blocs à scores déterministes; les dates, seuils et labels sont appariés par identité exacte et les empreintes des archives sont vérifiées. Deux exécutions CPU monothread : mêmes agrégats JSON. [Agrégats, alias et empreintes](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.reckon --root . --out exotic90`. Aucun prix ou cas unitaire publié.

**Suite** : passer des variantes empilées sur CUT à une qualification synthétique d'une famille distincte. Séparer des chemins à même net, même variation et mêmes points terminaux, mais dont la géométrie des grandes boucles est imbriquée ou juxtaposée; tester explicitement l’échec sur un monde nul avant un nouveau rejeu H1.
