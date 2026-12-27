# Alphabet Walsh de signes J+1

[Protocole](PROTOCOL.md) gelé au commit de8773df41a6153fe344d32bf5fd7fd41bcc43ac. 48 ajustements exploratoires, fixtures PASS : 256 mots reconstruits exactement par l'inversion Walsh complète, 8 vecteurs orthogonaux, dernier signe et compte conservés par permutation. WALSH3 48 états légaux sur 54, pas de prior sur six impossibles. BA en %.

| Fenêtre | N | LAST | BAG | HALF | ALT | CROSS | WALSH3 | PERM3 | WORD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44.059 | 55.986 | 53.481 | 48.826 | 43.994 | 48.663 | 53.364 | 46.101 |
| 2016–2016 | 366 | 53.068 | 55.110 | 51.099 | 51.227 | 51.190 | 51.529 | 54.112 | 55.110 |
| 2017–2017 | 365 | 46.597 | 47.288 | 54.232 | 45.339 | 48.347 | 52.589 | 50.146 | 51.238 |
| 2018–2018 | 365 | 55.632 | 47.965 | 49.001 | 51.198 | 49.577 | 47.367 | 51.547 | 51.689 |
| 2019–2019 | 365 | 51.005 | 53.794 | 49.312 | 49.827 | 53.501 | 51.438 | 48.911 | 56.640 |
| 2020–2021 | 731 | 57.362 | 50.398 | 51.187 | 49.701 | 53.666 | 51.328 | 51.482 | 49.830 |

2017 HALF 54,232 % vs LAST 46,597 % (borne +1,461 pp), WALSH3 52,589 % (borne +0,391). Mais 2018 perd nettement, 2020/21 CROSS meilleur des contrastes 53,666 % et WALSH3 51,328 %, sous LAST 57,362 %. PERM3 51,482 %, les deux tokens diffèrent sur 526/731 origines. L'orthogonalité algébrique ne prouve ni indépendance statistique ni apport à la décision. Aucun transport. [Métriques](metrics.json), [code](run.js) ; même cible, source historique épinglée, aucun prix/cas/poids publié, réserve fermée. WORD utilise masse4 projetée, non directement comparable aux anciens WORD à pseudo-compte. Pas de promotion.
