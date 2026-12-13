# H+1 : garder l’orientation robuste sans couper ne dépasse pas CUT

TRAIN : 8 758 origines en 2020. MONITOR : **8 760 heures en 2021**, mêmes cibles pour tous. La marge de signe garanti est non nulle sur **2 271 heures (25,9 %)** ; aucun filtrage du score.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| CUT local | **53,807 %** | **0,248220** |
| Profil d'une fenêtre de 12 minutes | 53,314 % | 0,248869 |
| Profil + marge observable | 53,280 % | 0,248873 |
| Profil + même marge sur ordre permuté | 53,293 % | 0,248870 |
| Profil + ordre imposé corps avant mèche | 53,234 % | 0,248895 |

L'orientation réelle ajoute **−0,033 point** au profil (21 réparations, 24 dégâts ; IC95 % apparié [−0,194 ; +0,131] point). Face au témoin à contenu identique : **−0,013 point** (47 réparations, 48 dégâts ; IC [−0,229 ; +0,195]). Aucun gain de Brier non plus. Le résultat ne signifie pas que toutes les données d'ordre sont inutiles : les deux champs viennent du même OHLC. Une prochaine piste a besoin d'incréments effectivement observés à l'échelle transactionnelle, ou d'une autre source distincte, pas d'un ordre fabriqué à partir des résumés.

Deux exécutions identiques, seuil CUT natif, pas de réapprentissage sur 2021 ni de réserve. Le score CUT global 2017–21 reste 55,714 % et n'est pas le témoin local de ce test. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <Bitstamp BTCUSD 2020 M1.csv.gz> <Bitstamp BTCUSD 2021 M1.csv.gz> <CUT.npz>`.
