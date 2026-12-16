# J+1 — Le régime de trente jours n’explique pas le retournement des retours

Deux bits à budget égal, évalués séparément : signe du déplacement des trente derniers jours clos, ou volatilité de cette fenêtre au-dessus de la médiane TRAIN. Témoin : signe du déplacement de la fenêtre finissant sept jours plus tôt. Les réponses entrent dans le même correcteur après clôture, sur 366/365 mêmes origines.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par nombre de retours | **59,726 %** | 50,147 % |
| + signe de dérive 30 jours | 58,739 % | 50,882 % |
| + dérive retardée de sept jours | 58,607 % | 51,122 % |
| + volatilité 30 jours | 58,910 % | 51,565 % |

Le bit récent et son témoin retardé divergent dans 62 puis 61 cas, mais le bit récent ne bat le retard qu’en 2020. La volatilité reprend +1,418 point sur le compteur seul en 2021, avec intervalle [−1,266 ; +4,427], reste sous TWIN et détériore le Brier. L’information causale peut être utilisée ; ces deux découpages du régime ne suffisent pas à sélectionner quand le compteur aide. Le changement de régime reste une hypothèse non expliquée.

UTC et support commun contrôlés ; seuil de volatilité TRAIN uniquement. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
