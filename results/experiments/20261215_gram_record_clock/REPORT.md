# Deux slots pour encoder un premier passage

Les classes incompatibles contiennent des chemins dont la première sortie diffère en date ou signe. Sur 3 125 chemins :

| Mot | Chemins ambigus à ±2 | Chemins ambigus à ±3 |
|---|---:|---:|
| OHLC seul | 2 810 | 1 852 |
| + dates extrêmes | 1 646 | 932 |
| + plages des moitiés | 2 226 | 914 |
| + dates d'approche | 2 546 | 1 670 |

Pour le signe seul à ±2, dates d'approche 4 chemins ambigus contre 136 pour OHLC et zéro pour dates extrêmes. Le choix du codage dépend de la question (ordre et délai ou direction seule) et de la barrière ; plus de classes ne veut pas dire plus d'information pertinente. Seulement synthétique.
