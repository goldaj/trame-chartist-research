# XAU/USD H+1 — Tripler le TRAIN ne fait pas mieux sur le même petit lot

Sur exactement les mêmes 96 heures de test (12 jours en S2 2021) :

| Train | Taille | Rendements seuls | Grammaire | Témoin permuté |
|---|---:|---:|---:|---:|
| S1 2021 | 96 h | 55,54 % | 57,86 % | 59,64 % |
| S2 2020 | 96 h | 50,36 % | 51,25 % | 55,54 % |
| 2020 complet + S1 2021 | 288 h | 52,86 % | 54,46 % | 58,21 % |

Le triplement des heures d'entraînement ne relève pas la grammaire sur ce lot : −3,39 points par rapport à la fenêtre courte, mais l'IC95 par jour est large [−14,72 ; +7,85] points. La grammaire réelle reste sous la permutation avec les trois fenêtres. Ce résultat n'écarte pas un effet utile de davantage d'historique, puisque les périodes changent et le test compte seulement 12 séances. Éviter de refaire la sélection sur S2 2021 ; le prochain test devra geler un autre lot pré-2022 non utilisé dans cette branche. Aucune exclusion de cibles selon leur mouvement. Cotations bid XAU/USD, distinctes de GLD et PAXG, pas de signal BTC.

Rejeu `node check.js ranges.json`; convention du pilote original, livrer 48 dates sources (2020–21), 720 lignes par date, à partir de la minute 06:00 UTC, premier et troisième mardis. Empreintes dans metrics.json, aucune ligne de cours publiée.