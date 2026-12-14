# Or comme cible · Premier test natif sur GLD, sans gain robuste de grammaire

[Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json) · [Volet multi-cibles](../../../research/data/ASSET_TARGETS_20261214.md)

[Source du sponsor](https://www.spdrgoldshares.com/usa/gld/) : colonne **Closing Price** du titre GLD, non la VL ni le fixing. Le filtre retient **4 309 séances avec cours de clôture** du 18 nov. 2004 au 31 déc. 2021, et exclut 154 lignes explicitement marquées US Holiday sans imputation. 4 298 origines globalement admissibles après construction des retours et garde de calendrier ; 756 origines dans le lot commun 2019–21. Cible : hausse entre deux clôtures de cotation successives, pas le prochain jour civil. Le prix d'or physique n'est pas la cible de cet essai.

| Historique d’ajustement | Test | Référence rendements | Retour strict par saut | Retour générique | Référence constante équilibrée |
|---|---|---:|---:|---:|---:|
| 2005–14 (2 515) | 2015–18 (1 005) | 51,810 % | 51,101 % | 49,537 % | 50,000 % |
| 2005–14 (2 515) | 2019–21 (756) | 51,470 % | **51,522 %** | 51,643 % | 50,000 % |
| 2015–18 (1 005) | 2019–21 (756) | 47,131 % | **46,768 %** | 46,573 % | 50,000 % |

Sur le même lot 2019–21, l’historique long donne un meilleur point que le récent pour ce modèle, mais longueur et période d’apprentissage changent ensemble. Le retour par saut ferme 274 fois en fit long, change 39 décisions (19 corrections, 20 dégradations) et ne gagne que **0,052 point** de précision équilibrée, borne basse −1,184 point ; Brier légèrement dégradé. Le témoin générique reste lui aussi sous preuve. La persistance n'atteint que 49,034 % sur 2019–21. Aucun 60 % établi ; pas de conclusion universelle sur l’or ou le BTC. Suite : mêmes dates entre marchés, puis ajouter un test à quantité d'entraînement égale pour séparer régime et durée.

Rejeu offline : `python check.py ARCHIVE_OFFICIELLE_GLD.xlsx` (empreinte dans le code). L’archive interdit la redistribution de ses données ; seuls méthode et agrégats sont publiés. Aucun prix 2022–26 utilisé pour entraîner, sélectionner ou valider.