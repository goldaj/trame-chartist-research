# GRAM · Certificat de stabilité du contraste volumique

[Protocole](PROTOCOL.md) fixé à `476c314b23b5704bb9e1c0eb276605eab90b4823`; [code](check.js), [agrégats](metrics.json). 54/54 parent exacts,24 autres; 6561 mots,4500 instables à une suppression,1152 avec inversion stricte d'un signe non nul;225 géométries,116 préfixes; 2 relectures 3,590/3,636s identiques FNV `7d7ea88691f0b47c`.

| Période | LAST % | COUNT8 % | Volume brut % | Volume stable % | Temps brut % | Temps stable % | Stables V/T |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44.059 | 55.274 | 45.984 | 44.092 | 44.059 | 44.059 | 95/74 sur 365 |
| 2016–2016 | 46.932 | 54.954 | 49.011 | 45.101 | 47.152 | 48.892 | 92/88 sur 366 |
| 2017–2017 | 53.403 | 49.180 | 45.860 | 52.927 | 52.113 | 53.864 | 80/92 sur 365 |
| 2018–2018 | 55.632 | 51.347 | 50.562 | 54.588 | 55.600 | 55.621 | 99/78 sur 365 |
| 2019–2019 | 48.995 | 50.239 | 46.766 | 47.267 | 53.448 | 49.277 | 79/101 sur 365 |
| 2020–2021 | 57.362 | 52.992 | 52.900 | 56.433 | 51.144 | 56.188 | 196/164 sur 731 |

Récente garde V 52,900→56,433%, +3,533pp,67R42D contre non filtré, borne +1,804 ; reste sous LAST57,362 (borne −2,698,34R41D). Garde temps51,144→56,188, borne +2,206, également sous LAST. Comparaison garde volume vs garde temps +.245pp et borne −1,864. Seuls196/731 et164/731 origines gardées ; les autres reviennent au modèle simple, pas abstention. 4/12 garde positive vs sans garde, 0/12 volume positif vs temps, 1/24 positifs LAST,3 COUNT,0 conjoint,2 alias, aucun BA≥60. Le plafond calculé par cellule ne tient pas compte du masque stable, donc n'est pas annoncé comme borne serrée de ce bras. La robustesse mathématique du contraste ne suffit pas à prévoir. Pas de promotion ; réserve fermée.
