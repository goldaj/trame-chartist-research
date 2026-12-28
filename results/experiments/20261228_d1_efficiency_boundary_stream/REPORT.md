# Frontière causale par efficacité du chemin — J+1
Protocole bfa60d02b246c7713073b84c69b40859bed03fe4. 19683 couples mot/règle, 157464 vérifications de préfixe et de réflexion ; 48 ajustements, mêmes dates et classes pour tous les bras. Les fragments sont émis irrévocablement en streaming, pas de fermeture artificielle de fin de corpus. Les log-rendements numériques ne garantissent pas des identités exactes aux frontières.
 
| DEV | LAST | AGE | LENGTH | EMIT | JOINT | FIXED | HIGH | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 48.377 % | 48.881 % | 52.132 % | 51.537 % | 51.569 % | 47.446 % | 51.621 % |
| 2016 | 53.068 % | 52.381 % | 51.190 % | 54.148 % | 53.782 % | 50.449 % | 47.830 % | 51.383 % |
| 2017 | 46.597 % | 47.764 % | 52.497 % | 48.719 % | 52.419 % | 46.520 % | 50.112 % | 51.759 % |
| 2018 | 55.632 % | 48.289 % | 50.182 % | 52.127 % | 50.625 % | 52.111 % | 53.393 % | 51.215 % |
| 2019 | 51.005 % | 53.515 % | 53.913 % | 51.139 % | 53.082 % | 54.944 % | 49.905 % | 55.375 % |
| 2020 | 57.362 % | 48.889 % | 51.383 % | 51.108 % | 52.487 % | 53.387 % | 53.517 % | 53.035 % |

**Conclusion.** En 2020/21, la règle LOW émet 175 mots entre première et dernière origine, FIXED182 et HIGH251. JOINT diffère de FIXED dans 692/731 états, de HIGH727/731, de son retard159/731. Il fait 52,487 % contre LAST57,362 %, 31 prévisions nettes perdues, borne −8,040 pp ; FIXED53,387 %, HIGH53,517, LAG53,035. Le changement de frontières est réel sans gain directionnel. EMIT2015 52,132 % vs44,059, borne +4,855 pp et +27 nettes, mais 51,108 % récent. JOINT2017 52,419 % vs46,597, borne+0,937 pp et +29 nettes ; LENGTH seule52,497 % et +34 nettes, donc pas d'attribution propre au contenu. AGE et LENGTH n'établissent aucun gain récent. Aucun transport, aucun 60 %, aucun retuning.
 
Agrégats par classe, durées et NLL dans metrics.json. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source et FNV épinglés. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
