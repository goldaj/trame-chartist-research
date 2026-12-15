# H1 — Le premier test du contenu frais ne bat pas le témoin retardé

Ajustement sur **10 éditions 2020**, après deux éditions servant à initialiser les variations. Évaluation sur **12 éditions 2021**, 144 heures actives et 8 759 origines horaires totales. Aucun des 24 XML n’a manqué et chaque fenêtre a ses douze heures exactes.

| Variante | Brier sur les 144 h (plus bas = mieux) | Précision équilibrée sur l’année | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|---:|
| CUT | 0,23497 | 53,813 % | 0 / 0 |
| Calendrier seul | 0,23577 | 53,826 % | 6 / 5 |
| Ratio de demande seul | 0,23537 | 53,861 % | 7 / 3 |
| Part indirecte seule | 0,23578 | 53,826 % | 6 / 5 |
| Ratio + part, valeurs fraîches | 0,23523 | 53,861 % | 7 / 3 |
| Ratio + part d’une édition plus tôt | **0,23456** | **53,872 %** | 9 / 4 |

La fusion fraîche gagne **0,047 point de direction** contre CUT, mais fait moins bien que CUT en Brier et ne dépasse pas le témoin retardé. Le gain de Brier face au calendrier est très faible et incertain : intervalle 95 % apparié par édition de −0,00049 à +0,00179. L’historique court ne permet pas de trancher sur une attente de marché : ces deux champs sont des **variations mensuelles**, pas des surprises évaluées par rapport à une cotation d’avant adjudication. Aucun réglage après 2020, aucune réserve ouverte et aucun franchissement de 60 %.

Rejeu, un fil et verrou H1, depuis le pack CUT : `python check.py index_2021.json cache_xml index_2020.json` avec cache existant ou dossier vide, les [index 2021](../20261215_world_treasury_ten_year_2021_index/metrics.json) et [2020](../20261215_world_treasury_ten_year_2020_catalog/metrics.json). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
