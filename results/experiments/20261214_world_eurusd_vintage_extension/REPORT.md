# EUR/USD · Plus d’historique, mais 68 % de fenêtres horaires en moins en 2021

[Protocole](PROTOCOL.md) · [Collecte](pull.py) · [Qualification](qualify.py) · [Empreintes et comptes](metrics.json)

Les deux fichiers proviennent du [formulaire officiel HistData](https://www.histdata.com/download-free-forex-data/), format bid M1 ASCII. Chaque millésime a une empreinte distincte. 60 doublons entièrement identiques et une rupture de monotonie associée dans chacun ; aucun conflit conservé. Aucune minute ajoutée ni ligne hors de l’année UTC retenue. 2020 qualifié [séparément](../20261214_world_eurusd_source_qualification/REPORT.md).

| Année | Minutes distinctes | H1 avec 60 minutes | Fenêtres de 12 H1 complètes | Ancres J+1 valides | Paires ouvrées admissibles |
|---|---:|---:|---:|---:|---:|
| 2019 | 372 470 | 6 060 | 4 603 | 259/261 | 257/260 |
| 2020 | 372 275 | 5 859 | 3 207 | 258/262 | 254/261 |
| 2021 | 369 442 | 5 034 | 1 490 | 258/261 | 255/260 |

Le volume de minutes ne baisse que de 0,81 % entre 2019 et 2021, mais les interruptions dispersées font chuter de 67,63 % le support H+1 strict. Ce n’est pas une disparition de deux tiers du marché ni une baisse de précision d’un modèle. Le support J+1 local reste proche d’une année à l’autre, et l’horloge 21 h UTC fixe contient un désaccord de masque en 2021 en plus du décalage d’heure. Pour un transfert propre : mêmes 1 490 fenêtres les plus strictes du test H+1 2021, ou un autre protocole préfixé par niveau de complétude, sans confondre quantité d’entraînement, changement de régime et sélection d’origines. Un modèle long et un témoin de même taille doivent être évalués sur les mêmes dates.

Rejeu : `python pull.py DOSSIER`, puis `python qualify.py ARCHIVE ANNÉE SHA256` avec l’empreinte publique de ce rapport. Aucun label, modèle, achat, ordre ni cours publié.
