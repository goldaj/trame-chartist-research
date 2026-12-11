# VALID · Décaler le proxy Brent d’une observation ne réconcilie pas spot et futures

Dans le [contrôle spot/proxy](../20261211_valid_brent_spot_future/REPORT.md), reprendre seulement les **1 126** dates qui possèdent un rendement conjoint avant, pendant et après, sans trou dans les trois paires. Comparaison rétrospective, sur mêmes paires spot, d’un signe future pris sur la paire précédente, sur la paire courante ou sur la paire suivante.

| Paires utilisées pour le future | Oppositions strictes au spot |
|---|---:|
| Même dates | 211/1 126 (18,74 %) |
| Paire précédente | 497/1 126 (44,14 %) |
| Paire suivante | 524/1 126 (46,54 %) |

Les dates identiques donnent moins d’oppositions chacune des cinq années observées. Un décalage global d’une paire dans un sens ou l’autre n’explique donc pas la divergence. Cela ne valide pas les heures de clôture ou de disponibilité et ne permet pas de trancher entre cotation, base ou roulement. Le bras « suivant » est uniquement diagnostique et interdit pour une prédiction causale. Deux rejeux, empreintes vérifiées, aucun score. [Code](compare.py) · [Agrégats](metrics.json).
