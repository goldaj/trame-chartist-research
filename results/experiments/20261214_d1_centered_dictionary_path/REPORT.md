# J+1 : enlever la dérive du code restaure des coupes, pas nécessairement leur utilité

355 jours WARM et 356/364 jours MONITOR couverts, repli sur TWIN ailleurs. Recentrage en ligne sur le seul passé en 2020 puis constante -1.04290 en 2021. Nombre de coupes sur les fenêtres admissibles, WARM puis MONITOR : chemin brut 1/0, dynamique centré 16/22, fixe centré 355/356. Les scores centrés ne représentent plus des longueurs binaires.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| TWIN | 55.838 % | 0 / 0 | 0.24999 | 0.00 |
| rolling | 52.199 % | 40 / 53 | 0.25155 | -8.11 |
| dynamic | 48.837 % | 42 / 68 | 0.25454 | -12.12 |
| fixed24 | 49.918 % | 47 / 67 | 0.25496 | -11.06 |
| raw_dynamic | 51.392 % | 41 / 57 | 0.25144 | -9.32 |

Aucun témoin à cadence exacte ici : côté contrôle, le reset fixe partage le chemin centré mais remet le segment à zéro toutes les 24 heures. Les colonnes constantes en WARM ne sont pas divisées par zéro. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
