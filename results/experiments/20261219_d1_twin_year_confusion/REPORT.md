# À J+1, 2021 est moins bon sur les hausses, pas sur les non-hausses
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), TWIN gelé et mêmes 731 dates que le contrôle des seuils.

| Année | Hausses réelles | Hausses prédites | Rappel hausse | Rappel non-hausse | Exactitude équilibrée |
|---|---:|---:|---:|---:|---:|
| 2020 | 57,65 % | 52,19 % | 57,82 % | 55,48 % | 56,65 % |
| 2021 | 51,23 % | 46,85 % | 52,41 % | 58,99 % | 55,70 % |

Baisse ponctuelle **−0,95 point** : −2,71 provenant du rappel des hausses, compensés en partie par +1,75 du rappel des non-hausses. Intervalle descriptif de différence **−6,71 à +4,88** avec blocs hebdomadaires : aucune dérive globale établie sur ces deux années. [CUT H+1](../20261219_h1_cut_year_confusion/REPORT.md) a au contraire surtout perdu sur les non-hausses. **Ne pas appliquer un filtre anti-fausses hausses identique aux deux horizons.** Ne rien conclure de causal ni promouvoir un modèle ; aucune réserve.
Double rejeu identique : `980e6bd7eb103180ac9d320823c6693d73734010040ecf841f580f1ddfa00136` depuis la banque gelée, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py TWIN.npz`.