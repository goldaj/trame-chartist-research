# H1-320 TAPEBUDGET : 29 jours valides à obtenir, la projection reste conditionnelle

[Protocole](../../../research/s3r_exotic/PROTOCOL_320_TAPEBUDGET.md) gelé à `cd40b515ed560996a9f28e7bbc30b4c2e80efba9` ; revue prévue à 48 MiB, effectuée à 46,41 avant le lot suivant. Six lots récents : onze ZIP achevés, un fichier arrêté avant lecture au plafond (4 juillet), aucun remplacement. Le lot exploratoire H1-308 a déjà deux jours dans le calendrier et n’est pas débité de l'enveloppe supplémentaire.

Les 13 dates du calendrier fournissent au mieux **207 origines TRAIN** et **92 MONITOR** sur trois mois. Restent 23 jours TRAIN et six MONITOR exigés au minimum. La moyenne maximale admissible est **5,02 MiB par date utile**, tentatives incomplètes futures comprises.

| Projection des 29 jours manquants | MiB supplémentaires |
|---|---:|
| Moyenne des ZIP des six lots | 122,35 |
| Médiane | 119,35 |
| Moyennes par partition | 125,89 |
| Chaque jour au 90e centile des lots | 171,04 |
| Plafond restant inchangé | 145,59 |

**Continuer seulement par lots bornés**, avec audit à 96 MiB et budget inchangé. Projections descriptives sur onze archives réussies, non probabilités : le cap par fichier pourrait écarter préférentiellement des jours plus actifs. Les jours incomplets, refus, tailles et alignements doivent rester dans le registre ; ne jamais réduire l'échantillon minimum pour forcer un fit. Dates suivantes du calendrier : 14 février, 14 mars, puis le reste du tour des deuxièmes jeudis. Aucun téléchargement dans cet audit.

`python -m research.s3r_exotic.tapebudget_h1_320 --out exotic320` ; deux replays CPU identiques, SHA des archives et des résultats vérifiés. Aucun prix, événement, fit ou réserve ouverte.
