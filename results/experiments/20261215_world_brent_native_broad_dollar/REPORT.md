# WORLD · Le dollar large ne stabilise pas le signal Brent

| Prochaine observation Brent Europe | 2020 (255 dates) | 2021 (249 dates) |
|---|---:|---:|
| Brent seul | 47,04 % | 51,28 % |
| Dollar large ajouté | 46,44 % | 52,38 % |
| Interactions Brent–dollar | 45,74 % | 50,42 % |
| Témoin interactions retardées | 46,30 % | 53,69 % |

Le dollar seul améliore un peu le Brier les deux années, mais pas la BA les deux années; l'interaction est même sous les prix seuls et sous le témoin retardé dans les deux cas. En 2021, l'ajout simple gagne +1,10 point (IC95 % −2,96 à +5,49), insuffisant pour conclure. Même cohorte pour les quatre variantes, 234 origines TRAIN et 731 dates communes dans les sources. Ce n'est pas le rejeu du ruban Brent précédemment publié : ici le TRAIN est restreint à la disponibilité de DTWEXBGS et les bras partagent ce dénominateur.

[Protocole](PROTOCOL.md) fixé à `ab386801ce47ebf57d2e5baacb6803217419ae57`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DCOILBRENTEU_CSV DTWEXBGS_CSV`. Deux sources FRED avec retard de 14 jours, pas de garantie de vintage; fixtures de vieillissement et mutation passées. Aucune réserve ouverte.