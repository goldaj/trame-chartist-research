# Accélération ordinale de rendements J+1

48 ajustements / évaluations, 19 683 fixtures ternaires exhaustives ; invariance affine croissante et relations par inversion vérifiées. Deux exécutions JS identiques. Données Bitstamp D1 2012–2021, empreinte FNV1a64 vérifiée, aucune réserve. [Protocole avant résultat](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).

| DEV | Jours | LAST | ACC-LAST | ACC-COUNT | ACC-TURN | ACC-JOINT | REV | LAG | SIGN-COUNT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 46,301 | 44,639 | 48,245 | 43,791 | 41,566 | 46,434 | 56,571 |
| 2016 | 366 | 53,068 | 51,136 | 55,375 | 54,460 | 51,941 | 52,097 | 47,042 | 55,256 |
| 2017 | 365 | 46,597 | 47,087 | 52,404 | 54,831 | 53,048 | 50,881 | 47,104 | 49,180 |
| 2018 | 365 | 55,632 | 52,331 | 55,457 | 45,824 | 56,654 | 52,269 | 47,810 | 50,620 |
| 2019 | 365 | 51,005 | 47,404 | 50,908 | 52,053 | 49,144 | 52,087 | 48,927 | 50,506 |
| 2020–21 | 731 | 57,362 | 55,591 | 50,994 | 49,229 | 51,298 | 49,857 | 51,243 | 53,069 |

Le symbole ACC-JOINT se distingue du témoin renversé sur 731/731 origines récentes et du retard sur 619/731. Une raison structurelle : les sept différences des huit anciens rendements changent de signe sous renversement. Sans égalité, leur nombre positif ne peut être invariant (sept est impair), si l'état de la dernière différence reste le même. Cela ne prouve en rien l'utilité de l'ordre.

En 2018 JOINT atteint 56,654 % contre LAST 55,632 %, mais borne appariée −3,940 points. En 2017 TURN gagne face au faible LAST mais pas contre le renversement ni le simple compte. En 2020/21, aucun bras ne rejoint LAST : ACC-LAST 55,591 % (20 réparations de baisses et 38 hausses dégradées), JOINT 51,298 % (142 réparations, 185 dégradations ; borne −10,092 points), REV 49,857 %, LAG 51,243 %. La légère baisse de NLL d'ACC-LAST (0,690939 contre 0,690980) n'améliore pas le prochain signe. Aucune variante n'a de borne positive simultanément face aux témoins sur les six fenêtres, et aucun transport robuste.

Limites : petit alphabet, prior nominal sur états impossibles possibles, fenêtres DEV déjà réutilisées, pas de TWIN apparié, aucune sélection sur réserve ou conclusion d'impossibilité générale. Ne pas retuner les seuils sur ce lot. Aucune donnée brute, poids, prévision individuelle ou gain financier publié.
