# WORLD — SIFMA et le Z.1 de la Fed ne sont pas deux confirmations indépendantes

La ligne « Corporates » de deux tableaux SIFMA, vérifiée sur **neuf couples édition/période**, est reproduite à **0,5 Md$ près** par trois lignes de la publication Z.1 correspondante : `FL103163003 + FL793163005 − FL673163005` (sociétés non financières + secteur financier domestique − émetteurs d'ABS). Valeurs en Md$. La précision publiée est 0,1 Md$ dans le Z.1 et 1 Md$ chez SIFMA ; au seuil de 0,5, le sens de l'arrondi à partir des chiffres affichés n'est pas garanti.

| Édition | Période | Z.1 reconstruit | SIFMA |
|---|---|---:|---:|
| juin | 2019 | 9581.2 | 9581 |
| juin | T1 2020 | 9899.6 | 9900 |
| juin | T4 2020 | 10560.1 | 10560 |
| juin | T1 2021 | 10650.7 | 10651 |
| septembre | 2019 | 8865.9 | 8866 |
| septembre | T2 2020 | 9723.5 | 9723 |
| septembre | T4 2020 | 9756.5 | 9756 |
| septembre | T1 2021 | 9838.4 | 9838 |
| septembre | T2 2021 | 9971.7 | 9972 |

**La plus grande composante observable de la révision** est la ligne Z.1 `FL503163005` : elle passe de **733,1 Md$ à zéro au T1 2021** entre juin et septembre, soit environ 90 % de la révision reconstruite (−812,3 Md$). Le secteur financier domestique baisse de 720,4 Md$ au total, les autres postes l'atténuent donc partiellement ; le non-financier recule de 81,8 et la ligne retranchée des ABS augmente de 10,1. Cela montre où se trouve la révision, pas pourquoi la Fed a ramené le poste à zéro ni qu'il s'agit d'un mouvement de marché. L'erratum de juin vise quatre séries annuelles B.103/B.104, pas cette ligne.

Implication TRAME : regrouper SIFMA et ce proxy Fed comme **une même famille d'information**. La correspondance est une inférence à partir des éditions, pas une formule SIFMA officiellement confirmée. Pour un futur pré-test d'horloge, utiliser les tableaux originaux [10 juin](https://www.federalreserve.gov/releases/z1/20210610/html/l213.htm), [23 septembre](https://www.federalreserve.gov/releases/z1/20210923/html/l213.htm), [9 décembre](https://www.federalreserve.gov/releases/z1/20211209/html/l213.htm), dont les [annonces de la Fed](https://www.federalreserve.gov/feeds/Z1.html) et [l'annonce de décembre](https://www.federalreserve.gov/releases/z1/20210923/html/recent_developments.htm) donnent le programme de publication à midi heure locale (16:00 UTC en juin/septembre, 17:00 UTC en décembre). Heure annoncée, pas reçu réseau mesuré. Les tableaux SIFMA [juin](https://www.sifma.org/wp-content/uploads/2021/03/US-Research-Quarterly-Fixed-Income-Outstanding-2021-06-22-SIFMA.pdf#page=5) et [septembre](https://www.sifma.org/wp-content/uploads/2021/09/US-Research-Quarterly-Fixed-Income-Outstanding-2021-09-30-SIFMA.pdf#page=5) n'établissent pas eux-mêmes cette heure. Aucun backtest, pas d'accès à la réserve. [Audit précédent](../20261216_world_sifma_cross_category_revision/REPORT.md).
