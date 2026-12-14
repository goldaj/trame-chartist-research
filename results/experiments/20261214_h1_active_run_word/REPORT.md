# H+1 : enchaîner les heures les plus actives n’améliore pas CUT de façon stable

| TRAIN → lot | Cas | CUT | Séries dans l’ordre réel | Séries après entrelacement | Somme des signes |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 56,873 % | 56,808 % | 56,826 % |
| 2017–19 → 2021 | 8 759 | 53,813 % | 53,504 % | 53,859 % | 53,528 % |
| 2020 → 2021 | 8 759 | 53,813 % | 53,608 % | 53,879 % | 53,528 % |

Le mot ordonné apporte 26 réparations pour 21 dégâts en 2020 (borne basse à peine négative, −0,0008 pt), puis 19/46 en 2021 avec le même TRAIN. L'entrelacement préserve exactement les symboles, mais casse la notion de contiguïté réelle ; il fait mieux que l'ordre réel en 2021, sans borne basse positive non plus. Le résultat ne retient ni cette histoire de persistance ni son témoin comme gain. Les 12/39 heures sans fenêtre Kraken complète restent à CUT. Rejouer `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`, empreintes dans le code, bootstrap mensuel 4 096 fois seed 42. Aucune réserve.