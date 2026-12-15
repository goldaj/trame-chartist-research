# J+1 — Apprendre après la clôture réduit la perte contre le modèle figé, sans battre TWIN

Initialisation sur **10 éditions 2020, 30 jours actifs** ; évaluation sur **12 éditions 2021, 36 jours actifs**, 365 cibles pour le score directionnel. Dans les bras en ligne, chaque prévision est enregistrée avant apprentissage. **35 résultats clos** sont réutilisés pour des prévisions ultérieures ; le dernier n’a pas de prévision suivante dans le lot.

| Variante | Brier sur les 36 jours (plus bas = mieux) | Précision équilibrée annuelle |
|---|---:|---:|
| TWIN | **0,24851** | **55,698 %** |
| Calendrier figé / en ligne | 0,27404 / **0,26254** | 53,931 / 54,212 % |
| Contenu frais figé / en ligne | 0,26984 / **0,26259** | 54,226 / 54,226 % |
| Contenu retardé figé / en ligne | 0,27558 / **0,26734** | 53,931 / 54,226 % |

Le contenu frais appris au fil des jours réduit le Brier de **2,69 %** par rapport au même contenu figé, mais l’intervalle de gain absolu par édition inclut zéro (−0,00654 à +0,02583). Il ne bat ni le calendrier en ligne sur cette perte ni TWIN, et il répare **7** décisions au prix de **12** nouvelles erreurs. La boucle séquentielle réduit le retard de cette petite tête ; elle ne suffit pas à lui donner un signal autonome. Le faible nombre de publications ne permet pas de généraliser aux autres stratégies.

Précontrôle UTC et test synthétique de mutation future réussis. Les deux variables de contenu sont des variations par rapport à l’édition précédente, pas un écart à des attentes du marché. Aucun accès à la réserve. Rejeu sous verrou D1, un fil : `python check.py parent.py index_2021.json cache_xml index_2020.json` avec le [parseur source H1 épinglé](../20261215_h1_treasury_demand_content_first/check.py), les [index 2020](../20261215_world_treasury_ten_year_2020_catalog/metrics.json) et [2021](../20261215_world_treasury_ten_year_2021_index/metrics.json). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
