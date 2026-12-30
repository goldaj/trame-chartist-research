# Diagnostic H+1 : capacité des signatures sous contrainte de répétition

Résultat **non prédictif**, hypothèses gelées dans [PROTOCOL.md](PROTOCOL.md), deux fenêtres historiques de 1 335 heures. 83 têtes, 166/166 balanced accuracies identiques au parent. 16 fichiers SHA-256, 364 préfixes, 14 tables binaires exhaustives ; deux relectures 9,373 et 9,292 s, sortie identique SHA-256 `6e052abcf12a61dbc8c537f818da783a3d880b2f50789015986e03627c2d93e6`. La dispersion observée est celle du MONITOR, pas une estimation d'une règle apprise.

| Fenêtre | Signature | Cellules | Origines mixtes | Inédites CAL | Plafond libre | CAL≥1/classe | CAL≥5/classe | TRAIN+CAL≥5/classe | Origines couvertes double |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | BINARY | 185 | 1187 | 76 | 63,069 % | 59,796 % | 57,438 % | 57,087 % | 1078/1335 |
| 2019AugSep | COMPACT | 227 | 1204 | 28 | 66,407 % | 65,184 % | 62,111 % | 61,453 % | 971/1335 |
| 2019AugSep | COUNT | 30 | 1329 | 4 | 57,844 % | 57,615 % | 56,993 % | 56,993 % | 1301/1335 |
| 2019AugSep | LAST | 2 | 1335 | 0 | 54,954 % | 54,954 % | 54,954 % | 54,954 % | 1335/1335 |
| 2019AugSep | RUN | 57 | 1317 | 0 | 56,939 % | 56,939 % | 56,110 % | 56,024 % | 1272/1335 |
| 2019AugSep | TOKENS | 1335 | 0 | 1335 | 100,000 % | 54,954 % | 54,954 % | 54,954 % | 0/1335 |
| 2019NovDec | BINARY | 174 | 1193 | 69 | 65,512 % | 62,082 % | 60,537 % | 59,940 % | 1080/1335 |
| 2019NovDec | COMPACT | 233 | 1180 | 19 | 66,557 % | 64,741 % | 61,266 % | 60,961 % | 1027/1335 |
| 2019NovDec | COUNT | 27 | 1331 | 0 | 60,042 % | 59,966 % | 59,582 % | 59,582 % | 1315/1335 |
| 2019NovDec | LAST | 2 | 1335 | 0 | 57,019 % | 57,019 % | 57,019 % | 57,019 % | 1335/1335 |
| 2019NovDec | RUN | 56 | 1305 | 0 | 60,624 % | 60,624 % | 60,245 % | 60,164 % | 1281/1335 |
| 2019NovDec | TOKENS | 1335 | 0 | 1335 | 100,000 % | 57,019 % | 57,019 % | 57,019 % | 0/1335 |

## Ce que cela établit

* Le vecteur complet des tokens rend chaque heure unique, 1 335/1 335 inédites dans les deux fenêtres, plafond 100 % libre  mais exactement LAST sous contrainte de répétition, 54,954 puis 57,019 %. L'oracle parfait ne suffit pas.
* COUNT ne dispose pas d'un plafond de 60 % avec support double ; RUN n'en dispose que dans la seconde fenêtre. BINARY perd son potentiel avec les deux contraintes de support (57,087 et 59,940 %).
* **COMPACT** conserve un plafond sous support double de **61,453 % et 60,961 %**, pour 971 et 1 027 heures couvertes. Le plafond libre est 66,407 et 66,557 %. Cela laisse de la capacité rétrospective, sans établir qu'un apprentissage causal la récupère. Ce constat est exploratoire et ne permet pas de choisir le bras puis de le valider sur ces mêmes dates.
* Prochaine expérience indépendante à préenregistrer : mesurer la stabilité de règles compactes entre partitions internes de TRAIN/CAL, choisir sans MONITOR, comparer avec les témoins locaux et une période non utilisée pour la sélection. Aucun réajustement sur ces deux fenêtres, aucune ouverture de la réserve 2022–2026.

Formule : somme des maxima pondérés par classe, cellule par cellule ; pour celles qui ne remplissent pas le support, conserver la décision LAST ajustée. Un modèle à généralisation structurée, dynamique, ou avec information supplémentaire n'est pas borné par ce diagnostic. CUT non apparié, aucun gain ni nouvelle prévision revendiqués. [Agrégats](metrics.json), [code](run.py).