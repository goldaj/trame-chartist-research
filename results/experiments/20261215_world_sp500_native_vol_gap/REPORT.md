# WORLD · L'écart de volatilité ne stabilise pas la prévision du S&P 500

| Bras | 2020 (253 séances) | 2021 (251 séances) |
|---|---:|---:|
| Prix seuls | 44,39 % | 56,08 % |
| VIX et réalisé, niveaux séparés | 44,72 % | 49,69 % |
| Écart VIX/réalisé et interaction | 45,68 % | 53,76 % |
| Écart avec VIX retardé de cinq observations | 44,94 % | 52,34 % |

L'écart bat son retard les deux ans, mais l'effet vs prix seuls change de signe (+1,29 puis −2,32 points) et reste non établi (IC95 % −6,16 à +9,29 / −7,17 à +1,94). Les niveaux séparés aggravent de 6,39 points en 2021. Comparatif sur les 504 mêmes séances pour chaque bras de cet essai, 732 séquences TRAIN après chauffe réalisée de 20 retours. VIX3M est utilisé uniquement pour reproduire le calendrier commun de l'essai de pente, pas comme variable d'entrée. Le code reprend l'étiquette historique `slope_with_context` pour l'écart, sans pente de maturité dans ce bras.

[Protocole](PROTOCOL.md) fixé à `f331535812095694e5ecf6a506f63402e83f88f5`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py SP500_CSV VIX_CSV VIX3M_CSV`. Garde par date et mutation passée, pas de réceptions observées, aucune réserve ouverte.