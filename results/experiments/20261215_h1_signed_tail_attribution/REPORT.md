# H+1 : noyau et queue s’opposent souvent, sans avantage

Le [protocole](PROTOCOL.md) sépare les six plus grands rendements horaires absolus des dix-sept autres sur une fenêtre de 24 clôtures. Noyau et queue pointent dans des directions opposées sur 4 642/8 759 origines en 2020 et 4 803/8 759 en 2021 (52,998 % et 54,835 %). Aucun ex æquo au seuil dans les fenêtres de test. La fixture préserve le net et les amplitudes mais inverse l’attribution ; le contrôle de troncature du pilote vérifie l’accès causal.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Commun | 56,805 % | 53,555 % |
| Attribution signée | 56,599 % | 53,432 % |
| Attribution absolue | 56,713 % | 53,544 % |
| Concentration sans signe | 56,757 % | 53,566 % |

Contre CUT, le signé répare/dégrade 120/139 et 112/145 décisions, soit −0,227 puis −0,381 point de BA. Intervalles appariés par semaine : [−0,587 ; +0,138] puis [−0,718 ; −0,048] point. Ni signé ni concentration ne passe le critère préspécifié. La somme des deux signatures signées est algébriquement la dérive nette normalisée : un éventuel signal mériterait un contrôle direct par cette seule dérive, mais ces résultats ne justifient pas un ajustement supplémentaire. Fenêtres historiques de recherche seulement, réserve intacte.

Rejeu : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>` ; [métriques](metrics.json).