# VALID : les 8 760 heures de CUT en 2020 ne couvrent pas toute la grille UTC
| Année | Heures UTC | Cibles CUT | Absences |
|---|---:|---:|---:|
| 2017, 2018, 2019, 2021 | 8 760 chacune | 8 760 chacune | 0 |
| 2020 | 8 784 | 8 760 | 24 |

Le bloc manquant, dans la colonne de **clôture cible**, est d'un seul tenant : du 25 avril 2020 à 22 h UTC au 26 avril à 21 h UTC. Le 29 février est présent. Bitstamp a des lignes dans cet intervalle : les quatre bougies ayant ouvert du 25 avril 20 h à 23 h UTC sont à volume nul. La garde de [DR8](../../../research/s3r_exotic/dr8.py), reprise par [CUT](../../../research/s3r_exotic/cut.py), exige 20 transitions positives et contiguës ; la rejouer sur les dates et indicateurs de volume reproduit exactement les cibles CUT dans le voisinage. Cela attribue l'exclusion à **quatre bougies non actives et la reconstruction du contexte**, sans établir la cause du volume nul ni un incident confirmé de marché.

Dire **« 8 760 heures de la cohorte CUT 2020 »**, pas « l'année UTC complète ». Les 43 800 origines canoniques ni leurs comparaisons appariées ne changent ; on n'impute pas les cibles absentes et n'ajuste rien de nouveau. Rejeu `python check.py ARCHIVE_CUT [CSV_HORAIRE_GZIP]`, n'accède qu'au vecteur t et aux métadonnées date/volume d'avril 2020, sans convertir prix ni étiquette ni ouvrir la réserve. Le nom historique de l'archive source ne désigne pas le périmètre lu.
