# VALID · Deux calendriers macro, une correction commune

Sur 731 jours J+1, les fenêtres GLI et adjudication à sept ans se recouvrent sur **13 jours**. En gardant la même famille de désaccords TWIN hausse/expert baisse, chaque calendrier couvre trois corrections potentielles, avec une commune. Leur réunion ne fournit donc que **cinq corrections distinctes**. Elle effectue aussi cinq bascules erronées si on suit l’expert sur tous les désaccords.

| Fenêtres | Réparations / torts | Précision équilibrée | Oracle |
|---|---:|---:|---:|
| GLI | 3 / 2 | 56,516 % | 56,767 % |
| Adjudications 7 ans | 3 / 4 | 56,265 % | 56,767 % |
| Intersection | 1 / 1 | 56,341 % | 56,467 % |
| Union | 5 / 5 | 56,439 % | 57,068 % |
| Union avec adjudications décalées de +7 j | 8 / 6 | 56,764 % | 57,518 % |

TWIN sur ce support est à **56,317 %**. Exclure la dernière adjudication pour rendre les deux décalages comparables n’altère pas les décisions observées. Ce pilote compare la fenêtre, pas le contenu des publications ; aucune preuve d’un effet directionnel répété ni justification d’additionner les corrections par source sans appariement. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), mêmes artefacts gelés que les expériences liées. Réserve fermée.
