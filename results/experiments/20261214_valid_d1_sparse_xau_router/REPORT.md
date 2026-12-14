# J+1 · L’or distingue mieux certains désaccords, sans améliorer les décisions BTC

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 96 désaccords appariés en TRAIN 2018–19. XAU/USD bid à 16 h NY, cotation vieille d’au moins 1 h et au plus 18 h, masque identique entre bras avec et sans or. Score principal sur **tous** les jours avec repli TWIN.

| Bras sur grille entière | 2020, 366 j (38 désaccords frais) | 2021, 365 j (21) |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Routeur sans or | **57,711 %** | 54,226 % |
| Or signé seul ou amplitude seule (ajout au routeur) | 57,474 % | 54,226 % |
| Or signé + amplitude | **57,711 %** | 54,226 % |
| Témoin or J−7 | **57,711 %** | 54,226 % |
| Oracle rétrospectif des désaccords frais | 62,227 % | 57,596 % |

L’aire sous ROC sur les seuls jours en désaccord passe de 0,560 à 0,639/0,641 en 2020 et de 0,480 à 0,633 pour l’amplitude ou la combinaison en 2021 ; le placebo J−7 atteint déjà 0,650 en 2020. Aucune preuve de classement transportable, et le seuil fixé ne convertit pas cette différence en hausse de précision : 14 réparations/7 dommages en 2020 puis 5/10 pour le composé, mêmes agrégats que le témoin sans or. Les bornes basses face à TWIN sont −1,423 et −2,900 points ; le placebo de bascules à budget apparié rejoint ou dépasse le résultat. 2021 : ce menu et ce masque ne peuvent pas atteindre 60 %, même avec les réponses. Ne pas retoucher le seuil sur ces 21 cas.

Rejeu : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py TWIN_NPZ OIL_NPZ CROSS_NPZ CROSS_RARE_NPZ DOSSIER_XAU_ZIP`. Empreintes exigées, pas de prix, de cas individuel, de réserve ni d’ordre.
