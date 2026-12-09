# H1-817 · JOINTLOOP : le retour joint découpe réellement, mais l'aire signe presque toujours dans le même sens

La clause se ferme au retour à un couple (niveau du BTC, signe du dernier mouvement) déjà présent dans la pile. On ne ferme rien avant de l'observer. C'est différent des quatre points de LOOPNEST, du comptage de retours scalaires de REVISIT et de l'aire corps/mèches de SIGNEDLOOP : ici le retour d'état fixe la frontière.

| Période | Heures | Aire ≠ zéro (1 min) | Aire ≠ zéro (5 min) | Au moins une aire positive (1 min) | Au moins une aire positive (5 min) |
|---|---:|---:|---:|---:|---:|
| 2013–14 | 17 520 | 93,24 % | 56,54 % | 0,25 % | 0,07 % |
| 2015–16 | 17 544 | 97,79 % | 67,78 % | 0,49 % | 0,15 % |
| 2017–21 | 43 824 | 99,71 % | 65,59 % | 1,58 % | 0,11 % |

En 2017–21, la coupe détecte un retour dans 99,97 % des heures en 1 min contre 87,95 % en 5 min. Le témoin prix seul peut revenir, mais ne peut pas produire d'aire. À 1 min, le retour avec aire non nulle reste fréquent sur heures peu actives (84,72 % contre 99,76 %), sur seulement 144 heures peu actives. Les deux signes apparaissent ensemble dans 1,58 % des heures à 1 min et 0,05 % à 5 min. Le signe négatif domine presque toutes les heures avec aire ; l’axe vitesse vient du prix lui-même. Une excursion qui monte à l’aller et baisse au retour crée mécaniquement une orientation privilégiée. Ce n'est pas une preuve d'asymétrie prédictive, ni un proxy de flux signé. Le seuil de densité préspécifié est franchi, mais avant tout modèle, vérifier la part mécanique avec des chemins appariés et un axe d'activité réellement distinct. **Aucune cible, aucun ajustement, aucun nouveau score H+1.**

Correction de lecture de la fixture du [protocole gelé](PROTOCOL.md) : les deux chaînes sont ABCDBE / ABDCBE, comme implémenté. Aires doubles +1/−1, index 4 dans les deux cas, extension future sans effet et lacune bloquante. Les 78 888 heures décrites ici sont des fenêtres calendaires descriptives, pas les 43 800 origines appariées du repère CUT. Aucune valeur 2022–26 ni redistribuée. [Code](../../../research/token_grammar/jointloop_h1_817.py), [agrégats et empreintes](metrics.json), deux répliques identiques. Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/jointloop_h1_817.py jointloop.json`.
