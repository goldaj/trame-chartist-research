# J+1 — Le trajet PAXG sur 24 heures n’ajoute pas de précision

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras, 184 jours juillet–décembre 2021 | BA | BA sur les 178 jours communs | Brier |
|---|---:|---:|---:|
| TWIN | **54,477 %** | **54,613 %** | **0,250320** |
| Marge TWIN + rendement PAXG | 50,609 % | 50,594 % | 0,255214 |
| + courbure fraîche | 49,030 % | 48,964 % | 0,255440 |
| + courbure retardée de 24 h | 50,680 % | 50,670 % | 0,254437 |

La courbure fraîche baisse de **5,446 points** face à TWIN (IC descriptif apparié par blocs 28 j **[−10,796 ; −0,679]**). Face à la correction par marge et rendement seul, elle répare deux décisions, en dégrade cinq et baisse de **1,579 point** (IC **[−3,293 ; +0,047]**). Elle ne bat pas non plus son témoin retardé. Le résultat ne soutient pas ce décodeur du trajet or, comme [à H+1](../20261213_h1_paxg_bend_error_localization/REPORT.md), sur des périodes qui se recouvrent. Brier et direction concordent ici ; ne pas tirer une conclusion sur l’or en général ou sélectionner un autre seuil sur ce semestre.

277 jours TRAIN utiles. Les six jours absents du support commun retombent exactement sur TWIN. Précontrôle UTC exécuté avec trois marqueurs (dont deux changements d’heure américains), aucun futur lu ; dernières données PAXG à origine −1 h. Les cinq lignes hors grille et quatre sans transactions des ZIP vérifiés demeurent exclues. Rejouer `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_TWIN DOSSIER_PAXG_ZIP_ET_CHECKSUM`, deux lectures identiques, aucun cours ni résultat par cas publié et réserve intacte.
