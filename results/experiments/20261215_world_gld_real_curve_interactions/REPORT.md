# WORLD : les interactions taux réels–or ne battent pas un modèle GLD simple

On conserve la clôture native GLD comme cible et les données de taux réels de date strictement antérieure à l'origine. Toutes les branches utilisent 1 005 séances d'apprentissage 2012–15. Le témoin retarde de cinq observations les seules interactions, pas les entrées de base. Le test de troncature confirme qu'aucune donnée de taux de date égale ou future ne rejoint l'origine ; aucune heure historique de réception n'est revendiquée.

| BA | 2016–18 (753) | 2019–20 (504) |
|---|---:|---:|
| GLD seul | 50,782 % | 48,412 % |
| + taux réels linéaires | 50,254 % | 47,942 % |
| + interactions | 50,407 % | 47,822 % |
| + interactions retardées | 50,708 % | 49,264 % |

Face à GLD seul, les interactions réparent/dégradent 47/54 puis 21/25 décisions. Face au modèle linéaire : +0,153 puis −0,120 point ; bornes basses par blocs mensuels −0,562 et −1,165 point. Face au témoin retardé, elles perdent aux deux périodes. Brier se dégrade contre GLD seul ; ces interactions fixes ne justifient pas de sélection ni d'ouverture de la réserve. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-GLD-taux/check.py> <clôtures-GLD-pré2022> <archive-taux-réels>`.