# D1-756 · BRIDGEDWORD

**Un mot inédit assemblé à partir de deux fragments connus ne prédit pas mieux le jour suivant.** Pour chaque heure, un terminal associe le signe de son déplacement et celui du vote des changements minute. Un trigramme nouveau peut fermer si ses deux bigrammes apparaissent chacun dans le lexique gelé de la veille. La fixture montre que [0,1,2] est admissible quand [0,1] et [1,2] ont été vus séparément ; le même trigramme déjà connu ou un bigramme inconnu bloquent la fermeture stricte. La suite ne réécrit pas les tokens fermés.

Sur **1 826 jours**, 2017–21 ; TRAIN court 704 jours, long 1 431 jours avant embargo. **1 756 jours fermés (96,17 %)** à la minute (moyenne 7,05 h), contre 1 826 jours (moyenne 3,77 h) au premier trigramme inédit sans pont. Le témoin à deux jours remplace seulement le lexique, pas les horaires de l'entrée récente ni de la cible.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| TWIN | — | 54,521 % | 54,521 % |
| Pont M1, lexique de la veille | 1756 | 51,190 % | 52,970 % |
| Pont 5 min, lexique de la veille | 1781 | 52,852 % | 53,563 % |
| Pont M1, lexique d’il y a deux jours | 1744 | 52,435 % | 53,775 % |
| Premier trigramme inédit sans pont | 1826 | 53,792 % | 53,529 % |

Le modèle principal change **195 décisions** et cède **1,551 point** à TWIN (IC apparié par mois 95 % [−2,874 ; −0,076]). Le TRAIN long recouvre 1,780 point par rapport à son propre TRAIN court mais reste sous TWIN et sous les trois témoins longs. Mesure uniquement la direction BTC/USD à J+1, pas la prévisibilité du prochain symbole. Les fragments ouverts conservent TWIN. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/bridgedword_d1_756.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/bridgedword_d1_756.py <sortie>`.
