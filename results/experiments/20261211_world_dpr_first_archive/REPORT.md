# WORLD — Forages : les éditions DPR d’origine sont accessibles

Deux relectures identiques. Les pages originales du [12 décembre 2016](https://www.eia.gov/petroleum/drilling/archive/2016/12/) et du [17 janvier 2017](https://www.eia.gov/petroleum/drilling/archive/2017/01/) indiquent chacune un PDF daté et mentionnent le bassin permien. Le rendez-vous du 17 janvier annoncé en décembre correspond à la date effective de l’édition suivante ; c’est un mardi, pas un lundi. La page de novembre n’a fourni aucune réponse HTTP à cette tentative, ce qui ne démontre ni absence du rapport ni erreur de l’archive.

Les PDF liés restent à qualifier pour distinguer estimation du mois en cours, variation prévue pour le mois suivant et changements entre éditions. Ni l’heure réelle ni les chiffres de production n’ont été vérifiés à ce stade. Cette source mensuelle constitue une piste séparée du comptage hebdomadaire Baker Hughes et des stocks EIA. Aucun ajustement.

Reproduction : `PYTHONPATH=. python research/trame_parallel/world_dpr_first_archive.py --fetch`, puis sans option. Sources et empreintes dans les métriques.
