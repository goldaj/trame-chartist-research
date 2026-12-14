# WORLD · Les jeudis fériés décalent d’un jour les blocs WTI/Brent

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json)

Lecture de la date imprimée dans les éditions EIA [30 juin](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_06_30/wpsr_2021_06_30.php), [8 juillet](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_07_08/wpsr_2021_07_08.php), [1er septembre](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_09_01/wpsr_2021_09_01.php) et [9 septembre](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_09_09/wpsr_2021_09_09.php), et de leur table 11. Les deux colonnes de moyennes hebdomadaires ne sont pas assimilées à des prix du vendredi.

| Édition de jeudi | Mercredi fictif | Nouveaux WTI/Brent | Retard du lot WTI par rapport aux observations | Dates présentes chez les deux |
|---|---|---:|---|---:|
| 8 juillet | 7 juillet | 5 / 5 | 6 à 10 jours | 10 |
| 9 septembre | 8 septembre | 5 / 4 | 6 à 10 jours | 9 |

Les cinq valeurs recouvertes par édition précédente, par actif, sont identiques. Une jointure réglée sur « mercredi fixe » rendrait ces deux éditions disponibles un jour trop tôt : avec un repli au prochain minuit UTC, **24 origines H+1 et une J+1** par édition sur une grille continue. Le tableau de septembre montre aussi qu’une édition commune n’implique pas dix dates communes. Ne pas injecter la valeur manquante de Brent ni compter cinq annonces quotidiennes indépendantes parce que le lot comporte cinq dates.

Ces quatre éditions prouvent la date de version de ce canal, pas l’heure de capture ni le moment où le marché diffusait chaque prix. Aucun backtest, prix unitaire ou accès à la réserve.
