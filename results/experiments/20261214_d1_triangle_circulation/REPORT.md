# J+1 : le trajet du triangle sur 24 heures ne bat pas TWIN

| TRAIN → lot | Cas | TWIN | Aire orientée | Ordre interne inversé | Aire absolue |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 365 | 56,551 % | 53,883 % | 54,826 % | 56,242 % |
| 2017–19 → 2021 | 361 | 55,997 % | 55,405 % | 55,709 % | 55,124 % |
| 2020 → 2021 | 361 | 55,997 % | 55,997 % | 54,327 % | 55,732 % |

Avec TRAIN long, l’aire orientée répare 10 erreurs mais en ajoute 19 en 2020, et répare 10 erreurs pour 12 dégâts en 2021. Avec TRAIN court elle modifie légèrement les probabilités (Brier 0,250111 contre 0,250133) sans changer **aucune des 361 directions**. Toutes les bornes basses par blocs mensuels sont ≤ 0 point face à TWIN. L’ordre ne bat ni la référence ni l’ordre inversé sur les deux lots avec TRAIN long. N’en déduire qu’un résultat négatif sur cette représentation unidimensionnelle, pas sur tout token géométrique.

Rejeu `python check.py <Kraken ETH/USD> <Kraken XBT/USD> <Kraken ETH/XBT> <sorties gelées TWIN>` (SHA inclus). Les 24 heures sont closes à l’origine du jour UTC et le diagnostic compare les mêmes jours ; pas de réserve ni preuve de gain.