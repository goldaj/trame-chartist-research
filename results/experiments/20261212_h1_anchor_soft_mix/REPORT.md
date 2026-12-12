# H1 — Mélanger les marges dégrade CUT à chaque poids testé

43 800 origines BTC/USD 2017–21 ; CUT **55,714 %**, CENSOR **54,340 %**. Aucun paramètre ajusté.

| Poids censuré | BA | Gain vs CUT, IC 95 % mensuel | Net non-hausses / hausses |
|---:|---:|---:|---:|
| 25 % | 55,509 % | −0,206 pp [−0,384 ; −0,025] | −45 / −45 |
| 50 % (primaire) | 55,273 % | −0,441 pp [−0,741 ; −0,140] | −65 / −130 |
| 75 % | 55,079 % | −0,636 pp [−1,039 ; −0,205] | −125 / −154 |

Chacun des 15 couples poids–année est négatif. Le vote de signes à replis reproduit CUT bit à bit, par construction et confirmation. Des erreurs différentes ne suffisent pas : prendre la plus forte confiance des deux, au sens des marges centrées à poids 50 %, en corrige 1 718 mais en ajoute 1 913. Aucun de ces mélanges n’est à reprendre sur le même lot; il faut tester une information qui décrive *quand* la version courte est fiable, pas simplement réduire son poids.

Reproduction : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis racine d’archives pré-2022, [order_helper.py](../20261212_d1_signed_order_inversion/order_helper.py) à côté. Voir [protocole](PROTOCOL.md). Aucun accès à la réserve.
