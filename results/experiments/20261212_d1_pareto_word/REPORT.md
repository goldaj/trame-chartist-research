# J+1 : la dominance prix/volume entre quarts de journée ne bat pas TWIN

[Protocole avant score](PROTOCOL.md) · [Code](check.py). 723 jours d’ajustement, **1 095 jours appariés** de suivi UTC 2019–2021. Échanger les deux quarts centraux conserve toutes les relations non temporelles mais change 331 mots sur 1 095. Le flux temporel du vrai mot se répartit en 385 états décroissants, 175 neutres et 535 croissants.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,062 % | 0,247472 | – |
| Correction constante | 55,062 % | 0,246955 | 0 / 0 |
| Densité de comparaisons | 53,674 % | 0,247127 | 64 / 78 |
| Sens du mot | 53,839 % | 0,248107 | 41 / 57 |
| Sens après échange | 51,840 % | 0,247706 | 49 / 91 |

L'ordre porte une information que le témoin échange, mais cela ne suffit pas à battre TWIN : écart −1,223 point, IC mensuel [−2,916 ; +0,608]. Aucun signal retenu. Horloge vérifiée via clôtures BTC Bitstamp, modèle invariant au retournement des étiquettes du suivi ; aucune nouvelle prédiction sur réserve, aucun prix ou choix par origine publié. Rejeu depuis le checkout TRAME : `PYTHONPATH=. python results/experiments/20261212_d1_pareto_word/check.py`.
