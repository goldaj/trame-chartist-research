# Essence américaine : le changement d’échantillon EIA change même le signe d’une semaine

Pour le témoin énergie du [nowcast Cleveland](../20261213_world_cleveland_cpi_pce_bridge/REPORT.md), la [méthode EIA](https://www.eia.gov/petroleum/gasdiesel/gas_proc-methods.php) signale une rupture le **14 mai 2018**. Le [classeur officiel de comparaison](https://www.eia.gov/petroleum/gasdiesel/sample_comparisons.xlsx) contient deux observations parallèles de l'essence sans plomb ordinaire nationale :

| Observation du lundi | Ancien échantillon | Nouvel échantillon |
|---|---:|---:|
| 30 avril 2018 | 2,846 $/gal | 2,797 $/gal |
| 7 mai 2018 | 2,845 $/gal | 2,801 $/gal |

À méthode constante, le mouvement hebdomadaire passe de **−0,035 %** dans l'ancien échantillon à **+0,143 %** dans le nouveau. Au raccord du 14 mai (2,873 d'après [la série EIA](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?f=W&n=PET&s=EMM_EPMR_PTE_NUS_DPG)), la série affichée donne **+0,984 %** ; comparer avec le 7 mai mesuré selon la nouvelle méthode donnerait **+2,571 %**. Cet écart n'est pas une nouvelle variation économique et les observations parallèles n'ont pas d'heure de première mise à disposition établie. Ne pas les injecter rétroactivement ; marquer la rupture, laisser le premier delta entre méthodes manquant en principal.

## Horloge à garder séparée

La [note de changement de publication EIA](https://www.eia.gov/petroleum/gasdiesel/notice.php) confirme l'ancien régime du lundi après-midi, distinct du passage au mardi matin en 2025. Les semaines de lundi férié sont à vérifier en priorité (ex. [5 juillet 2021 dans le calendrier OPM](https://www.opm.gov/policy-data-oversight/pay-leave/federal-holidays/)). Ne pas imputer la valeur dès lundi 00:00 UTC ou appliquer le calendrier moderne rétroactivement. Cette vérification n'établit aucune heure de réception de fichier en 2018/2021.

[Code](check.py) · [Métriques](metrics.json). `python check.py sample_comparisons.xlsx` avec empreinte épinglée. Aucun prix BTC, fit ou score.
